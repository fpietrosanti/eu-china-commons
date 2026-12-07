# LLM panel tooling

Drives the chat web interfaces that Fabio has logged in to in the shared Chrome (user `browser`, CDP 127.0.0.1:9223). See [LLM-PANEL-REVIEW](../../docs/LLM-PANEL-REVIEW.md) for the rules.

- `panel_run.py <task> <services> <langs>`: e.g. `panel_run.py pilot-gpl-case-law chatgpt,qwen,zai,mistral,gemini,grok en,zh`. Services: chatgpt (temporary chat), gemini, qwen, kimi, zai, grok, mistral, deepseek.
- `cdp_chat.js <url> <promptfile> <outfile> [maxSec]`: opens a new tab, types the prompt, clicks send (or Enter), waits until the text is stable and no search or thinking indicator is showing, saves the page text, closes the tab.
- Setup: `cd tools/llm_panel && npm install ws@8.18.0` (node 18+).

Notes:
- Raw page text includes the user's chat history and account name, so it is written to `~/llm-panel-raw/`, outside the repo. Only the conversation part goes to `reviews/llm-panel/`, with account names and emails removed.
- Free quotas run out: Kimi answered "Credits used up" on 7 Dec 2026.
- The completion check knows English and Italian search labels; a new interface language needs a new pattern in `cdp_chat.js`.
- Do not run in parallel and do not exceed about 14 exchanges per service per day.
