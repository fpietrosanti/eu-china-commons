# Mailing rules (ticket #7)

## Who gets a letter
1. **Never the central or generic mailbox of a large organisation** (university, research organisation, public agency, ministry, big company, EU body). `info@`, `mail@`, `contact@`, `office@`, `segreteria@`, `international@`... at such an organisation is read by someone who cannot judge the subject and will not forward it. Rule added 31 Dec 2026 after `mail@uniroma1.it` (Fabio's correction).
2. **What we need instead**: a unit that does the work: China/Asia centre, Confucius Institute, department or research group on the topic, EU-projects/international office that names the topic, or a named contact the organisation itself publishes for it.
3. **Small organisations** (associations, small foundations, chambers, centres) are different: their `info@` is read by the people who run them. These stay.
4. Enforced in code: `tools/mail/guard.py` (`is_central`), applied by `build_queue.py` (rows go to `data/outreach/mailing/hold.tsv`) and again by `daemon.py` at send time. Exceptions are listed by hand in `mailing/allow.txt` (e.g. Uni-Italia: it runs the China programmes).

## Update 31 Dec 2026 (Fabio): do not just block, resolve
A generic address at a big organisation is not a dead end: we dig to find who should get it (the China/Asia centre, the relevant department, the international or EU-projects office, a named person the organisation publishes for the topic), then write to that person or unit with a letter that cites their work.
- **Naming convention**: when a named contact is found, infer the domain's convention from a published colleague address (`tools/mail/naming.py`) and send to the single most plausible address. If it bounces (hourly check), queue the next variant, at most 3 tries per person. We do not send several guesses at once: it multiplies bounces, looks like address harvesting and can reach the wrong person.
- Until the specific contact is found, the generic address stays in `hold.tsv`.
- Bounce rate is computed on the cohort sent after the guard (31 Dec 2026 08:30), the all-time rate is logged too.

## Held rows
`hold.tsv` lists what was kept back and why. To release one: find the specific unit (see method in `bilateral-IT-method.md`), add that address as its own row, never the central one.

## Other
Italian public bodies only with a China function; media only at the country–China intersection; Confucius Institutes in; no article pitches before Fabio approves each text; daily cap 30; stop above 3% bounces.

## Referents (Fabio, 31 Dec 2026)
- For every organisation we look for its reference person(s): up to **5 per organisation**, each with a **separate, personal e-mail** (letters `letter-eu-p`, `letter-it-p`, `letter-itzh-p`: "Dear {name}", hook names the role and the organisation). Names and roles only from the organisation's own pages; address published, or the single most plausible variant per `naming.py` (next variant only after a bounce).
- Person first; the generic address is the fallback only for small organisations. If the organisation already got the generic letter, the personal one goes at least a week later and says so.
- Daily cap raised to **60** (Fabio, 31 Dec 2026).
