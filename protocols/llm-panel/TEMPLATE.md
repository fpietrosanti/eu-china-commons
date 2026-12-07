# LLM panel prompt template (v3, 7 Dec 2026)

Used by `tools/llm_panel/nightly.sh` to turn a chapter into one EN and one ZH prompt. Lessons from rounds 1–2 are in `IMPROVEMENTS.md` (section "Adopted"); read them before writing a prompt.

## Structure of each prompt (EN and ZH, same content)
1. **Context, two sentences.** A non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Ask the model to use web search if it can and to open the pages it cites.
2. **SUMMARY.** 5–8 bullets taken from the chapter's Summary or Key findings, as short as possible, keeping every case number, standard number, date, amount and URL exactly as the chapter writes them. Public content only: no private data, nothing from outside the repository's published chapters.
3. **TASK.** A ranked table, at most 6 rows, with columns: (1) what is wrong, missing or disputed; (2) the exact identifier (case number, standard number, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) confidence high / medium / low. First list identifiers in the summary that the model believes are wrong, with the correct ones. "Do not invent identifiers or URLs: write 'not sure'." Outside the table at most 150 words.
4. A second, short **mission question** is not part of the table prompt: ask it only when the chapter is about cooperation or policy, as one extra line: "In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?"

## Rules
- Chinese strings (names, case numbers, titles) are copied from the chapter or from archived sources, never written from pinyin or memory. If the chapter has only a pinyin name, use the pinyin.
- The ZH prompt is a faithful translation of the EN prompt, with the Chinese originals restored where the chapter has them.
- Do not ask for a word limit on the table. Do not paste text that is not published on the site.
- The prompt must not suggest the answer ("is X right?" is allowed, "X is true, please confirm" is not): models tend to echo.
