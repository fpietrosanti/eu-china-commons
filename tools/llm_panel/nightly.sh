#!/usr/bin/env bash
# Nightly LLM panel: one chapter per run (the one panelled least recently), all enabled services, EN and ZH,
# then synthesis and verification by a Claude agent, proposals to the review queue. Chapters are never edited here.
# Runs as ubuntu (Claude login, access to the shared Chrome via CDP 127.0.0.1:9223); git as euchina.
# Started by eu-china-llm-panel.timer. Manual: tools/llm_panel/nightly.sh [topic]. Pause: touch /home/euchina/llm-panel-loop/PAUSE
set -uo pipefail
REPO=/home/euchina/eu-china-commons; BASE=/home/euchina/llm-panel-loop; T=$REPO/tools/llm_panel
TOPICS=$REPO/tools/research_loop/topics.tsv; STATE=$BASE/state.tsv; LOG=$BASE/runs.log
mkdir -p "$BASE/runs"; touch "$STATE" "$LOG"
exec 8>"$BASE/lock"; flock -n 8 || { echo "$(date -u +%FT%TZ) busy, skipped" >> "$LOG"; exit 0; }
[ -f "$BASE/PAUSE" ] && { echo "$(date -u +%FT%TZ) paused" >> "$LOG"; exit 0; }
curl -sf -m 5 http://127.0.0.1:9223/json/version >/dev/null || { echo "$(date -u +%FT%TZ) shared Chrome (CDP 9223) not reachable, skipped" >> "$LOG"; exit 1; }
if [ $# -ge 1 ]; then TOPIC=$1; else
  TOPIC=$(tail -n +2 "$TOPICS" | cut -f1 | while read -r t; do l=$(awk -F'\t' -v t="$t" '$1==t{d=$2} END{print d}' "$STATE"); echo -e "${l:-0000}\t$t"; done | sort -s -k1,1 | head -1 | cut -f2)
fi
ROW=$(awk -F'\t' -v t="$TOPIC" '$1==t' "$TOPICS"); [ -z "$ROW" ] && { echo "$(date -u +%FT%TZ) unknown topic $TOPIC" >> "$LOG"; exit 1; }
DOC=$(cut -f2 <<<"$ROW"); TASK=$TOPIC; DATE=$(date +%F); RUN=$BASE/runs/$(date -u +%Y%m%dT%H%M)-$TOPIC; mkdir -p "$RUN"
SERVICES=$(grep -v '^#' "$T/services.txt" | tr '\n' ',' | sed 's/,$//')
fill() { python3 - "$1" <<PY
import sys
t=open(sys.argv[1],encoding='utf8').read()
for k,v in {'REPO':"""$REPO""",'DOC':"""$DOC""",'TOPIC':"""$TOPIC""",'TASK':"""$TASK""",'DATE':"""$DATE""",'RUN':"""$RUN"""}.items(): t=t.replace('{'+k+'}',v)
print(t)
PY
}
echo "$(date -u +%FT%TZ) start $TOPIC ($SERVICES)" >> "$LOG"
TOOLS_W=(--allowedTools "Read" "Glob" "Grep" "Write(//home/euchina/eu-china-commons/protocols/llm-panel/**)" "Edit(//home/euchina/eu-china-commons/protocols/llm-panel/**)")
cd "$RUN" && timeout 30m claude -p "$(fill "$T/writer-prompt.md")" --add-dir "$REPO" "${TOOLS_W[@]}" > writer.out 2> writer.err
[ -s "$REPO/protocols/llm-panel/$TASK-en.txt" ] && [ -s "$REPO/protocols/llm-panel/$TASK-zh.txt" ] && [ "$REPO/protocols/llm-panel/$TASK-en.txt" -nt "$RUN/writer.err" ] \
  || { echo "$(date -u +%FT%TZ) $TOPIC: prompt writer failed ($(head -c 200 writer.err | tr '\n' ' ')), not recorded" >> "$LOG"; exit 1; }
python3 "$T/panel_run.py" "$TASK" "$SERVICES" en,zh > "$RUN/panel.log" 2>&1
N=$(ls "$REPO/reviews/llm-panel/$DATE-$TASK/"*.md 2>/dev/null | grep -vc SYNTHESIS)
echo "$(date -u +%FT%TZ) $TOPIC: panel done, $N answers" >> "$LOG"
[ "$N" -ge 4 ] || { echo "$(date -u +%FT%TZ) $TOPIC: too few answers, no synthesis, not recorded" >> "$LOG"; exit 1; }
TOOLS_S=(--allowedTools "WebSearch" "WebFetch" "Read" "Glob" "Grep" "Write(//home/euchina/llm-panel-loop/runs/**)" "Edit(//home/euchina/llm-panel-loop/runs/**)"
  "Bash(curl:*)" "Bash(grep:*)" "Bash(pdftotext:*)" "Bash(via-casa:*)" "Bash(sleep:*)" "Bash(ls:*)" "Bash(wc:*)" "Bash(head:*)" "Bash(tools/archive_sources.sh:*)")
cd "$RUN" && timeout 2h claude -p "$(fill "$T/synth-prompt.md")" --add-dir "$REPO" "${TOOLS_S[@]}" > synth.out 2> synth.err; RC=$?
if [ $RC -ne 0 ] || [ ! -s "$RUN/SYNTHESIS.md" ]; then echo "$(date -u +%FT%TZ) $TOPIC: synthesis failed (rc $RC), not recorded" >> "$LOG"; exit 1; fi
cp "$RUN/SYNTHESIS.md" "$REPO/reviews/llm-panel/$DATE-$TASK/SYNTHESIS.md"
[ -s "$RUN/metrics.tsv" ] && cat "$RUN/metrics.tsv" >> "$REPO/data/llm-metrics.tsv"
python3 - "$RUN" "$REPO" <<'PY'
import sys,os,fcntl
run,repo=sys.argv[1:3]
lk=open('/home/euchina/research-loop/lock','a'); fcntl.flock(lk,fcntl.LOCK_EX)   # same lock as the research loop: it also writes the queue
q=repo+'/docs/research-loop/REVIEW-QUEUE.md'; s=open(q,encoding='utf8').read()
if os.path.exists(run+'/queue-section.md'):
    sec=open(run+'/queue-section.md',encoding='utf8').read().strip()+'\n\n'; i=s.find('\n## 20'); s=s[:i+1]+sec+s[i+1:].lstrip('\n') if i>=0 else s+'\n'+sec
    open(q,'w',encoding='utf8').write(s)
if os.path.exists(run+'/improvements.md'):
    p=repo+'/protocols/llm-panel/IMPROVEMENTS.md'; t=open(p,encoding='utf8').read().rstrip('\n')+'\n'
    open(p,'w',encoding='utf8').write(t+open(run+'/improvements.md',encoding='utf8').read().strip()+'\n')
PY
sudo -u euchina -H bash -lc "cd $REPO && git add reviews/llm-panel protocols/llm-panel data/llm-runs.tsv data/llm-metrics.tsv docs/research-loop sources/archive && git commit -q -m 'LLM panel (nightly): $TOPIC, $N answers; synthesis and proposals queued

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>' && git pull -q --rebase --autostash && git push -q && echo pushed" >> "$RUN/git.log" 2>&1
printf '%s\t%s\t%s answers\n' "$TOPIC" "$(date -u +%FT%TZ)" "$N" >> "$STATE"
echo "$(date -u +%FT%TZ) $TOPIC: done, $N answers, $(grep -c pushed "$RUN/git.log") pushed" >> "$LOG"
find "$BASE/runs" -mindepth 1 -maxdepth 1 -type d -mtime +60 -exec rm -rf {} +
