# Article brief (ticket #4)

Author line: **Fabio Pietrosanti, Associazione Hermes**. Licence CC BY 4.0. Languages: EN or IT only. Today is 15 Dec 2026.

## What every article is
One argument, one concrete case, one figure. It joins the manifesto (docs/MANIFESTO.md: compete above, cooperate below; sovereignty = understand, maintain, adapt, fork; pay once, reuse everywhere) to the real opening for Europe and China: independent technology and the digital commons as shared infrastructure. Tone: positive and constructive, never naive. It names the obstacles in a short paragraph of its own. No attack on any government, no flattery of any.

## Facts
- Use ONLY facts found in the repository files named in your assignment (docs/*.md, data/catalogue-verified.json, data/external/...). Open the cited source URL yourself when a claim carries a number; if you cannot, say "reported by" or drop it.
- Keep the evidence level in the fact sheet. Level C/D claims are written as "X reports". Targets and budgets are "targets". Our own arithmetic is "our calculation". Policy ideas are "our proposal".
- Never invent a quote, a person, an interview, a figure or a date. Do not claim that any institution endorses us.
- Nothing on Russia, on Taiwan/Xinjiang/Tibet, or on any sanction topic.

## Style: it must not read as machine text
- Open on a specific fact, place or number, not on a sweeping statement about the world, technology or the future.
- Banned: "in today's rapidly evolving", "landscape", "tapestry", "delve", "realm", "game-changer", "it is worth noting", "not only X but also Y" as a habit, "unlock", "leverage", "navigate", "robust", "pivotal", "paradigm", "testament", "journey", rhetorical question openers, a closing paragraph that restates the article, three-item lists used by reflex, em-dash chains. Italian equivalents too ("nel panorama attuale", "sfida epocale", "è fondamentale sottolineare").
- Vary sentence length. Allow one short sentence. Use the first person plural for the Observatory and "I" sparingly. Prefer verbs and nouns over adjectives. Say what the numbers do NOT show.
- One counter-argument or limit, stated fairly, in the middle, not at the end.
- End on a concrete next step or a specific proposal, not on a slogan.
- Length: as the outlet's rule says; default 800-1,100 words (Italian 900-1,300). Headline plus standfirst (max 30 words) plus 3-5 subheads at most.

## Visual (required)
One figure per article, drawn from our data, as a clean standalone SVG (1200x675, DejaVu Sans, no CJK glyphs, colour-blind safe, source line printed on the figure, title that states the finding). Save as `NN-slug.svg` next to the article and render a PNG with `convert -density 144 file.svg file.png` (check the PNG with the Read tool; fix overlaps). Give alt text in the article file. Chart numbers must equal the fact sheet.

## Output: one markdown file per article `articles/NN-slug.md`
Front matter: id, outlet (name as in outlets.json), outlet_status, language, words, ai_rule_of_outlet (quote), ai_compliance (what Fabio must do: e.g. "rewrite every sentence by hand; do not declare AI use because outlet forbids AI text" or "declare AI-assisted drafting"), state: `draft-for-rewrite`, alternative_outlets.
Sections: `# Headline`, standfirst, body, `## Figure` (file + alt text + caption), `## Bio line` (one sentence, to be confirmed by Fabio), `## Fact sheet` (table: claim | value | source URL | level | file in repo), `## Pitch e-mail` (60-120 words, in the outlet's language, signed Fabio Pietrosanti, Associazione Hermes, saying why we are in tune with that outlet; only for outlets whose status is "ask" or which prefer a pitch first), `## Open points for Fabio` (what he must check or decide).
Do NOT send anything, do NOT contact any outlet, do NOT commit. Write files only under data/outreach/editorial-2026-12/articles/.
