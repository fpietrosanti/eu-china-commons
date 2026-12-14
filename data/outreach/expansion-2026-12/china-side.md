# Chinese-side contact list (segment `cn`)

Run date: 2026-12-14. Output: `china-side.jsonl` (34 records). Evidence levels follow METHODOLOGY section 4: A = official page read, D = lead only.

## Method
- Seed list of 126 Chinese bodies compiled by hand from the brief (open-source foundations and communities, MIIT units, standards bodies, NPC/CPPCC, CCPIT and EU-China business bodies, think tanks, universities and their EU-studies and software schools, city and provincial foreign-affairs and commerce offices, Chinese Mission to the EU). The seed is the frame only; every fact in the file comes from a fetch.
- Fetched through the home tunnel (`via-casa stato` active, exit from the home IP; SOCKS 127.0.0.1:1080 via `via-casa curl`), one request at a time, at least 5 s per host, robots.txt read first and honoured, declared research User-Agent, no logins, no CAPTCHA solving. Per body: robots.txt, homepage, and one contact page (the 联系我们 / 联系方式 link) when the homepage linked one and robots allowed it. Pages used are in `raw/china-side/` (gzipped).
- Functional mailbox: only a role or functional address on the body's own (or its project's) domain, read on the homepage or contact page. Personal-looking, admissions, careers and HR addresses seen on pages were not taken.
- Dedupe: by host against all other jsonl files in this folder and the domains of the five stakeholder/directory files. Bodies whose homepage host is already known were dropped (70, listed below). Sub-units on a known university or ministry domain (a different host or path) were kept.
- LLM-panel leads (`reviews/llm-panel/2026-12-14-contacts/`, 6 files): the Chinese rows name OpenAtom, KAIYUANSHE, CCPIT, CAICT, CESI, MIIT, NPC, EU SME Centre, EUCCC. All were already in the seed or known; the e-mail cells in the saved ChatGPT output are masked ("[email]"), so no panel address could be used. No new Chinese domain came from the panel.

## Counts
- Seed: 126. Already known (dropped): 70. Unreachable (not recorded): 22. **Recorded: 34** (29 level A, 5 level D).
- Contact page read: 11. Functional mailbox published: 6. Official WeChat public account name confirmed: 0.
- Recorded by type: academic-centre 12, city 5, think-tank 3, foundation 2, community 2, company 2, 11 single-type others.

## Mailboxes (6)
- OpenAtom 开放原子开源基金会: foss-project@openatom.org (a programme mailbox, read on the homepage; other addresses there are HR or personal)
- openEuler: contact@openeuler.io (contact page)
- openGauss: common@public.opengauss.org (about page)
- SIIS 上海国际问题研究院: external@siis.org.cn (contact page)
- Fudan SIRPA: sirpa@fudan.edu.cn (contact page)
- Renmin University School of International Studies: sis@ruc.edu.cn (homepage)

## Reachability
- By e-mail: 6 of 34 (18%). Chinese official sites almost never publish a functional mailbox; they publish a postal address, a phone number, a message form or a WeChat QR code. Mainland delivery is unreliable and PIPL applies; send only institutional addresses and in small volume.
- Contact page read but no mailbox: 7 more (for example ISTIC, Beijing foreign-affairs and commerce offices, Linux Foundation, Peking University software school, Beihang schools whose only addresses were admissions): phone, post or online form.
- WeChat: the homepages mention public accounts, but the extractor returned page text rather than reliable account names, so none is recorded. A second pass should read the QR-code caption or the footer of each site. Do not use the account names seen in this pass (openEuler 小助手 is a helper account, not an institutional one).
- Intro channels (CCPIT, KAIYUANSHE, OpenAtom community) are more promising than cold mail.

## Not covered or blocked
- 70 seed bodies were already known; for these the earlier files hold the data (KAIYUANSHE, COPU, CCF, CAICT, CCID, TC28, CESI, NPC and CPPCC committees, CCPIT, Mission to the EU, ministries, most open-source communities).
- 5 level-D records: Beijing University of Posts and Telecommunications (computer school and international school), ECNU software school and Beijing Software and Information Service Association answered HTTP 412 or 444 to automated fetches; Peking University SIS answered a 301 redirect that was not followed. The four blocked ones were appended to `captcha-queue.tsv` with segment `cn`; none was bypassed.
- 22 seed URLs gave connection or TLS errors through the tunnel (curl 52 or 97), probably geo or WAF filtering of the home line, or wrong guessed hosts. Not recorded, not queued: Tsinghua IIAS and Schwarzman, Fudan Software, SJTU Software, Wuhan (software school and European studies), ECNU Eurasian studies, Tongji, CRVA, COSCL, CCID think tank, CSTEC, CCOIC, CIFCA, CAIE, CTAA, and the foreign-affairs offices of Guangdong, Zhejiang, Sichuan, Hubei, Chongqing and the Zhongguancun committee. A second pass should find the true hosts by search and retry.
- The Uniontech contact page (https://www.uniontech.com/Contact.html) was seen as a link on the homepage but not read (my block filter flagged it by mistake); retry.
- Not reached at all: NPC and CPPCC committee remits beyond the two pages known, MIIT department mailboxes (none is published), CCF open-source committee page, OpenHarmony/openKylin/openEuler SIG and operating-committee pages (SIG pages live on gitee and are known), provincial EU-cooperation bodies other than foreign-affairs offices.
- Level D is not used for any claim of an EU-China tie; `topic_tags` state the remit as classified by the researcher.
