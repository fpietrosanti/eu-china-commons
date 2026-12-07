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
- (round 3, contribution-flows) Every "correction" must quote the source line or table cell that contradicts the summary, plus the denominator for any recomputed share. Corrections without a quote go to a separate "suspected" list. Evidence: all 8 wrong rows were confident "yes/high" corrections of correct figures (3.69% with the EU counted twice, 6.19 EU 5.5% missing Bootlin, "GII covers China", 7.2 sum without NXP, an invented Kylin/Kylinsoft conflation); a quote or denominator would have exposed each one.
- (round 3) For data chapters, add a required second table: "at least 2 data sources or datasets we do not cite (URL), relevant to the indicators". Evidence: the "wrong/disputed" task took all 55 rows; no model proposed a single new source (no DevStats, Gitee/AtomGit, OpenHarmony, NSB country-pair table), so the discovery half of the panel produced nothing.
- (round 3) Send the chapter's own sentences (with level labels and the recomputation rule, e.g. "EU aggregate row used, member-state rows excluded") instead of a compressed summary. Evidence: the compressed summary caused one misreading (ChatGPT-ZH's "Kylin/Kylinsoft" conflation), and the missing rule let Z.ai-ZH double-count the EU.
- (round 3) Runner: confirm that the prompt appears in the page before waiting (Qwen-EN not submitted). Capture only after the model has finished, i.e. no "Reading sources…" text and no growing text for N seconds (Qwen-ZH empty, Z.ai-ZH cut at row 2). Add DeepSeek to the runner list. Without these, the round had one Chinese-vendor answer.
- (round 3) Reduce the panel for data-checking chapters: drop Grok (no unique lead in three rounds; two false confirmations this round) and Gemini-EN (all rows "not opened"); keep Gemini-ZH, which opened LWN and gave the best kernel counts. Put the saved time into the checks.
