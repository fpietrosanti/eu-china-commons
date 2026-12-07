# Expansion of the collaboration map: research brief (7 Dec 2026)

Goal: find every organisation that, at any level, takes part in EU–China cooperation, or works on digital sovereignty, open source, sovereignty policy or industrial technology stacks, on either side. The map of 19 Nov 2026 (`data/stakeholders/collab-map.json`, 969 organisations) is the base; this round widens it. The result feeds the report and the invitation programme ([OUTREACH-PLAN](../OUTREACH-PLAN.md)); nothing is sent by this research.

## What exists (do not repeat it)
- `data/stakeholders/collab-map.json` (969), `data/directory/eu-orgs.json` (442), `data/directory/cn-orgs.json` (259), `data/cooperation/eu-cn.json` (226 bridge bodies), `data/stakeholders.json` (133). Method: `docs/COLLAB-MAP.md`. Dedupe your results against the websites' registrable domains in these files; mark an organisation already present as `known`, but still add new facts (contact, tie) for it.

## Output (per segment)
- `data/outreach/expansion-2026-12/<segment>.jsonl`: one JSON object per line:
  `{"id","name_en","name_original","country" (ISO-2 or "INTL"),"side" ("EU","CN","INTL"),"type" (university|research-centre|public-agency|city|region|chamber|industry-assoc|company|think-tank|foundation|standards|community|cooperation-body|other),"website","contact":{"url":contact page,"email":role or generic address only if published on the organisation's own site or an official page,"kind":"generic|role|contact-form|none"},"eu_cn_tie":"what the cooperation is, one sentence","tie_source":URL,"evidence":"A|A-v|B|C|D","tracks":[...],"segment":"<segment>","known":bool,"note"}`
- `data/outreach/expansion-2026-12/<segment>.md`: method, sources with URL and licence or terms of each list, counts (found / new / with a contact), what could not be done, and legal remarks (data-reuse terms, personal data met).

## Rules
- **No personal data.** Only organisations. A contact is a contact page or a generic or role address (info@, international@, press@, ospo@) published by the organisation itself. Never a named person's address, never an address from a commit log, profile, social network or leaked or bought list.
- **Evidence:** A = official page of the organisation read; B = official list or reliable press; C = single secondary source; D = lead. Do not state ties you did not read in a source.
- **Courtesy:** one request at a time, at least 5 s between requests to one host, honour robots.txt and terms, never solve CAPTCHAs, no bulk crawling of sites that forbid it. Chinese sites that block the data centre: use `via-casa` (see /opt/residenziale/LEGGIMI.md) only for those, stop if the tunnel is down.
- Prefer official open data and bulk files over scraping pages. Record the licence of any list.
- Do not run git or the site build. Write only in `data/outreach/expansion-2026-12/`. Save fetched source files you rely on in `data/outreach/expansion-2026-12/raw/<segment>/` (keep them small; skip files over 20 MB, record their URL and hash instead).
- Final message: counts (found, new, with contact), the 5 best sources, and what a second pass should do.
