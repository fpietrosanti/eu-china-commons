# 回国 consumer accelerators, batch A: Transocks, Kuaifan, QuickFox, Fly2CN

Research date: 2026-11-29. Labels: **V** = verified on a page I fetched (URL given); **R** = reported by a third party; **U** = unknown.
App Store data comes from the store pages and the iTunes lookup API (`https://itunes.apple.com/lookup?id=<id>&country=<cc>`), fetched 2026-11-29.
I did not query beian.miit.gov.cn or tsm.miit.gov.cn. The ICP and licence numbers below are as the operators display them in their own footers. They are not independently confirmed.

---

## 1. Transocks 穿梭 (App Store id1171836473)

**1. Websites and domains**
- V: https://www.transocks.com.cn (App Store sellerUrl) and https://www.transocks.com. Both serve an identical page.
- V: Payment is at pay.transocks.com.cn. Other contacts are marketing@tran.so, transocks@qq.com and payment@transocks.com. Source: https://www.transocks.com.cn/information.html?item=terms
- V: A second iOS listing exists, "穿梭Transocks-海外华人爱用vpn", id1345035954, found via search results. I did not open it.

**2. Apps and platforms**
- V: The site lists iOS (App Store, plus TestFlight for China Apple IDs), Android (Google Play `com.fobwifi.normal`, direct APK, and many Chinese Android stores), HarmonyOS (鸿蒙应用商店), Windows 32/64-bit plus Microsoft Store, Mac App Store plus a DMG, Android TV (`com.fobwifi.transocks.tv`, "CSTV"), Chrome and Edge extensions (Chrome Web Store id ikobbjiomdcedikdmkfhlhoagpailcbh), and a 穿梭路由器 (its own router hardware, sold and shipped, managed from the app). Sources: https://www.transocks.com.cn and https://www.transocks.com.cn/js/data.js
- V, manual config: the help page tells PC users that if an app needs a manual proxy, they can set "代理服务器：127.0.0.1，代理端口：1080" (a local proxy exposed by the client). The page documents no Shadowsocks, Clash, WireGuard or API config. https://www.transocks.com.cn/information.html?item=terms

**3. Company**
- V: The App Store seller and developer is **Chengdu Fobwifi Networks Technology LLC**. https://apps.apple.com/us/app/id1171836473
- V: The site's About page names 成都飞欧比网络科技有限公司, located in 成都市, 四川省. https://www.transocks.com.cn/information.html?item=terms
- U: Google Play developer name. The Play page did not render.
- U: Unified social credit code (USCC).

**4. Chinese authorisations** (from the footer of https://www.transocks.com.cn)
- V: **蜀ICP备18024647号-1**
- V: **川公网安备51019002002935号**
- V: **互联网虚拟专用网业务许可证 B1-20251279**, also shown as **互联网接入服务业务许可证 B1-20251279**. This is a national B1 licence numbered for 2025, covering IP-VPN and Internet access.
- V: **增值电信业务经营许可证 川B2-20180414**
- U: Licence holder. Not checked on tsm.miit.gov.cn. The footer gives no holder name, but the site's About page names 成都飞欧比, which matches the App Store seller.
- V, compliance claim (App Store description): the service does not support social, government or 违规 (non-compliant) apps and sites. Users must follow "中国大陆地区和服务器所在地法律". https://apps.apple.com/us/app/id1171836473

**5. Mainland exit**
- V: The PC help page says the "网页智能模式" accesses Chinese sites "通过穿梭代理使用中国IP", and that global mode routes all traffic through a Chinese IP. https://www.transocks.com.cn/information.html?item=terms
- V: The App Store description claims "hundreds" of direct servers in China plus transit servers in several countries.
- U: Exit cities. None are named.

**6. Prices and device limits**
- V (App Store US, in-app purchases): $4.49 per month, $11.49 per quarter, $40.99 per year (subscriptions). Also $4.99 for 30 days, $11.99 for 90 days, $39.99 for 360+60 days, and two tip items at $2.99 and $7.99. https://apps.apple.com/us/app/id1171836473
- V (site, manual PayPal or Alipay top-up): USD 4.5 per 30 days, 13.5 per 90 days, 45 per 360 days. The homepage says "低至￥0.72/天".
- V: The mobile free tier has ads and no line selection.
- V: **3 devices** simultaneously per VIP account ("一个账户支持三台设备同时在线").

**7. Terms**
- V: Terms revised 2024-09-04. They grant a "有限的、非排他的、个人的、不可转让的" licence. They prohibit using "机器人，蜘蛛，刮板或其他自动方式" to access the site or service without prior written permission, as well as port scanning, spam and open-proxy scanning. https://www.transocks.com.cn/information.html?item=terms
- V: The App Store description says the app cannot serve users located in mainland China and does not accelerate China game servers.
- U: The terms have no explicit clause against running the service on servers. They only prohibit "未经授权的方式利用…增加网络容量".

**8. News, regulation and removals**
- V: The help FAQ (undated; the TestFlight notice in it is signed 穿梭团队 2019-02-01) says "穿梭在中国区App Store不再提供". In other words, the app was removed from the China storefront, and China-ID users are sent to TestFlight. https://www.transocks.com.cn/information.html?item=terms
- V: A contradicting data point: the iTunes lookup API for id1171836473 with country=cn returned a record ("穿梭Transocks-海外回国追剧听歌") on 2026-11-29. The current status in the China storefront is therefore unclear.
- U: No regulatory actions found. Search returned nothing relevant.

---

## 2. Kuaifan 快帆 (App Store id1442745175)

**1. Websites and domains**
- V: https://www.kuaifan.co. Related domains are en.kuaifan.co, news.kuaifan.co and tc.kuaifan.co. The homepage also links kuaifan666.com and hifast.cn, but I did not check whether they are related.

**2. Apps and platforms**
- V: Android (APK; "Android 4.4 以上"), iOS, Windows, Mac and Android TV. Sources: https://www.kuaifan.co and https://www.kuaifan.co/software/android/
- U: HarmonyOS, router or browser extension. None are listed.
- V: The service uses a proprietary "Fanster™协议", with a Kill Switch. It also offers 定制VIP and "SD-WAN" for overseas office use.
- U: Manual, SOCKS5, Clash or WireGuard config. None documented.

**3. Company**
- V: The App Store seller is **Beijing next generation access Acceleration CO.LTD** and the developer is "Next Generation". The App Store lists no sellerUrl. https://apps.apple.com/us/app/id1442745175
- V: The website footer and company profile name **北京初联科技有限公司**, founded 2012-08. Address: 北京市海淀区长远天地大厦B2座3A10, tel. 010-62282362. The profile claims 11 million overseas users and a WiFi business. https://www.kuaifan.co/corp_info.html
- U: Whether the App Store seller is the English name of 北京初联科技 or a separate entity.
- U: Google Play developer.
- U: USCC. The footer links a 营业执照 image (https://www.kuaifan.co/corp_bl.html), which I did not OCR.

**4. Chinese authorisations** (from the footer of https://www.kuaifan.co)
- V: **京ICP备14014002号**
- V: **京公网安备11010802033248号**
- V: **增值电信经营许可证 京B2-20170814**. The licence is shown as an image at https://www.kuaifan.co/corp_icp.html.
- V: The site shows no B1 or IP-VPN licence.
- U: Licence holder. Assumed to be 北京初联科技 but not checked.
- V, compliance (terms): use is limited to "外贸海淘/学术研究/资料检索/开发测试" and similar lawful purposes. The VPN function "仅限在中国大陆以外的国家或地区合法使用…严禁在中国大陆境内开启或使用". Bypassing the geo-restriction leads to account termination and "配合有关部门追究法律责任". https://www.kuaifan.co/termsofservices.html

**5. Mainland exit**
- V: The site advertises "150+全球独享高速通道 遍布6大洲20个国家40个城市", "海外直连国内游戏节点" and "高速回国节点", plus third-party CDN nodes. https://www.kuaifan.co
- V: The App Store lists transit points in HK, TW, JP, SG, US, CA, AU and the Middle East. It names no mainland exit cities.
- U: Concrete evidence of a mainland exit.

**6. Prices and device limits**
- V (App Store US): continuous subscriptions at about $5.99 per month, $17.49 per quarter and $64.99 per year (intro prices $4.49, $12.99 and $55.99). Fixed-term passes: 30 days $6.99, 90 days $16.99–18.99, 360 days $69.99–74.99. The page lists two price sets that don't match.
- V (site VIP page): a promotion "买360送180天" and **3 devices online** ("3设备在线 多设备共享"). https://www.kuaifan.co/act/payment.html
- V: A free tier exists ("Android/iOS端免费线路随意用").

**7. Terms**
- V: Accounts are tied to the original registrant. Renting, sharing or reselling the service, paid or free, is forbidden.
- V: The terms forbid "注册机/发贴机/垃圾邮件/群发外链/网络攻击" uses, P2P/BT, and non-authorised clients.
- V: The terms are governed by PRC law, with jurisdiction at the court where Kuaifan is located.
- V: Users must also obey the laws where the line servers are located.
- V: The privacy policy says the service is no-log apart from bandwidth totals and temporary debugging data, and that data will be disclosed on court order or government request. https://www.kuaifan.co/privacypolicy.html
- U: An explicit "personal use only" clause. There is only a licence to "个人或单一实体".

**8. News, regulation and removals**
- V: The iTunes lookup API returns the app in the cn, us and hk storefronts (2026-11-29). Latest version is 5.0.0 (2026-11-19). The app was first released 2018-12-07.
- U: No regulatory actions found in search.

---

## 3. QuickFox (App Store id1514073011)

**1. Websites and domains**
- V: www.quickfox.com.cn (App Store sellerUrl) and www.quick-fox.com, which hosts the purchase, help and download pages. Also inside.quickfox.com.cn and inside.51quickfox.com (agreements) and news.quick-fox.com. https://www.quickfox.com.cn

**2. Apps and platforms**
- V: iOS, Android, HarmonyOS (鸿蒙版), Windows, Mac and TV (public beta). https://www.quick-fox.com/downloadAllPkgs
- V: 企业服务 (enterprise services) and a "智能网关" (smart gateway/router) product are listed in the site navigation. The agreement bundle includes separate "agreementRouter/clauseRouter" and "agreementFast/clauseFast" documents.
- U: Manual, SOCKS5, Clash or WireGuard config. None documented.

**3. Company** (three different entity names appear)
- V: The App Store seller and developer is **Fuzhou Zixun Network Technology Co., Ltd**. The App Store copyright line reads **厦门科臻赛科技有限公司**. https://apps.apple.com/us/app/id1514073011
- V: The website footer names **厦门科臻赛科技有限公司**. https://www.quickfox.com.cn
- V: The privacy policy names **福建紫訊信息科技有限公司** (traditional-character string in the agreement JS bundle), registered address 福建省福州市鼓楼区鼓西街道杨桥东路8号利嘉大广场2#楼16层01室A区, email info@quickfox.com.cn. Source: https://inside.quickfox.com.cn/js/index.472dcdd8f687c05d2838.min.js (loaded by https://inside.quickfox.com.cn/agreement)
- U: Relationship between the Fuzhou entity, the Fujian entity and the Xiamen entity.
- U: Google Play developer.
- U: USCC.

**4. Chinese authorisations** (from the footer of https://www.quickfox.com.cn)
- V: **闽ICP备2021018030号-2**
- V: **闽公网安备35021302000698号**
- V: **增值电信业务经营许可证 B1.B2-20213797**. This is a national B1 plus B2 licence. The footer links to the MIIT 电信业务市场综合管理信息系统 query page, which I did not fetch.
- U: Which B1 sub-category the licence covers, and its holder. Presumably 厦门科臻赛 (the footer entity) but not checked.
- V, compliance (App Store description): "仅提供海外用户使用", and mainland users cannot use it normally. It must not be used for "违规社交、政府及任何非法应用与站点". Users must follow the laws of mainland China and of the server's location. https://apps.apple.com/us/app/id1514073011

**5. Mainland exit**
- V (marketing): "6大洲 1000+ 边缘节点 60+ 分布机房 超百G 带宽", "基于金融级专线的全球布点", and "兼容国服全部游戏". https://www.quickfox.com.cn
- U: Mainland exit cities. None are named.

**6. Prices and device limits**
- V (App Store US): continuous monthly $4.99 or $5.99, monthly VIP $7.99, monthly SVIP $24.99, quarterly $11.99, $14.99 or $22.99, semi-annual $46.99, annual $39.99 or $84.99.
- V: The App Store description gives the continuous monthly price as 26 yuan for the first month, then 40 yuan.
- V: The site offers "官网充值更优惠 / 9.5折起", paid by WeChat, Alipay, card or PayPal. https://www.quick-fox.com/buyVip
- V: **3 devices online**, from the "3台设备同时在线" string in the VIP privileges and "三设备同时在线" for 定制会员 in the agreement JS bundle.

**7. Terms**
- V: Overseas users only (App Store).
- U: Full user-service-agreement text. The page is JS-rendered at https://inside.quickfox.com.cn/clause?code=user_service_agreement and I could not extract it.
- U: Clauses on personal use or automated use.

**8. News, regulation and removals**
- V: The iTunes lookup API returns the app in the cn, us and hk storefronts. Latest version is 3.67.1 (2026-10-15). The app was first released 2020-07-30.
- V: The site also offers student-verification perks ("认证留学生").
- U: No regulatory actions found in search.

---

## 4. Fly2CN (App Store id1396389943), **discontinued**

**1. Websites and domains**
- V (archived): www.fly2cn.net. Archived homepage: http://web.archive.org/web/20240613131902/https://www.fly2cn.net/. On 2026-11-29 the domain resolves to 160.124.208.45, but HTTP returns an empty reply and HTTPS fails from both a datacenter IP and the residential tunnel.
- V: fly2cn.com, archived 2025-07-11, only redirects to a default cPanel page. http://web.archive.org/web/20250711231045/http://fly2cn.com/

**2. Apps and platforms**
- V (archived site): Windows, Android, iPhone, Mac and Android TV downloads.
- U: Manual or SOCKS config. None found.

**3. Company**
- V: The iTunes lookup API and the App Store give the seller as **Guangzhou small shell network technology co. LTD** and the developer as **广州市小弹壳网络科技有限公司**, for the Mac app id1543374875. https://apps.apple.com/us/app/fly2cn-%E5%9C%A8%E6%B5%B7%E5%A4%96%E5%8D%8E%E4%BA%BA%E5%9B%9E%E5%9B%BD%E5%8A%A0%E9%80%9F%E5%99%A8/id1543374875?mt=12
- V: The archived site footer reads "Copyright © 2020 - 2023 广州市小弹壳网络科技有限公司".
- V: The same developer currently publishes mainland-IP proxy apps: IP切换助手 (socks5 代理国内ip, id6747790083), 跳转代理-IP修改 (id6450376740), 疾行代理-静态IP加速器 (id6504603027), 花生代理-ip加速器 (id1367038214) and 疾势代理-海外手机ip (id6754274145). https://apps.apple.com/us/developer/id1367038213
- R: Search snippets say IP切换助手 offers "仅提供中国境内网络节点" (snippet of the App Store page via search; I did not open it).
- U: USCC.

**4. Chinese authorisations** (archived footer: http://web.archive.org/web/20240613131902/https://www.fly2cn.net/)
- V: **粤ICP备17160883号**
- V: **粤公网安备44010602007910号**
- V: **互联网虚拟专用网业务许可证 B1-20182888**
- U: Licence holder. Not checked.
- V, compliance claim (archived site): "本产品仅对中国区游戏、影音、网站、APP、软件进行加速！"

**5. Mainland exit**
- V (archived site): "连接中国 高速访问国内网络… 高速专线".
- U: Exit cities.

**6. Prices and device limits**
- V (Mac App Store US, in-app purchases): weekly $2.99, first-month $2.99, monthly $5.99, quarterly $15.99, six months $30.99, annual $59.99.
- V: "支持多设备同时加速" and "支持多系统同时在线". The number of devices is not given (U).

**7. Terms**
- V (App Store description): "Fly2CN为海外专用加速器，无法为中国大陆地区用户提供服务".
- U: Full terms. The archived user agreement returned a 404.

**8. News, regulation and removals**
- V (archived site, 2024 capture): "停止注册、付费通知：即日起，Fly2CN加速器停止新用户注册、付费…加速器将于**2023年9月25日停止服务**". The reason is not stated.
- V: The iOS app id1396389943 returns 404 on apps.apple.com, and the iTunes lookup API returns 0 results in the us, cn, gb, au, ca, py, cz, qa, jp, sg, hk and tw storefronts (2026-11-29). It has been removed.
- V: The Mac app id1543374875 is still listed; its last version is 1.2.8, dated 2022-06-27.
- U: Whether the shutdown was regulatory or commercial. No news was found.

---

### Cross-cutting observations
- All four operators are mainland PRC companies (Chengdu, Beijing, Fuzhou/Xiamen, Guangzhou), and all display an ICP 备案 and a 公安备案.
- Transocks (B1-20251279) and Fly2CN (B1-20182888) display an explicit 互联网虚拟专用网业务 (IP-VPN) licence. QuickFox displays B1.B2-20213797, sub-category unverified. Kuaifan displays only a B2 licence (京B2-20170814).
- All four restrict use to users outside the mainland. Kuaifan's terms explicitly threaten to report users who bypass the geo-block.
- QuickFox and Kuaifan show App Store seller names that differ from the entity on the website. Kuaifan's terms also restrict use to listed purposes ("外贸海淘/学术研究/资料检索/开发测试").
- None of the four documents a SOCKS5, Shadowsocks, Clash or WireGuard config. The only manual config found is Transocks' PC client local proxy at 127.0.0.1:1080.
