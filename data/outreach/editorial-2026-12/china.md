# China-side editorial outlets: contributions (ticket #4)

Retrieved 2026-12-15. Fields as in `china.jsonl` (33 rows).

## Method and limits
- The home tunnel was down on 15 Dec 2026 (`via-casa stato`: SPENTO, checked three times). Pages were therefore fetched from the datacentre IP, one request per 5 s per host, robots.txt honoured (ftchinese.com and zhuanlan.zhihu.com disallow our agent: not fetched), no logins, no CAPTCHA solving. Mainland hosts that refuse datacentre IPs are in the gaps and in `data/outreach/expansion-2026-12/captcha-queue.tsv` (segment editorial-cn). Retry through the tunnel.
- No Europe editorial list exists yet in the repository (`data/outreach/editorial-2026-12/` was empty), so the field set follows the task text.
- Evidence: A only where the outlet's own submission rule was read (The Diplomat, Sixth Tone, Guancha). C = the outlet's own page shows a contribution link but the rules were not read. B = outlet's own contact page read, no op-ed rule. D = lead from model knowledge, never a fact. Everything about registration, real-name rules and state affiliation marked D in the risks column is unverified.

## Ranked top 20 (fit, then evidence level)

| # | Outlet | Fit | Ev. | Accepts unsolicited | Address or form |
|---|---|---|---|---|---|
| 1 | 开源社 / KAIYUANSHE | 5 | D | unknown | unknown |
| 2 | The Diplomat / The Diplomat | 4 | A | yes | 'Write for Us' web form linked from the contact page (form URL not captured); postal: Dipl |
| 3 | InfoQ中国 / InfoQ China (Geekbang) | 4 | C | yes (link only) | Web contribution entry (page is a JavaScript shell; form not read). Home page shows '我要投稿' |
| 4 | 开放原子开源基金会 / OpenAtom Foundation | 4 | C | unknown | foss-project@openatom.org (per china-side.jsonl) |
| 5 | 开源中国 / OSCHINA | 4 | D | unknown | unknown (blog/news submission page not located) |
| 6 | 微信公众号 (guest posting) / WeChat Official Accounts | 4 | D | unknown | guest post via an account owner (e.g. KAIYUANSHE, OpenAtom, a university lab) |
| 7 | 中国欧洲学会 / 复旦大学欧洲问题研究中心 / Chinese Association for European Studies / Fudan Center for European Studies | 4 | D | unknown | unknown |
| 8 | 中国信息通信研究院《信息通信技术与政策》 / CAICT, 'Information and Communications Technology and Policy' | 4 | D | unknown | unknown |
| 9 | 六度 / 第六声 / Sixth Tone | 3 | A | yes | contribute@sixthtone.com (pitch first) |
| 10 | 观察者网 / Guancha.cn (Observer Network) | 3 | A | yes | zhuanlan@guancha.cn |
| 11 | 中国日报 / China Daily | 3 | B | unknown | Contact page lists editor@chinadailyusa.com (editorial, US), editor@mail.chinadailyuk.com  |
| 12 | CSDN / CSDN | 3 | C | yes (self-description) | self-service blog; account required |
| 13 | CCF通讯 (CCCF) / Communications of the CCF | 3 | C | yes (link only) | Home page menu item 'CCCF投稿' (target not read) |
| 14 | 中国国际问题研究院 / China Institute of International Studies (CIIS) | 3 | D | unknown | unknown |
| 15 | 上海国际问题研究院 / Shanghai Institutes for International Studies (SIIS) | 3 | D | unknown | unknown |
| 16 | 清华大学战略与安全研究中心 / CISS Tsinghua | 3 | D | unknown | unknown |
| 17 | FT中文网 / FT Chinese | 3 | D | unknown | unknown |
| 18 | 德国之声中文网 / DW Chinese | 3 | D | unknown | unknown |
| 19 | 法广中文网 / RFI Chinese | 3 | D | unknown | unknown |
| 20 | 澎湃新闻 (澎湃号, 思想市场) / The Paper | 3 | D | unknown | unknown (澎湃号 account registration is organisation-based, D) |

## Findings
1. Only three outlets state an open submission rule on their own page: The Diplomat (form), Sixth Tone (contribute@sixthtone.com, pitch first) and Guancha (zhuanlan@guancha.cn). All three accept pieces from outside, but none is a natural home for an EU-China open-source policy text, and Guancha carries association risk.
2. The best topical fits (KAIYUANSHE, OSCHINA, OpenAtom, CAICT, CCF, European-studies journals) published no submission rule we could read. Realistic route: co-publication through a partner (KAIYUANSHE annual report, a COSCon talk, a WeChat guest post via a partner account), not a cold submission.
3. A foreign individual: nothing on the three A pages excludes it. For mainland platforms (WeChat, Zhihu, CSDN, 36Kr, 澎湃号) account registration is real-name and often mainland-phone based (D); a Chinese partner as author or account holder is the safer sender.
4. Content rules: mainland outlets publish only within PRC rules and may edit or take down text. The topic (open source, standards, CRA/SBOM) is low-sensitivity if kept to evidence; text on export controls, sanctions or data localisation is higher risk. State media (China Daily, Global Times, CGTN) bring association risk for a neutral project (CGTN sanctioned by Ofcom, D).
5. Chinese-language outlets run abroad (FT中文网, DW, RFI) are blocked in the mainland (D) and reach diaspora readers, not the target audience.

## Gaps (retry via the tunnel)
- Not read: KAIYUANSHE (connection reset), OSCHINA (JS shell), InfoQ rules (JS shell), 澎湃 (403), 36Kr (anti-bot page), 虎嗅 (timeout), CICIR (timeout), CSDN main site (521), Caixin about (403), The Diplomat /submissions (403) and the form URL, WeChat and Zhihu (robots, login).
- Not located: CAICT journal site, 《开源软件》, 中国欧洲学会 and Fudan centre domains, UIR, China Daily op-ed policy, Global Times submission rule, Sixth Tone fees.
- All pay, licence, length, lead time, reach figures: unknown except where noted; no outlet page read gave them.

## All rows

| Outlet | Type | Ev. | Fit | Submission page | Risks |
|---|---|---|---|---|---|
| The Diplomat / The Diplomat | magazine (US, English) | A | 4 | https://thediplomat.com/contact/ | Outside China: no PRC content rules, no Chinese-entity sender needed. Foreign individuals can submit. Editorial line on China is critical; a joint EU-China-comm |
| 六度 / 第六声 / Sixth Tone | news site (Shanghai, English) | A | 3 | https://www.sixthtone.com/contribute | State-owned (Shanghai United Media Group, D) and subject to PRC content rules; ICP record shown in footer. Stories are about ordinary Chinese life; digital-comm |
| 观察者网 / Guancha.cn (Observer Network) | news and opinion portal | A | 3 | https://www.guancha.cn/about/about.shtml | Strongly nationalist-leaning readership; EU-China cooperation framed through a sovereignty lens could fit, but association risk for a neutral commons project. P |
| InfoQ中国 / InfoQ China (Geekbang) | tech media | C | 4 | https://www.infoq.cn/contribute | Rules unread; technical-author norm: first-hand engineering content, not policy advocacy. Account needs mainland-style registration (D). PRC rules apply. |
| 开源社 / KAIYUANSHE | NGO (open-source society) | D | 5 | unknown | Best topical fit (annual report 《开源社年度报告》, blog, COSCon). Site reset the connection from the datacentre; submission norms for the annual report and blog not rea |
| 开源中国 / OSCHINA | open-source community and media | D | 4 | unknown | Home page is a JavaScript shell (33 chars). Community blog accounts likely need phone verification (D). Platform is under PRC rules. Gitee is a related service. |
| 开放原子开源基金会 / OpenAtom Foundation | foundation | C | 4 | unknown | Home page read (news, public-interest activities, cooperation menus); no contribution rule found. Foundation under MIIT supervision (D): any co-publication woul |
| CSDN / CSDN | developer blog platform | C | 3 | unknown | Self-publishing, so no editor decision; account needs mainland phone (D). Large reach for developers but low authority. www.csdn.net returned 521. |
| CCF通讯 (CCCF) / Communications of the CCF | society magazine (China Computer Federation) | C | 3 | unknown | Academic computing audience; articles are usually invited, authors CCF members (D). Foreign individual: unknown. Paid and length unknown. |
| 中国国际问题研究院 / China Institute of International Studies (CIIS) | think tank (MFA-affiliated) | D | 3 | unknown | Foreign-ministry think tank; journal 《国际问题研究》 (D). Submission through the editorial office; a foreign individual is unlikely without an institutional sponsor. P |
| 上海国际问题研究院 / Shanghai Institutes for International Studies (SIIS) | think tank | D | 3 | unknown | Journal 《国际展望》 (D). Think-tank journals expect a Chinese institutional affiliation; policy-line review. |
| 清华大学战略与安全研究中心 / CISS Tsinghua | university think tank | D | 3 | unknown | Has an English-language podcast and commentary (home page). Exchange more likely by invitation or event than by submission. |
| 中国日报 / China Daily | state newspaper | B | 3 | unknown | State media: published pieces must follow the official line; Europe edition (London) exists. Unclear whether a foreign individual's unsolicited op-ed is accepte |
| 环球时报 / Global Times | state tabloid | D | 2 | unknown | Nationalist tone; association risk. Opinion section (Observer, Viewpoint, Global Minds) read; no submission rule found; /about-us/contact.html is 404. |
| CGTN / CGTN (China Global Television Network) | state broadcaster | D | 2 | https://www.cgtn.com/about-us | State broadcaster, sanctioned by Ofcom in 2021 (D); association risk in the EU. Opinion section exists; no rule read. |
| 财新 / Caixin / Caixin Global | business magazine | D | 2 | unknown | Has an Opinion section; /about 403 to automated fetch. Pieces are mostly staff or commissioned. |
| FT中文网 / FT Chinese | Chinese-language edition, run abroad (FT) | D | 3 | unknown | Blocked in mainland China. Contributions mostly commissioned. Not fetched because robots.txt disallowed us. |
| 德国之声中文网 / DW Chinese | public broadcaster, Chinese service | D | 3 | unknown | Blocked in mainland China (D). Opinion pieces commissioned; no rule read. |
| 法广中文网 / RFI Chinese | public broadcaster, Chinese service | D | 3 | unknown | Blocked in mainland China (D). Opinion pieces commissioned; no rule read. |
| 澎湃新闻 (澎湃号, 思想市场) / The Paper | news platform (Shanghai) | D | 3 | unknown | Home returned 403 to automated fetch (queued). 澎湃号 needs a registered entity (D); 思想市场 takes essays, mostly from scholars (D). |
| 36氪 / 36Kr | tech and venture media | D | 3 | https://36kr.com/contribute | Security check page (Volcano Engine) shown; not bypassed. Author registration needs a mainland identity (D). |
| 虎嗅 / Huxiu | tech and business media | D | 3 | unknown | Home timed out from the datacentre; queued. |
| 少数派 / sspai | tech lifestyle media | D | 2 | unknown | Consumer-tech readers, poor topic fit. JS shell; not read. |
| 第一财经 / Yicai | business media | D | 2 | unknown | Home page read (489k chars) but no contribution link found by keyword scan. |
| 知乎专栏 / Zhihu Columns | Q&A and blogging platform | D | 3 | unknown | Real-name verification and mainland phone are required for accounts (D); foreign users often cannot register. Content subject to takedown. |
| 微信公众号 (guest posting) / WeChat Official Accounts | platform | D | 4 | unknown | Own account: real-name registration, and individual accounts for foreigners are restricted (D, to verify). Guest posts through an existing account are the pract |
| 中国欧洲学会 / 复旦大学欧洲问题研究中心 / Chinese Association for European Studies / Fudan Center for European Studies | academic society, university centre | D | 4 | unknown | Journal 《欧洲研究》 is at CASS Institute of European Studies (D). Best-fit academic audience for EU-China, but needs a Chinese-language peer-reviewed text; domain no |
| 中国现代国际关系研究院 / China Institutes of Contemporary International Relations (CICIR) | think tank (MSS-affiliated, D) | D | 2 | unknown | Home timed out. Security-service affiliation: contact would be sensitive. |
| 国际关系学院 / University of International Relations | university | D | 2 | unknown | Security-service affiliation (D); not fetched. |
| 中国信息通信研究院《信息通信技术与政策》 / CAICT, 'Information and Communications Technology and Policy' | research-institute journal | D | 4 | unknown | caict.ac.cn answered 412 in the earlier round and ictp.caict.ac.cn does not resolve; no journal site located. Good topic fit (digital policy, open source white  |
| 《开源软件》期刊 / Open Source journals (name unverified) | journal | D | 3 | unknown | No journal of that exact title verified; do not cite. |
| SupChina / SupChina | English-language China news (US) | C | 2 | unknown | Site shows the Serica Initiative non-profit; current activity unknown (page content looks dated, #tangshan). /contact-us/ 404. |
| China Brief (Jamestown) / China Brief | US think-tank newsletter | D | 2 | unknown | jamestown.org/programs/chinabrief/ and /contribute/ returned 404; China-security focus, weak fit. |
