# Mainland-China fetch worker on Alibaba Cloud: step by step

Implements the recommendation of [CN-EGRESS-OPTIONS](CN-EGRESS-OPTIONS.md) §3. Prepared on 1 Dec 2026. Status: **code ready; account not yet opened.**

**What it is.**
- One small virtual machine in a mainland region (Shanghai) of **Alibaba Cloud International** (alibabacloud.com, not aliyun.com).
- It runs `tools/cn_worker/worker.py`, which fetches our queue of Chinese URLs at human pace and stores the files.
- The French server copies them back over SSH (`tools/cn_worker/sync.sh pull`) and adds them to `sources/archive/` with method `cn-worker`.

**What it is not.**
- It is not a proxy or VPN, and nothing listens on the network except SSH, open only to our French server.
- No domain points at it, so no ICP filing is needed.
- It is never used to log in anywhere or to solve CAPTCHAs.

**Who does what.** Fabio: part A (account, identity, payment, support ticket) and part B (creating the VM in the console, about 15 minutes). Claude: parts C and D. Claude never handles the Alibaba password or ID documents.

## A. Account (Fabio, once)

**A1. Decide the account holder.**
- **Company (recommended if available):** enterprise verification with the company registration certificate. This gives cleaner accountability for a research archive, and a phone number from another country can be linked only with enterprise verification (CN-EGRESS-OPTIONS §2.1).
- **Personal:** Fabio's passport. Acceptable for the pilot. The country set on the account must match the document.

**A2. Sign up at https://www.alibabacloud.com.**
- Use an email you keep for the project and your phone number.
- Set the country to match the document in A3.
- Turn on two-factor authentication (Account → Security Settings → MFA).

**A3. Add a payment method** (Billing → Payment Methods): a credit card. The international site bills in USD.

**A4. Real-name registration for mainland regions.**
- Open ECS → Create Instance, choose the region **China (Shanghai)**.
- The page asks for real-name registration (实名登记) and shows a button for it. Upload the passport photo (personal) or the company certificate (enterprise).
- Review is manual and can take a few days. Until it is approved, mainland regions cannot be bought; Hong Kong can, but Hong Kong does not solve our problem.

**A5. Support ticket before going live** (Support → Create Ticket, product ECS, category "Compliance/Usage"). Text to paste:

> We are an independent European research project (EU–China Digital Commons Observatory, https://eu-china-commons.eu). We plan to run one ECS instance in cn-shanghai that downloads publicly available Chinese government and open-source community web pages (policy documents, funding notices) for a public research archive. It fetches at most one page every 10 seconds per website, follows robots.txt, identifies itself in the User-Agent, does not log in anywhere and does not bypass CAPTCHAs. The files are copied to our server in Europe over SSH. The instance serves no website and runs no proxy or VPN service. Please confirm that this use complies with your terms of service and Chinese regulations, or tell us what we must change.
>
> 我们是一个独立的欧洲研究项目（EU–China Digital Commons Observatory）。我们计划在华东2（上海）运行一台ECS实例，下载公开的中国政府网站和开源社区网页（政策文件、资助通知），用于公开的研究档案。每个网站每10秒最多访问一个页面，遵守robots.txt，在User-Agent中标明身份，不登录任何网站，不绕过验证码。文件通过SSH复制到我们在欧洲的服务器。该实例不提供网站服务，也不运行任何代理或VPN服务。请确认此用途符合贵公司服务条款及中国相关法规，或告知我们需要做哪些调整。

- Save the answer (screenshot or PDF) and send it to Claude. It goes in `docs/compliance/` as part of the compliance log.
- If the answer is no or unclear, stop here.

## B. Create the VM (Fabio, about 15 minutes, after A4)

ECS console → Create Instance, **Custom Launch**:

| Setting | Value |
|---|---|
| Billing | **Pay-as-you-go** (no subscription) |
| Region / zone | **China (Shanghai)**, any zone |
| Instance type | the smallest burstable or entry type with 2 vCPU and 1–2 GiB (e.g. `ecs.t6-c1m2.large` or `ecs.e-c1m1.large`); the page shows the hourly price |
| Image | **Ubuntu 24.04 64-bit** |
| System disk | 40 GiB, ESSD Entry (or the cheapest offered) |
| Network | default VPC; **assign public IPv4**, billing **pay-by-traffic**, peak bandwidth 5 Mbit/s |
| Security group | create a new one, see below |
| Logon credential | **Key pair** → Create/Import key pair, name `eucc-cnworker`, paste the public key below |
| Instance name | `eucc-cnworker` |

Public key to import (public, safe to share):
```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKTdjxLs4nkdtlrF87NQaoNJsDy2jooCIPMvM59u7nqu eucc-cnworker
```

**Security group, inbound rules.**
- Keep a single rule: **TCP 22, source `51.158.36.151/32`** (our French server).
- Delete the default rules for 22 and 3389 from `0.0.0.0/0`, and for ICMP.
- Leave the outbound rules as they are (allow all).

**Then:**
- Confirm the order.
- Send Claude the instance's **public IP**. It is not secret, but send only that: no password, no AccessKey.

## C. Set-up and first run (Claude)

1. Add the host alias `cnworker` in `~euchina/.ssh/config`: the IP, user `root` then `cnw`, and key `~/.ssh/id_ed25519_cnworker`.
2. Hardening:
   - create user `cnw` with the same key; SSH key-only, no root login;
   - `unattended-upgrades` and firewall (`ufw`: deny incoming, allow 22 from 51.158.36.151);
   - time in UTC; no other service installed.
3. Pilot: three URLs from the queue (one gov.cn, one provincial, one Gitee or AtomGit). Check that pages arrive and are real content, not challenge pages.
4. Run the queue: `tools/cn_worker/sync.sh push`.
   - The queue is the 210 URLs in `data/cn_vpn_needed.txt` and `data/cn_residential_pending.txt`, minus those already archived.
   - The worker waits 10 s between requests to the same host, so expect a few hours.
5. `sync.sh status` to follow it, then `sync.sh pull`: files go into `sources/archive/` with SHA-256 and method `cn-worker`.
6. Update [CN-VPN-QUEUE](CN-VPN-QUEUE.md) and the chapters that wait for these sources, commit, deploy.
7. **Stop the instance** between batches (Fabio in the console, or Claude if given a restricted RAM key later). Choose the economical stop mode, which stops compute billing for pay-as-you-go instances; the disk and, if kept, the IP are still billed (verify on the billing page).

## D. Rules while running

- **Scope:** public pages and attachments only. No logins, no forms, no search boxes that need a CAPTCHA, no personal-data harvesting.
- **Pace:**
  - one request at a time;
  - at least 10 s between requests to the same host;
  - robots.txt honoured;
  - User-Agent `EU-China-Commons-Observatory/1.0 (+https://eu-china-commons.eu/)`.
- **Challenge pages** (captcha, WAF, "访问过于频繁") are recorded as `challenge` and never retried by the worker. Fabio may solve them by hand in the shared Chrome if a page matters.
- **Stop at once** if:
  - Alibaba sends a warning;
  - a site returns repeated 403 or 429 responses;
  - the support ticket answer changes.
- **Compliance log:**
  - purpose, scope and rates (this file);
  - the ticket answer;
  - for court judgments with personal data, GDPR handling on the EU side as in METHODOLOGY.

## E. Costs (estimate, to confirm on the purchase page)

- Compute: about USD 0.04/h for the type above (R, sparecores, 28 Nov 2026). About USD 1 per 24-hour batch, or about USD 27 a month if left on.
- Traffic: downloads into the VM are normally free. Copying to France counts as outbound traffic, at about USD 0.1–0.2 per GB (U). One batch is well under 1 GB.
- Disk and public IP while stopped: about USD 2–4 a month (U).
- Expected total with batch use: **under USD 10 a month**.

## Files

| File | Role |
|---|---|
| `tools/cn_worker/worker.py` | runs on the VM; standard-library Python, no install needed |
| `tools/cn_worker/sync.sh` | French server: `push`, `status`, `pull` |
| `data/cn_worker/` | local working copy of queue and results (not committed; files are merged into `sources/archive/`) |
| `~euchina/.ssh/id_ed25519_cnworker` | private key, stays on the French server |

## Changelog
- 2026-12-01: first version; worker tested from France on two gov.cn pages (200, content stored with SHA-256).
