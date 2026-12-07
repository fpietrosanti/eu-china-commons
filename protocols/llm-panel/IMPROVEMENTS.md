# Prompt and method improvements (panel)

The nightly synthesis appends proposals under "Proposed". A human reviewer (Claude in an interactive session, or Fabio) moves accepted ones to "Adopted". The prompt writer reads only "Adopted".

## Adopted
- (round 1, 7 Dec 2026) Check every Chinese string against an archived source before sending. We wrote two wrong party names from pinyin.
- (round 1) Ask for a table with the identifier, "I opened the page" and confidence, and ask first for wrong identifiers in our summary.
- (round 2) Do not rely on "I opened the page: yes": it did not predict correctness (65% correct when "yes", 63% when "no"). Judge by the identifier and the page we fetch.
- (round 2) The commonest error became a false "could not find it" (four models said DP-SBOM 1.0 could not be verified). A "not found" from a model never closes a question.
- (round 2) Gemini is useful as a pointer provider (honest about not opening pages, correct URLs). Grok added nothing another model had not. Keep both only as last, cheap checks.
- (round 2) The mission question was answered almost identically by all models: ask it only for policy or cooperation chapters, in one line.

## Proposed
