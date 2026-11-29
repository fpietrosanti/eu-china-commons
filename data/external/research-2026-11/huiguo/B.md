# 回国 accelerators: batch B (research date 2026-11-29)

Labels: **V** = verified on a page I fetched (URL given), **R** = reported by a third party (URL), **U** = unknown / not found.
App Store data comes from `https://itunes.apple.com/lookup?id=<id>&country=us` (seller, developer, dates) and `https://apps.apple.com/us/app/id<id>` (IAP list, privacy label). "CN storefront" means the same lookup with `country=cn`, where resultCount 1 means the app is listed in the China App Store.
I could not get independent ICP or licence confirmation: icp.chinaz.com returned "更新维护", beianx.cn returned an unrelated page, and MIIT lookups require a CAPTCHA, so I skipped them. Every licence number below is **self-declared**.

---

## 1. 番茄加速器 (Fanqie)

1. **Sites/domains**: V https://www.fanqiejsq.com/ (title "番茄加速器官网"); V https://www.haiwaijiasuqi.com/ (title "番茄加速器 - 海外回国加速器的首选". Same page template and the same 服务条款/隐私协议 paths, but its footer shows **no** operator name or ICP number). The App Store seller URL is www.fanqiejsq.com (V lookup id6448979221).
2. **Platforms**: V Windows, macOS, iOS, Android (fanqiejsq.com homepage). haiwaijiasuqi.com also says it supports "Android 系统的TV电视盒子" (V). The privacy policy mentions per-app split acceleration (分应用加速) (V https://www.fanqiejsq.com/privacy/). Manual config, SOCKS5, Shadowsocks, Clash, WireGuard or API: U (none documented). Google Play: U (no listing found in a Play search).
3. **Company**: V the footer says "运营主体：湖南精准量科技有限公司" (fanqiejsq.com). V App Store seller "Hunan Precision Technology Co., Ltd", app id6448979221, released 2023-06-20 (lookup and apps.apple.com/us/app/id6448979221). V the privacy policy gives the registered/office address "长沙高新开发区尖山路18号中电软件园…" (Changsha, Hunan) (https://www.fanqiejsq.com/privacy/). V the terms name the operator 湖南精准量科技有限公司 (https://www.fanqiejsq.com/service/). Unified social credit code: U (search found nothing).
4. **Authorisations**: V the fanqiejsq.com footer shows "互联网虚拟专用网业务许可证：B1-20231050", "网站ICP备案号：湘ICP备2023004234号-2", "湘公网安备: 43010402003239号" and "APP备案号：湘ICP备2023004234号-3A". All are self-declared. Third-party confirmation: U. The licence holder named on the site is the same entity as the operator and the App Store seller (V). Compliance wording: V the site says it serves "面向海外用户的回国加速器", "改善符合第三方服务规则的网络连接质量", and that third-party account and copyright rules still apply. V the app is listed on the CN storefront.
5. **Mainland exit**: V it claims "全球回国节点" and "回国线路" (vip page). It names no mainland cities. Independent evidence: U.
6. **Prices/devices**: V https://www.fanqiejsq.com/vip/ (updated 2026-09-03):
   - 游戏+影音: ¥28/30 days (first top-up), ¥208 per quarter (buy 3 get 6 months), ¥418 per half-year (12 months), ¥768 per year (24 months).
   - 影音: ¥18/30 days, ¥149, ¥298, ¥548 for the same periods.
   - **2 devices online** on both plans. Payment by Alipay, WeChat, PayPal, Google or Apple.
   - Free trial: 1 hour on login plus 24 hours on registration.
   - V App Store IAP: 影音1个月 $6.99, 游戏+影音1个月 $9.99, 影音12个月 $79.99, 游戏+影音12个月 $99.99, vip1周 $1.99, and more.
7. **ToS**: V https://www.fanqiejsq.com/service/ (updated 2026-09-01). Users must be 18 or older. Prohibitions include "编译、使用或分发番茄加速器运行的IP地址列表", unauthorised probing or connecting of devices, and illegal use. Software licence is non-exclusive and limited, with no reverse engineering. It does **not** explicitly say personal-use-only or overseas-only. It has no explicit server or automation clause beyond those above (U). The privacy policy collects MAC address (guest accounts), installed-app list and IP (V).
8. **News/actions**: U (none found).

## 2. SpeedCN (App Store id1472482926)

1. **Sites**: V the App Store privacy-policy link points to http://speedcn.in/help/privacy (apps.apple.com/us/app/id1472482926). V speedcn.in serves a Vue single-page app titled "SpeedCN". Its TLS certificate chain failed verification from my host. Its meta keywords include "翻墙回中国" and name competitors "Malus,穿梭,飞鱼". V speedcn.com is only a parked redirect to /lander and is not the service.
2. **Platforms**: V iOS/iPadOS, plus Apple-silicon Mac via the App Store. V the speedcn.in JS bundle has a "Windows" icon and a /download route, so a Windows client is likely but its content was not readable. Android: U. Manual config or API: U. V the description says it is not an HTTP proxy and tunnels "all APPs" at device level (VPN mode), with no registration needed.
3. **Company**: V App Store seller "Beijing ChuanYouYun Technology Co.,Ltd". The developer (artist) name is "深圳传优云科技有限公司" (Shenzhen) and the copyright line says "© 2019 Beijing ChuanYouYun Technology Co., Ltd." (lookup and app page). **The two disagree on the city: Beijing for the seller, Shenzhen for the developer.** Social credit code: U.
4. **Authorisations**: ICP, B1 and 公安备案: U (not visible on any page I could read). V the app is listed on the CN storefront. Compliance claims: U.
5. **Mainland exit**: V the description claims "high-quality return network lines" and smart routing. No cities are named. Evidence: U.
6. **Prices**: V App Store IAP: 黄金VIP月卡 $5.99, 钻石VIP月卡 $11.99, 黄金季卡 $14.99, 钻石季卡 $29.99, 黄金年卡 $47.99, 钻石年卡 $94.99. It also advertises a free tier. Device limit: U.
7. **ToS**: U (the terms are inside the JS app and could not be read).
8. **News**: V the app was last updated on 2022-08-15 (v4.13), which suggests it is dormant (lookup). Takedowns: U.

## 3. KanCN (App Store id1669671070)

1. **Sites**: V https://www.maniscn.com/ (App Store seller URL). It is a JS single-page app titled "KanVNTV Game acceleration", and its page logo text is "KanCNTV". The ToS is at https://www.maniscn.com/tos.html and the privacy policy at /privacy.html; both are the same JS app and their text is not in the HTML.
2. **Platforms**: V iPhone, iPod touch and Apple-silicon Mac (app page; no iPad listed). Other platforms: U. Manual config: U.
3. **Company**: V App Store seller "Beijing yunwang Internet Technology Co., Ltd" and developer name "VPN China Network". V the site bundle footer says "Copyright 2022 - 2023 Beijing yunwang Internet Information Technology Co., Ltd", email bjyunwanghulian@163.com, and "Room 1006, Lin10, No. 84, Wenquan Road, Wenquan Town, Haidian District, Beijing" (https://www.maniscn.com/js/index.b87fd31a.js). Chinese name and credit code: U.
4. **Authorisations**: ICP, B1 and 公安: U (none on the site). V the description says "本产品是海外用户专用回国加速器，严守中国法律要求，无法为中国大陆地区用户提供'翻墙'服务". V the app is listed on the CN storefront.
5. **Mainland exit**: V the description claims "一键回国" and "智能VPN隧道直通CDN". V the site copy is generic and says "available across 30 countries, with over 2000 servers". Mainland cities: U.
6. **Prices**: V App Store IAP: VIP周卡 $1.99, 月卡 $5.99, 季卡 $22.99, 年卡 $69.99, as auto-renewing subscriptions. Devices: U.
7. **ToS**: U (unreadable). V the description says the service is for overseas users only.
8. **News**: V last updated 2024-03-04 (v1.0.9). Actions: U.

## 4. 极闪回国加速器 (App Store id6449271386)

1. **Sites**: V the seller URL https://www.cyclonefast.site is a placeholder web template ("Copyright © 2019.Company name", "网页模板"). V the privacy policy is at https://www.cyclonefast.site/clfys.html and is titled "**海归加速器**隐私政策". The App Store description also calls the app "海归加速器".
2. **Platforms**: V iOS, iPadOS and Apple-silicon Mac only (app page). Other platforms and manual config: U.
3. **Company**: V App Store seller "Zhejiang Shuizhou Network Technology Co., Ltd." and developer name "WaterZhou Moblie" (sic). The copyright line says "© ChenYunLi", which looks like an individual's name (app page). Website operator: U. Credit code: U.
4. **Authorisations**: ICP, B1 and 公安: U. V the description says "本应用在中国大陆地区仅能加速大陆地区能访问的境外网络加速！并不能绕过地区限制！". V the app is listed on the CN storefront.
5. **Mainland exit**: V it claims "一键快速连接国内" and "全球专线". Evidence: U.
6. **Prices**: V the app is free, "Contains Advertising", and the US page lists no IAP. Devices: U.
7. **ToS**: U. V the privacy policy claims "无日志网络", but says it logs total bandwidth, collects MAC address (guest accounts) and collects geolocation (auto line selection). V the App Store privacy label says "Data Not Collected", which contradicts the policy.
8. **News**: V released 2023-07-01, last updated 2026-06-19 (v2.3). Actions: U.

## 5. Malus加速器 (App Store id1476233789)

1. **Sites**: V https://getmalus.com/ ("Malus 官网：getmalus.com"). The page also links to "国际版加速", which was not explored.
2. **Platforms**: V Windows, iOS, Android, macOS (Beta), Android TV and a **Chrome browser extension** (homepage). V Google Play package com.getmalus.malus has 100K+ downloads (https://play.google.com/store/apps/details?id=com.getmalus.malus). Manual config, SOCKS5 or API: U.
3. **Company**: V App Store seller "STARBUFFER PTE. LTD" and developer "STARBUFFER" (lookup). V Google Play "About the developer" says "STARBUFFER PTE. LTD., adm@starbuffer.com, 6 RAFFLES QUAY #14-06, Singapore 048580, +1 609-735-6844" (Play page above; note the US phone number). The website footer only says "© 2026 Malus" and gives contact hi@getmalus.com and WeChat 公众号 getmalus. The terms and privacy policy name no legal entity (V https://getmalus.com/terms, https://getmalus.com/privacy). Chinese entity: U.
4. **Authorisations**: V no ICP, B1 or 公安 number on the homepage. V the app is **not** listed on the CN storefront (lookup country=cn returns 0 results). V the App Store says "Malus 无法为中国大陆地区用户提供服务". V the homepage uses the wording "最简单**翻墙**回国加速". V the terms (§9) refer to "中华人民共和国法律规定的禁止…内容".
5. **Mainland exit**: V it claims "全球回国专线" and "覆盖全球高速回国节点" (homepage, /buy). Cities and evidence: U.
6. **Prices/devices**: V App Store IAP: VIP 1 month $4.99, Game 1 month $7.99, VIP 90 days $18.99, VIP 360 days $54.99, VIP 720 days $84.99, Game VIP 360 days $89.99, and more. V the website offers a first month "低至¥9.9" and refunds of up to 30 days. V /buy: **standard plan 3 devices, premium (game) plan 5 devices**, with payment in USD or CNY. It has a free tier with limited bandwidth.
7. **ToS**: V https://getmalus.com/terms §1.1 says content is "仅供您个人而非商业性使用". It prohibits "任何形式或规模的刮取" (scraping), hacking, and "使用非企业签约帐号，经常在多个国家/地区进行切换". It also prohibits modifying, renting, selling or mirroring the service. An explicit overseas-only clause is in the App Store text (V), not in the ToS.
8. **News**: U (a search found no takedown reports). V the app is active (updated 2026-04-24, v6.1.3) and has been on the store since 2019-09-20.

---

## Additional services (not in the given list)

### 6. 比邻回国加速器 Bilin (App Store id6478948233)

1. **Sites**: V https://www.bilin.app/
2. **Platforms**: V Windows, Android, iOS and Mac (M-series only) on the site. The footer shows Windows and Android as "敬请期待", which is inconsistent. Manual config: U.
3. **Company**: V App Store seller "Leigod Wuhan Information Technology Co., Ltd" and developer name "雷神武汉信息技术有限公司" (the 雷神 game-accelerator group). **But** the website footer and the user agreement say the developer is "**POBO TRADING LIMITED**" (V https://www.bilin.app/userProtocol). So the App Store seller and the website operator are different entities.
4. **Authorisations**: ICP, B1 and 公安: U (none on the site). V the App Store says "使用本产品请遵守中国地区和服务器所在地法律，合规的应用进行加速". V the app is listed on the CN storefront.
5. **Mainland exit**: V it claims "运营商特级专线，全球覆盖5000+节点" and "直连国内". Evidence: U.
6. **Prices**: V App Store IAP: 月卡 $4.99 to $5.99, 季卡 $8.99 to $23.99, 年卡 $31.99, Premium VIP monthly $7.99. Devices: V "多设备", with no number given.
7. **ToS**: V the user agreement says the account belongs to the company and only a revocable non-exclusive right is granted. It prohibits content harming "国家安全、祖国统一、社会稳定", IP infringement, mirroring and derivative services. Personal-use or automation clauses: U.
8. **News**: U.

### 7. Sixfast / 六毫秒加速器 (App Store id1511888409)

1. **Sites**: V https://www.sixfast.com/
2. **Platforms**: V Windows, Android, iOS, Microsoft Store, macOS, Android TV and a Chrome extension ("手机+PC+平板+TV+Mac+Chrome插件", https://www.sixfast.com/pay). Manual config: U.
3. **Company**: V the footer says "成都超游猫科技有限公司". V App Store seller "Chengdu Chaoyoumao Technology Co.,Ltd" (Chengdu, Sichuan), so the two match. Credit code: U.
4. **Authorisations**: V the footer shows "蜀ICP备2020025877号-3" and "川公网安备51019002006296" (self-declared). V **no B1 or VPN licence** is displayed. V the app is listed on the CN storefront.
5. **Mainland exit**: V it claims "国内专线", "150+ 专线 专属回国通道" and "100+ 节点". Cities: U.
6. **Prices/devices**: V the homepage says "6端5台", meaning up to 5 devices online. V /pay: VIP 3 devices, SVIP 5 devices, payment by WeChat, Alipay or PayPal, and a 3-day no-reason refund. V App Store IAP: VIP连续包月 $6.99 to $7.79, SVIP连续包月 $11.99 to $12.49.
7. **ToS**: U (the member agreement page https://ilinky.sixfast.com/member-agr is rendered by JS and was not readable).
8. **News**: U.

### Other names seen in App Store searches, not researched (seller, from the iTunes Search API)

- 夏时国际加速器: Guangzhou Zhuodao Technology Co., Ltd., id1117203062, since 2016. zhoodoo.com is now a cloud-hosting page.
- GoLink回国: Jiangsu Junchang Information Technology, huiguo520.com, id1639294797.
- LinkCN: lonlife inc., 51linkcn.net, id1397769922.
- SeaWhale 海鲸: IGOODIN LIMITED, huiguo.live.
- 归巢回国: HK Guichao Technology, guichao.win.
- HiCN: Joy Play Technology.
- 极速86: BeiJing ShenHouZiShu Technology.

## Regulatory context

R: MIIT's January 2017 notice on cleaning up internet-access services bars cross-border operations over self-built or leased lines (including VPN) without telecom-authority approval (CNA, https://www.cna.com.tw/news/acn/201701230261.aspx). I found no specific enforcement against the services above (U).
