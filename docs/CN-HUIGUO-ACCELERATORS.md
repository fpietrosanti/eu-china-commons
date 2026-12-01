# 回国 accelerators: who runs them, which licences they show, whether we can use them

Survey of consumer "return to China" VPN and accelerator services, which give users abroad a mainland-China IP address. Done on 29 Nov 2026 as a second pass of [CN-EGRESS-OPTIONS](CN-EGRESS-OPTIONS.md) §2.5.

The full notes per service, with a V/R/U label and a URL for every item, are in `data/external/research-2026-11/huiguo/` (files `A.md`, `B.md`, `C.md`).

**Method and limits.**
- Sources: the operators' websites, footers, terms and privacy policies, App Store pages and the iTunes lookup API, Google Play where it loaded, and court and news reports.
- No account was created, no app was installed and nothing was submitted.
- ICP and licence numbers are as the operators display them. The MIIT registries (beian.miit.gov.cn, tsm.miit.gov.cn) require a CAPTCHA and were not queried directly. Four licences were checked on 1 Dec 2026 against copies of MIIT data on third-party sites (§1a).
- No service names its exit cities, and none was tested.

## 1. The table

Labels: **V** = verified on a page we fetched; **R** = reported by a third party; **U** = unknown.

**Columns:**
- **Licences shown:** the licences and filings the operator displays on its own site. IP-VPN B1 = 互联网虚拟专用网业务许可证. ICP = website filing only, which is not an operating licence. 公安 = public-security registration.
- **Manual config:** whether a SOCKS5, Shadowsocks, Clash or WireGuard configuration is documented for use outside the operator's own app.

| # | Service | Company (App Store seller · site/terms operator) | Licences shown | Platforms | Manual config | Price (V) | Terms relevant to us | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | **Transocks 穿梭** (transocks.com.cn) | Chengdu Fobwifi Networks Technology LLC · 成都飞欧比网络科技有限公司, Chengdu (match) | **IP-VPN B1-20251279** (also shown as internet access); 川B2-20180414; 蜀ICP备18024647号-1; 川公网安备51019002002935号 | Win, Mac, iOS, Android, HarmonyOS, Android TV, Chrome/Edge extension, own router | Only a local proxy 127.0.0.1:1080 opened by the desktop client | USD 4.5/30 days; USD 45/360 days; 3 devices | Personal, non-transferable licence; **bans robots, spiders, scrapers and other automated use** | Active. Says it was removed from the China App Store, yet the lookup API still lists it there |
| 2 | **快帆 Kuaifan** (kuaifan.co) | "Beijing next generation access Acceleration CO.LTD" · 北京初联科技有限公司 (link not confirmed) | 京B2-20170814; 京ICP备14014002号; **no VPN licence shown** | Win, Mac, iOS, Android, TV | None | about USD 5.99/month, USD 64.99/year; 3 devices | Bans use from mainland China and says it will report users who get around this to the authorities | Active |
| 3 | **QuickFox** (quickfox.com.cn) | Fuzhou Zixun Network Technology · 厦门科臻赛科技有限公司 (footer) · 福建紫訊信息科技有限公司 (privacy policy): three names | B1.B2-20213797 (B1 category U); 闽ICP备2021018030号-2 | Win, Mac, iOS, Android, HarmonyOS, TV (beta), "smart gateway" box | None | CNY 26 first month, then CNY 40/month; 3 devices | Overseas users only; full terms not readable (U) | Active |
| 4 | **番茄加速器 Fanqie** (fanqiejsq.com; haiwaijiasuqi.com shows no operator) | 湖南精准量科技有限公司, Changsha (match) | **IP-VPN B1-20231050**; 湘ICP备2023004234号-2/-3A; 湘公网安备43010402003239号 | Win, Mac, iOS, Android, Android TV box | None | CNY 18–28/30 days; CNY 548–768/year (with bonus months); 2 devices | Bans compiling or sharing its server IP lists | Active |
| 5 | **N2ping 氮气瓶** | 郑州珑凌科技有限公司, Zhengzhou | 豫ICP备14018944号 only (holder U); no operating licence shown | Win, Mac, iOS, Android (Google Play page now 404); router "coming soon" | None | CNY 1 for a 24-hour trial; other prices need a login | One computer online at a time; no account sharing; lists uses such as "外贸海淘/学术研究/资料检索/开发测试"; bans bulk-posting tools | Active; Android app gone from Google Play |
| 6 | **归燕 FlashBack** | HUABO TECHNOLOGY INTERNATIONAL LIMITED · 深圳市华博科技开发有限公司, Shenzhen | none shown | iOS, Android, Windows (IKEv2) | IKEv2 (inside the app) | USD 0.99–79.99; 2–5 devices; 5–50 Mbit/s | User data stored in China; ad SDKs inside the app | Active |
| 7 | **Sixfast 六毫秒** (sixfast.com) | 成都超游猫科技有限公司, Chengdu | 蜀ICP备2020025877号-3; 公安 filing; no VPN licence | Win, Mac, iOS, Android, Android TV, Chrome extension | None | USD 6.99–12.49/month; 3–5 devices | Member agreement not readable (U) | Active |
| 8 | **比邻 Bilin** (bilin.app) | Leigod Wuhan · 雷神武汉信息技术有限公司 (App Store) vs **POBO TRADING LIMITED** (site and agreement): different companies | none shown | Win, Mac (M-series), iOS, Android | U | USD 4.99–5.99/month; USD 31.99/year | Standard content clauses ("国家安全…"); bans mirroring and derivative services | Active (part of the 雷神 game-accelerator group) |
| 9 | **SpeedCN** (speedcn.in) | "Beijing ChuanYouYun" (seller) vs 深圳传优云科技有限公司 (developer): the cities disagree | none found | iOS, Apple-silicon Mac; Windows likely (U) | None | USD 5.99–94.99 | Not readable (U) | No updates since Aug 2022 |
| 10 | **KanCN** (maniscn.com) | Beijing yunwang Internet (Information) Technology, Haidian | none found | iOS, Apple-silicon Mac | None | USD 1.99/week to 69.99/year | Overseas only; "不提供翻墙" | Active |
| 11 | **极闪 Jishan** | Zhejiang Shuizhou Network Technology | none found; website is a template | iOS, iPadOS, Apple-silicon Mac | None | Free with ads | Privacy policy (titled "海归加速器") admits collecting MAC address and location; App Store label says "Data Not Collected" | Active; **inconsistent** |
| 12 | **Malus** | STARBUFFER PTE. LTD, Singapore | none (not a Chinese company) | Win, Mac (beta), iOS, Android, Android TV, Chrome extension | None | U (3 or 5 devices) | **Personal, non-commercial use only; bans scraping**; site says "翻墙回国" | Not in the China App Store |
| 13 | **回国加速器-海外华人专属** (id6444712565) | THROB FINGERS LLC (no record found); privacy policy is a template naming "优优加速器, China" | none | iOS | None | USD 7.99/30 days; 49.99/365 days | Does not serve users in mainland China | Opaque operator |
| 14 | **海外回国加速器-网络一键加速** (id6450496399) | GoldenBean Inc.; sold as "Smallrocket-VPN" in other storefronts | none | iOS | None | USD 3.99/30 days; 24.99/365 days | Privacy policy names no operator; website is an empty hosting panel | Opaque operator |
| 15 | **Fly2CN** | 广州市小弹壳网络科技有限公司, Guangzhou | was IP-VPN B1-20182888 (archived footer) | Mac still listed; iOS removed | — | — | — | **Closed 25 Sep 2023** (no reason given); the same developer now sells other mainland-IP apps |
| 16 | **网易 UU** (overseas 回国 mode) | 杭州播播科技有限公司 (NetEase) | no number on the pages fetched | Win, Mac, iOS, Android, consoles | None | U | Non-commercial personal use; 回国 covers China-server games, game and voice platforms and NetEase Cloud Music only, **not general web or video** | Not a general egress |

Also found but not examined (App Store seller in brackets):
- 夏时国际 (Guangzhou Zhuodao Technology)
- GoLink回国 (Jiangsu Junchang Information Technology)
- LinkCN (lonlife inc.)
- SeaWhale 海鲸 (IGOODIN LIMITED)
- 归巢回国 (HK Guichao Technology)
- HiCN (Joy Play Technology)
- 极速86 (BeiJing ShenHouZiShu Technology)

## 1a. Licence check (1 Dec 2026)

Method:
- We asked Qwen (chat.qwen.ai, web search on) to look up the six licence numbers and five ICP filings.
- Its two answers disagreed on several fields. For example, one gave a B2 (information services) licence the B13 category, which is a B1 service.
- So only what we then fetched and read ourselves is kept below.
- 51miit.com is a licensing agency that republishes MIIT lists and registry entries. It is a third-party copy, so these items are **R+**: better than a report, but not the MIIT original.
- Prompt, answer and fetched pages are in `data/external/research-2026-11/huiguo/miit-check-2026-12-01/`.

| Licence | Holder | Category and scope | Source | Result |
|---|---|---|---|---|
| B1-20251279 | 成都飞欧比网络科技有限公司 (Transocks) | 国内互联网虚拟专用网业务 (B13) + 互联网接入服务业务 (B14). It is a cross-region licence, so its scope is national | MIIT issuance list 2025 no. 13 (from 24 Apr 2025), entry 73, as republished by 51miit.com | **Confirmed (R+).** First issued in 2025, so Transocks ran from about 2016 to 2025 without a VPN licence |
| B1-20231050 | 湖南精准量科技有限公司 (番茄) | B13 only, national | 51miit.com registry entry; credit code 91430104MA4TA4823U | **Confirmed (R+).** Qwen's "B14 too" not confirmed |
| B1.B2-20213797 | 厦门科臻赛科技有限公司 (QuickFox footer name) | B13, national (B2 part not listed) | 51miit.com registry entry; credit code 91350213MA8TE7MA59 | **Confirmed (R+).** The licence holder is the footer company, not the App Store seller |
| B1-20182888 | 广州市小弹壳网络科技有限公司 (Fly2CN) | B13 (the page does not show scope) | Footer of huashengdaili.com (花生代理), which the same company runs. 花生代理 sells "国内IP代理" (mainland IP proxies) | **Displayed by operator (V).** The Fly2CN developer also sells a Chinese IP-proxy service |
| 川B2-20180414 | 成都飞欧比 | B25 information services, Sichuan | operator footer only | Not checked |
| 京B2-20170814 | 北京初联 (快帆) | B2, Beijing | operator page only | Not checked. Qwen's "B13" is impossible for a B2 number |

Also found:
- A 2024 analysis of Transocks (blog.bgme.me) links to Sichuan Communications Administration notices of 2023. They list the operator's app for infringing user rights, and one is a takedown notice (APP 下架 通报, 2023 batch 9) (R; the notices themselves were not fetched).

Excluded as not mainland: Western VPNs that list a "China" location (Proton, CyberGhost, PureVPN, PIA, Hotspot Shield, Ivacy). Their China servers are virtual locations hosted outside the country (CN-EGRESS-OPTIONS §2.5).

## 2. Legal frame (China)

**Cross-border lines need MIIT approval.**
- MIIT notice 工信部信管函〔2017〕32号 bans cross-border business over self-built or leased dedicated lines or VPNs without MIIT approval (V, cac.gov.cn text).
- It also limits carriers' international leased lines to the customer's own internal office use.

**No value-added licence covers this business.**
- In the 2015 telecom catalogue, international carriage is a basic telecom service (A11-4, A14-1, A14-4), held in practice only by the three state carriers.
- B13 (IP-VPN) and B22 are defined as domestic services, and B14 (internet access) does not cover international carriage.
- So a B1 IP-VPN licence, as shown by Transocks and Fanqie, authorises a domestic VPN. It does not clearly authorise carrying traffic from users abroad into China (our reading; not tested in court).

**Traffic must use the state gateways.** The 1996 interim rules on international networking (Art. 6) require international connections to go through the state's international gateway channels.

**Enforcement so far.**
- **Criminal:** there are 非法经营罪 convictions for VPN sellers, but all concern outbound 翻墙 services (R).
- **Civil, one case:** in December 2023 the Chengdu Intermediate Court held an accelerator company liable to Youku for unfair competition and awarded CNY 320k, because it let overseas users reach Youku's domestic version (R). The court did not rule on telecom licensing.
- **Regulators:** we found no MIIT or CAC action aimed at 回国 accelerators.

**Licensed alternatives.**
- Carriers sell enterprise international private lines and SD-WAN, for the customer's own use only and not for resale.
- We found no carrier selling a consumer mainland-IP service.

## 3. What it means for the Observatory

**Only two services show a B1 IP-VPN licence, and the operator matches the seller:** Transocks and Fanqie.
- Even these are on uncertain legal ground for inbound cross-border carriage.
- Transocks explicitly bans automated use.

**The others fall into two groups:**
- **No licence shown:** most of them.
- **Opaque or mismatched operators:** THROB FINGERS, GoldenBean, Bilin/POBO, SpeedCN, QuickFox's three names.
- Some have privacy practices that contradict their store labels (极闪).

**None offers a documented SOCKS, Shadowsocks or WireGuard endpoint for a server.**
- Using any of them to fetch Chinese government pages automatically would breach the terms (Transocks, Malus) or rest on terms we could not read.
- Our traffic would also pass through operators we cannot identify.

**Conclusion: unchanged.** We do not use 回国 accelerators for the Observatory's fetching.
- The route stays a fetch worker on Alibaba Cloud International in a mainland region (CN-EGRESS-OPTIONS §3). Its operator is identified, its licences are the provider's, and its terms allow our own workloads.
- At most, one manual test of Transocks on a personal device, by Fabio and with his own account, could confirm whether its exit really is in mainland China. That is for information only.

## Changelog
- 2026-11-29: first version (16 services examined, 7 more listed; legal frame).
- 2026-12-01: §1a licence check via Qwen web search plus our own fetch of the cited pages; 4 licences confirmed or displayed, 2 not checked.
