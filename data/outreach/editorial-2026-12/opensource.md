# Editorial outlets: open source, digital commons, sovereignty, software supply chain

Ticket #4. Retrieved 2026-12-15. Data: `opensource.jsonl` (36 outlets, same fields as the other editorial files). Politeness: 5 s per host, robots.txt honoured, no logins, no CAPTCHA solving. `unknown` means not found; nothing is invented.

**Evidence levels used.** A = submission rule read on the outlet's own page. B = outlet's own page read, but only a general statement (e.g. an editor guide that only requires an account). C = outlet's own contact/about page read, no rule found (accepts_unsolicited is `unclear`). D = nothing readable (blocked or not fetched). Country is marked with its source in the jsonl (`page` or `background-knowledge`).

## Findings that change the plan
- **Closed now:** The New Stack (guest program paused since 17 Jul 2026, sponsored only), First Monday ("not accepting submissions at this time"), Internet Policy Review op-eds (closed until end of 2026; research papers still open, desk screening delayed).
- **Open and paid:** LWN ($400 per article, exclusive for about two weeks, CC BY-SA afterwards). It does not publish text from large language models.
- **Open, unpaid:** Journal of Peer Production (unsolicited essays to the Varia editor), Tech Policy Press (complete draft, exclusive, no pitches).
- **Members only:** OpenSSF blog.
- **Mostly no public route:** FSFE, OSI, OFE, OpenUK, P2P Foundation, Open Future, DPGA, Creative Commons, CNCF, Apache, Mozilla, GitHub. Contact is by role address only and the answer is not predictable; treat them as partners to write to rather than as venues.
- Reach figures: only InfoQ gives one (its own claim, 1.5 million monthly readers). All other reach values are `unknown`.
- The wide majority of these outlets ban or discourage AI-written text; Fabio writes every piece.

## Ranked top 25 (fit, and whether a route is open today)

| # | Outlet | Fit | Accepts unsolicited | Paid | Address | Why / note | Evid. |
|---|---|---|---|---|---|---|---|
| 1 | LWN.net (Writing for LWN) | 4 | yes | yes: $400 for well-done articles from ne | authors@lwn.net | paid, open to pitches; needs a concrete news hook (CRA, China OSS foundations, GPL case); human-written only | A |
| 2 | Journal of Peer Production | 4 | yes | no payment mentioned; no APCs: "No artic | jopp-editorial at lists.ourproject.org (editorial team maili | open Varia route; 1000-3000 word essay on EU-China commons governance | A |
| 3 | Tech Policy Press | 4 | yes | no: "At this time, Tech Policy Press doe | contributions@techpolicy.press (decoded from the page's prot | complete draft only, unpaid, exclusive; geopolitics of technology angle | A |
| 4 | Internet Policy Review | 4 | yes | no fees: "charges authors neither submis | editor@policyreview.info (op-ed ideas); support contact edit | research paper now; op-eds closed until end 2026, ask again in January | A |
| 5 | P2P Foundation (blog and wiki) | 4 | unclear | unknown | contact@p2pfoundation.net | thematic; write to contact@ with a proposal; no rules read | C |
| 6 | Open Future Foundation | 4 | unclear | unknown | hello@openfuture.eu | thematic; generic address only | C |
| 7 | FSFE (Free Software Foundation Europe) | 4 | unclear | unknown | contact@fsfe.org (general); press@fsfe.org (media) | partner and Public Money Public Code; no guest route read | C |
| 8 | Open Source Initiative (blog) | 4 | unclear | unknown | unknown (contact-us page returned HTTP 403 to automated fetc | thematic; contact page blocked | C |
| 9 | Open Forum Europe (OFE) | 5 | unclear | unknown | unknown | highest EU policy fit; site unreadable to us, needs another tool | D |
| 10 | Interoperable Europe Portal / OSOR (European Commission) | 5 | unclear | unknown | portal contact form (https://interoperable-europe.ec.europa. | EU observatory; read Contribution rules, route needs an account | C |
| 11 | OSPO Alliance (and OSPO.Zone) | 3 | unclear | unknown | public mailing list ospo.zone (Eclipse); website contributio | community: case studies, mailing list, OnRamp talks | A |
| 12 | Opensource.com (Red Hat) | 3 | yes | unknown | open@opensource.com | accepts proposals on paper; probably dormant since 2023 | A |
| 13 | InfoQ | 2 | yes | authors: not stated; editors get a quart | editors@infoq.com (listed on the page); 'Propose an Article' | open author proposals; low topic fit; Chinese edition | A |
| 14 | OpenUK | 3 | unclear | unknown | admin@openuk.uk | UK policy voice; contact only | C |
| 15 | Linux Foundation Europe | 3 | unclear | unknown | unknown (no address read) | thematic; no route read | C |
| 16 | Digital Public Goods Alliance | 3 | unclear | unknown | hello@digitalpublicgoods.net | thematic partner; contact only | C |
| 17 | Creative Commons (blog) | 3 | unclear | unknown | info@creativecommons.org; communications@creativecommons.org | commons; contact only | C |
| 18 | The Conversation (Europe edition) | 3 | unclear | no (stated elsewhere, not read) | unknown | academic byline needed; pitch page blocked by robots.txt | C |
| 19 | TODO Group (OSPO community) | 3 | unclear | unknown | Slack and GitHub; no editorial address read | OSPO community; Slack | C |
| 20 | FOSDEM (talks; no blog) | 3 | unclear | unknown | info@fosdem.org; press only: mvandenborre@fosdem.org (named  | talk venue; CfP rules not read | C |
| 21 | Linux Foundation (blog) | 3 | unclear | unknown | see contact page (not extracted) | no route read | C |
| 22 | Open Source Summit Europe / LF events (CfP) | 3 | unclear | unknown | form (account needed; not opened, no logins) | talk venue; account needed | C |
| 23 | Hacker Noon | 2 | yes | unknown for ordinary stories; press rele | submission through an account at app.hackernoon.com/new (not | anyone may submit; low reach evidence; robots blocks writer guide | A |
| 24 | OpenSSF blog (Linux Foundation) | 2 | by-invitation-only | no | blog@openssf.org | members and working groups only | A |
| 25 | DEV Community (dev.to) | 2 | yes | no | account on the site (no login used) | self-publishing; low endorsement value | B |

Not in the top 25 (listed in the jsonl): The New Stack (paused), First Monday (closed), CNCF blog, Apache blog, Open Source Observer, Mozilla, GitHub Blog, FOSSASIA blog, Wikimedia Diff and Wikipedia Signpost (Wikimedia topics only), Medium and Substack (not readable). Re-check The New Stack, First Monday and the Internet Policy Review op-ed line in January 2027.

## Blocked or not read (also in captcha-queue.tsv, segment editorial-os)
- opensource.org/contact-us: HTTP 403 to automated fetch.
- openforumeurope.org: connection closed without response (two tries).
- help.medium.com and medium.com policy pages: HTTP 403.
- theconversation.com/become-an-author, hackernoon.com/p/write, hackernoon.com/contact: disallowed by robots.txt; not fetched.
- linuxfoundation.smapply.io: requires an account; not opened.

## Per outlet

### LWN.net (Writing for LWN)
- URL: https://lwn.net/  | submission page: https://lwn.net/op/AuthorGuide.lwn
- Type: news site / weekly, freelance articles; language: en; country: unknown (page)
- Address/form: authors@lwn.net
- Accepts unsolicited: **yes** - "the first order of business is to contact us (at authors@lwn.net) to discuss your interests. We ask that authors send a detailed pitch"; "Please do not just send articles without talking to us first."
- Paid: yes: $400 for well-done articles from new authors (more for established); licence/exclusivity: Author keeps copyright; LWN exclusive during subscription period (up to two weeks after publication), then LWN may publish under CC BY-SA 4.0; author may republish freely afterwards
- Length: about 1500 words suggested; longer features possible; lead time: pitch first; no lead time stated
- Reach: unknown (no readership figure on the page)
- Fit 4; evidence A; risks: Audience is strongly technical, wants a news hook on a free-software development; no how-tos; "We do not publish text from large language models" - pitches generated by machines are not considered (Fabio must write); a policy-report angle needs a concrete event (CRA, Chinese OSS foundation move, licence case).

### Journal of Peer Production
- URL: http://peerproduction.net/  | submission page: http://peerproduction.net/about/submissions/
- Type: open-access academic journal (peer production, commons); language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: jopp-editorial at lists.ourproject.org (editorial team mailing list, written obfuscated on the page; not publicly archived)
- Accepts unsolicited: **yes** - "For submissions which do not fit into a special issue theme, please submit to the Varia editor ... by posting to the (not publicly archived) editorial team mailing list"
- Paid: no payment mentioned; no APCs: "No article processing charges (APCs) or article submission charges"; licence/exclusivity: About page: authors license under CC BY-SA 4.0 and keep copyright; the submissions page footer says "All the contents of this journal are in the public domain" (inconsistent, ask)
- Length: research papers about 8000 words; debates/essays/interviews 1000-3000; conference reports 1000-3000; reviews 500-1000; lead time: peer review (open); published twice a year; no lead time stated
- Reach: unknown
- Fit 4; evidence A; risks: Academic audience, slow; check the CFP of special issues; style rules (Harvard, SVG figures); licence wording inconsistent; essay is a fit for the commons and Chinese OSS governance angle.

### Tech Policy Press
- URL: https://techpolicy.press/  | submission page: https://techpolicy.press/contributor-guidelines/
- Type: nonprofit tech-policy publication; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: contributions@techpolicy.press (decoded from the page's protected e-mail link)
- Accepts unsolicited: **yes** - "We only consider completed drafts for submission; we are generally unable to respond to pitches"; "Anyone" is not stated but diverse voices welcome; "Geopolitics of technology: how nation states approach technology in the pursuit of advantage" is a listed concern
- Paid: no: "At this time, Tech Policy Press does not pay contributors."; licence/exclusivity: Exclusive: "confirm in your cover email that this submission is exclusive to Tech Policy Press"; author may republish elsewhere with attribution and link; TPP may approve republication requests
- Length: 800-1500 words; Google Doc with edit access; hyperlinks not footnotes; lead time: "We aim to acknowledge submissions promptly"; no decision time given
- Reach: unknown (page says global audience of policymakers, journalists, lawyers, technologists, researchers; no figure)
- Fit 4; evidence A; risks: Complete draft needed, no pitch-first; no academic or report format; US-centric audience; "We do not accept contributions that are substantially or completely composed by generative AI" and require disclosure; many rejections without feedback.

### Internet Policy Review
- URL: https://policyreview.info/  | submission page: https://policyreview.info/authors
- Type: peer-reviewed open-access journal (Alexander von Humboldt Institute for Internet and Society); language: en; country: DE (page)
- Address/form: editor@policyreview.info (op-ed ideas); support contact editor@hiig.de
- Accepts unsolicited: **yes** - research papers: open submissions; "Due to an unusually high number of proposals for opinion editorials, we will not be accepting any further proposals for op-eds until the end of 2026."; desk screening delayed since Oct 2026
- Paid: no fees: "charges authors neither submission fees nor article processing charges" (authors unpaid); licence/exclusivity: Published CC BY 3.0 Germany with DOI; preprints accepted
- Length: research paper about 6000 words initially (max 8000); op-eds: title, one paragraph, three references; essays max 4000 (exceptional); lead time: peer review max about 6 months; op-ed processing 3-4 weeks (when open); backlog warning
- Reach: unknown on page; indexed in DOAJ and Web of Science ESCI (stated on page)
- Fit 4; evidence A; risks: Op-eds closed until the end of 2026 (reopening not promised); research track needs APA 7 referencing and explicit link to European policy; generative AI may not author articles; slow.

### P2P Foundation (blog and wiki)
- URL: https://blog.p2pfoundation.net/  | submission page: https://blog.p2pfoundation.net/contact/
- Type: commons / peer-to-peer research foundation and blog; language: en; country: NL (page)
- Address/form: contact@p2pfoundation.net
- Accepts unsolicited: **unclear** - "The P2P Foundation welcomes your questions, comments, and collaboration proposals." (no article-submission rules found; wiki contributions by creating an account)
- Paid: unknown; licence/exclusivity: Site content CC BY-SA 4.0 unless otherwise stated
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 4; evidence C; risks: No written guest-post policy found; a proposal e-mail may get no answer; thematic fit very high (commons, Europe).

### Open Future Foundation
- URL: https://openfuture.eu/  | submission page: https://openfuture.eu/about/
- Type: commons / open-policy think tank; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: hello@openfuture.eu
- Accepts unsolicited: **unclear** - No submission or guest-author page found; about page lists only a generic address
- Paid: unknown; licence/exclusivity: Site content CC BY unless indicated (read on about page)
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 4; evidence C; risks: Think tank publishes its own staff and partners; no open call found.

### FSFE (Free Software Foundation Europe)
- URL: https://fsfe.org/  | submission page: https://fsfe.org/about/contact.html
- Type: NGO; news, Public Money Public Code campaign; language: en (many language versions); country: unknown (background-knowledge-not-read-on-page)
- Address/form: contact@fsfe.org (general); press@fsfe.org (media)
- Accepts unsolicited: **unclear** - Contact page: "You can always get in touch by emailing contact@fsfe.org for any question"; contribute page lists volunteering and translations, no guest-article rule
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 4; evidence C; risks: No guest-article route found; better as a partner than as a venue (Public Money Public Code, EU policy).

### Open Source Initiative (blog)
- URL: https://opensource.org/blog  | submission page: https://opensource.org/about
- Type: non-profit; blog and newsletter; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: unknown (contact-us page returned HTTP 403 to automated fetch; no address read)
- Accepts unsolicited: **unclear** - Blog and about pages read; no guest-post or submission rule found
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 4; evidence C; risks: Contact page blocked to our fetch (logged); OSI blog posts by staff and invited authors, as far as visible.

### Open Forum Europe (OFE)
- URL: https://openforumeurope.org/  | submission page: unknown
- Type: Brussels policy think tank on open source and open standards; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: unknown
- Accepts unsolicited: **unclear** - Site closed the connection to automated fetch on both tries; nothing read
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 5; evidence D; risks: Thematic fit highest (EU open-source policy) but nothing could be read; logged for another tool.

### OSPO Alliance (and OSPO.Zone)
- URL: https://ospo-alliance.org/  | submission page: https://ospo-alliance.org/contribute/
- Type: European OSPO network (Eclipse/OW2 hosted); language: en, de; country: unknown (background-knowledge-not-read-on-page)
- Address/form: public mailing list ospo.zone (Eclipse); website contributions via gitlab.eclipse.org/eclipse/plato
- Accepts unsolicited: **unclear** - "We need case studies about best practices and, perhaps unexpectedly, not-so-good practices"; participation starts by joining the public mailing list; no news-article route stated
- Paid: unknown; licence/exclusivity: Website is an open-source Eclipse project (licence not read)
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence A; risks: Not a publication; it is a community: contribute case studies and talks (OnRamp sessions), not an article.

### InfoQ
- URL: https://www.infoq.com/  | submission page: https://www.infoq.com/write-for-infoq/
- Type: professional software-engineering news site; language: en; also zh, ja, fr editions; country: unknown (page)
- Address/form: editors@infoq.com (listed on the page); 'Propose an Article' form not read
- Accepts unsolicited: **yes** - "InfoQ Authors write deep-dive articles about real-world production challenges they've solved. Propose an Article"
- Paid: authors: not stated; editors get a quarterly revenue share; licence/exclusivity: "Full copyright ownership: your article, your portfolio" (exclusivity not stated); the page links separate "Contribution rules"
- Length: unknown (not read); lead time: peer review by an engineer-editor; no lead time stated
- Reach: "published to 1.5 million senior developers" and "1.5M monthly readers across 5 languages" (InfoQ's own claim)
- Fit 2; evidence A; risks: Wants production engineering lessons, not policy or research; the Chinese edition is a possible reach route.

### Opensource.com (Red Hat)
- URL: https://opensource.com/  | submission page: https://opensource.com/participate
- Type: community publication on open source; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: open@opensource.com
- Accepts unsolicited: **yes** - "Opensource.com welcomes article proposals and submissions from users of technology and subject matter experts, on open source software, hardware, and other open source-related topics."; an account is needed to become an author
- Paid: unknown; licence/exclusivity: "aspires to publish all content under a Creative Commons license but may not be able to do so in all cases"
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence A; risks: Possibly dormant: the newest articles on the home page are dated May 2023 and a notice says the community is working on "something new"; the writer-process pages (/how-submit-article) return 404; page footer copyright 2021.

### OpenUK
- URL: https://openuk.uk/  | submission page: https://openuk.uk/contact-us/
- Type: UK open technology organisation; blog, reports, policy; language: en; country: UK (page)
- Address/form: admin@openuk.uk
- Accepts unsolicited: **unclear** - Contact form and "admin@openuk.uk"; no guest-blog rule found; site lists "Thought Leadership" and "Reports Contributed To"
- Paid: unknown; licence/exclusivity: Site "Free to share and remix: Creative Commons" (variant not read)
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Press/briefing offer only; no article route read.

### Linux Foundation Europe
- URL: https://linuxfoundation.eu/  | submission page: https://linuxfoundation.eu/
- Type: regional LF body; newsroom; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: unknown (no address read)
- Accepts unsolicited: **unclear** - Home page read: sections About, Projects, Working Groups, Newsroom; no submission page found
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Newsroom is organisational; no open call found.

### Linux Foundation (blog)
- URL: https://www.linuxfoundation.org/blog  | submission page: https://www.linuxfoundation.org/about/contact
- Type: foundation blog; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: see contact page (not extracted)
- Accepts unsolicited: **unclear** - Blog page lists only a talk-submission link ("Submit a Talk"); no guest-post rule found
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Posts are by staff, members and project leads; vendor-neutral policy tone.

### Open Source Summit Europe / LF events (CfP)
- URL: https://www.linuxfoundation.org/blog  | submission page: https://linuxfoundation.smapply.io/
- Type: conference; CfP through linuxfoundation.smapply.io; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: form (account needed; not opened, no logins)
- Accepts unsolicited: **unclear** - "Submit a Talk" link seen on linuxfoundation.org; CfP page not opened (login)
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Talk, not article; account required.

### Digital Public Goods Alliance
- URL: https://digitalpublicgoods.net/blog  | submission page: https://digitalpublicgoods.net/about
- Type: multi-stakeholder alliance (UN-backed); blog; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: hello@digitalpublicgoods.net
- Accepts unsolicited: **unclear** - "If you have questions, please contact us at: hello@digitalpublicgoods.net"; no guest-blog rule found
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Blog is by staff; DPG standard relevant to the Observatory, so partnership rather than guest post.

### Creative Commons (blog)
- URL: https://creativecommons.org/blog/  | submission page: https://creativecommons.org/contact
- Type: non-profit; blog; language: en; country: US (page)
- Address/form: info@creativecommons.org; communications@creativecommons.org (press)
- Accepts unsolicited: **unclear** - Contact page read; no guest-post rule found
- Paid: unknown; licence/exclusivity: Site content CC BY 4.0
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: No written guest route.

### Hacker Noon
- URL: https://hackernoon.com/  | submission page: https://help.hackernoon.com/more-faqs/is-it-true-that-anyone-can-submit-a-story
- Type: open writing platform with human editors; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: submission through an account at app.hackernoon.com/new (not opened); contact form disallowed by robots.txt
- Accepts unsolicited: **yes** - "Absolutely! Publishing on HackerNoon is free and will always be for writers." and "not all submitted stories are published - an editor will look"
- Paid: unknown for ordinary stories; press releases cost from $750 (separate paid product); licence/exclusivity: unknown
- Length: unknown; lead time: median review 3-5 business days (help page)
- Reach: unknown (testimonials only)
- Fit 2; evidence A; risks: Reach is not evidenced; vendor-heavy audience; /p/write and /contact are disallowed by robots.txt so we did not read the writer guide.

### DEV Community (dev.to)
- URL: https://dev.to/  | submission page: https://dev.to/p/editor_guide
- Type: open developer blogging platform; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: account on the site (no login used)
- Accepts unsolicited: **yes** - Editor guide read: any logged-in user can publish a post ("set published to true or click Publish"); no editorial gate stated
- Paid: no; licence/exclusivity: not read (terms page read; authors' licence clause not found)
- Length: none stated; lead time: immediate
- Reach: unknown
- Fit 2; evidence B; risks: Self-publishing, no editorial endorsement; no reach figure read; needs an account.

### The Conversation (Europe edition)
- URL: https://theconversation.com/europe  | submission page: https://theconversation.com/become-an-author
- Type: academic-written news analysis; language: en, fr, es, ca etc.; country: unknown (background-knowledge-not-read-on-page)
- Address/form: unknown
- Accepts unsolicited: **unclear** - "Authors are only commissioned to write on subjects within their fields of expertise" (who-we-are page); the become-an-author page is disallowed by robots.txt, so pitch rules were not read
- Paid: no (stated elsewhere, not read); licence/exclusivity: unknown (not read)
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Academic affiliation normally required; pitch page blocked to robots; logged.

### OpenSSF blog (Linux Foundation)
- URL: https://openssf.org/blog/  | submission page: https://openssf.org/community/blog-guidelines/
- Type: foundation blog on open-source security / supply chain; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: blog@openssf.org
- Accepts unsolicited: **by-invitation-only** - "Guest blogging is available to all Member organizations and Working Groups ... Inquire about membership to start contributing"
- Paid: no; licence/exclusivity: not read
- Length: 500+ words for updates, 1500+ for deep dives; lead time: topic approval then review about 2-3 weeks
- Reach: unknown
- Fit 2; evidence A; risks: Members and working groups only; our themes (CRA x SBOM, China) are on topic for supply chain but we are not members.

### TODO Group (OSPO community)
- URL: https://todogroup.org/  | submission page: https://todogroup.org/community/
- Type: OSPO practitioner community under Linux Foundation; language: en, ja, zh; country: unknown (background-knowledge-not-read-on-page)
- Address/form: Slack and GitHub; no editorial address read
- Accepts unsolicited: **unclear** - Community page: "Join as yourself or as a representative of your organization"; blog exists, no guest rule found
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Community venue (Slack, calls); the site has a ZH version.

### CNCF blog
- URL: https://www.cncf.io/blog/  | submission page: https://www.cncf.io/about/contact/
- Type: cloud-native foundation blog; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: contact page (not extracted); issues at github.com/cncf/cncf.io
- Accepts unsolicited: **unclear** - Blog tags posts as "Member Post"; no guest rule read
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence C; risks: Posts by members and projects; topic is cloud-native, little room for policy.

### Apache Software Foundation blog
- URL: https://news.apache.org/  | submission page: https://apache.org/foundation/contact
- Type: foundation blog; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: press@apache.org (press); no blog-submission address read
- Accepts unsolicited: **unclear** - Contact page read: press and analyst enquiries go to press@apache.org; no guest-post route
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence C; risks: Foundation news, not open to outside articles as far as read.

### Open Source Observer
- URL: https://www.opensource.observer/  | submission page: https://www.opensource.observer/
- Type: data-driven OSS impact tooling; language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: unknown
- Accepts unsolicited: **unclear** - Home page read; no blog or submission page (blog URL returns 404)
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence C; risks: Partner for metrics, not a venue.

### Mozilla Foundation / Mozilla blog
- URL: https://www.mozillafoundation.org/en/blog/  | submission page: https://www.mozilla.org/contact/
- Type: non-profit and company blogs; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: contact page (no editorial address)
- Accepts unsolicited: **unclear** - No contribution rule found on either blog; press contact only
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence C; risks: Internal and fellow authors.

### GitHub Blog
- URL: https://github.blog/  | submission page: https://github.blog/
- Type: company blog; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: unknown
- Accepts unsolicited: **unclear** - No author or pitch page found (author-guidelines URL 404)
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 1; evidence C; risks: Company marketing blog; policy content comes from GitHub staff.

### FOSDEM (talks; no blog)
- URL: https://fosdem.org/2027/  | submission page: https://fosdem.org/2027/contact/
- Type: conference (Brussels), devrooms CfP; language: en; country: BE (page)
- Address/form: info@fosdem.org; press only: mvandenborre@fosdem.org (named person, not used)
- Accepts unsolicited: **unclear** - Contact page read; no article route; talk proposals go through devrooms
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence C; risks: Event, not an outlet; the CfP rules not read.

### FOSSASIA blog
- URL: https://blog.fossasia.org/  | submission page: https://blog.fossasia.org/
- Type: community blog (Asia, events including OpenTechSummit China); language: en; country: unknown (background-knowledge-not-read-on-page)
- Address/form: unknown (contact page returned an empty text)
- Accepts unsolicited: **unclear** - Blog read; contributors are project teams and GSoC students; no guest rule
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence C; risks: Student/dev posts; China link via OpenTechSummit.

### Wikimedia Diff
- URL: https://diff.wikimedia.org/  | submission page: https://diff.wikimedia.org/editorial-guidelines/
- Type: Wikimedia movement blog; language: en, de, es, fr, hi, pt; country: US (background-knowledge-not-read-on-page)
- Address/form: diff@wikimedia.org (editorial contact); posts via a Wikimedia login (not used)
- Accepts unsolicited: **yes** - "Anyone can submit a Diff post, provided it is in line with Diff's scope." Scope: "news about the Wikimedia movement, for the Wikimedia movement"; unclear-impact posts are out of scope
- Paid: no; licence/exclusivity: Diff text licensed CC BY-SA 4.0
- Length: about 500-700 words (guide says about 600); lead time: daily check; time depends on backlog
- Reach: unknown
- Fit 1; evidence A; risks: Out of scope unless the topic is Wikimedia projects.

### Wikipedia Signpost
- URL: https://en.wikipedia.org/wiki/Wikipedia:Signpost  | submission page: https://en.wikipedia.org/wiki/Wikipedia:Signpost/Newsroom
- Type: Wikipedia community newspaper; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: on-wiki newsroom proposal box (account)
- Accepts unsolicited: **yes** - Newsroom page invites "proposal/submissions (for articles you want to write/have written yourself)" and suggestions
- Paid: no; licence/exclusivity: on-wiki (CC BY-SA, not read on page)
- Length: unknown; lead time: per issue
- Reach: Newsroom page states 5946 articles, 737 issues (self-description)
- Fit 1; evidence B; risks: Wikipedia-community topics only.

### Interoperable Europe Portal / OSOR (European Commission)
- URL: https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor  | submission page: https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/about-osor
- Type: EU open-source observatory and community news; language: en (24 EU languages); country: BE (background-knowledge-not-read-on-page)
- Address/form: portal contact form (https://interoperable-europe.ec.europa.eu/contact); a link "Contribution rules" exists, not read
- Accepts unsolicited: **unclear** - About page read; portal has community news, but posting needs an account (no logins); contribution rules page not read
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 5; evidence C; risks: Highest thematic fit; route needs account; read the Contribution rules page next.

### The New Stack
- URL: https://thenewstack.io/  | submission page: https://thenewstack.io/contributions/
- Type: developer news site; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: sales@thenewstack.io (sponsored content only)
- Accepts unsolicited: **no** - "Update: July 17, 2026: The New Stack's contributed article program for guest bylines is currently on pause ... The contributor program may return down the road."
- Paid: no; licence/exclusivity: unknown
- Length: unknown; lead time: pitches read within about a week (when open)
- Reach: unknown
- Fit 3; evidence A; risks: Paused; sponsored route only; no wholly AI-generated work.

### First Monday
- URL: https://firstmonday.org/  | submission page: https://firstmonday.org/ojs/index.php/fm/about/submissions
- Type: peer-reviewed open-access internet journal; language: en; country: US (background-knowledge-not-read-on-page)
- Address/form: unknown
- Accepts unsolicited: **no** - "This journal is not accepting submissions at this time."
- Paid: no fees ("has never charged a fee to authors"); licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 3; evidence A; risks: Closed to submissions on retrieval date; recheck.

### Medium and Substack publications
- URL: https://medium.com/  | submission page: https://help.medium.com/
- Type: platforms hosting open-source publications; language: en; country: unknown (none)
- Address/form: unknown
- Accepts unsolicited: **unclear** - Medium help and policy pages returned HTTP 403 to automated fetch; Substack not evaluated (no single publication named)
- Paid: unknown; licence/exclusivity: unknown
- Length: unknown; lead time: unknown
- Reach: unknown
- Fit 2; evidence D; risks: Per-publication rules; logged.
