#!/usr/bin/env bash
# French-server side of the mainland fetch worker. Runs as euchina.
#   tools/cn_worker/sync.sh push    builds the queue, copies worker + queue to the VM, starts the worker (nohup)
#   tools/cn_worker/sync.sh status  shows progress on the VM
#   tools/cn_worker/sync.sh pull    rsyncs results back and merges them into sources/archive/ (method cn-worker)
# The VM is reached through the SSH host alias "cnworker" (~/.ssh/config of euchina). Only SSH is used; the VM serves nothing.
set -euo pipefail
cd "$(dirname "$0")/../.."
H=${CN_HOST:-cnworker}; R=cnw; LOCAL=data/cn_worker; mkdir -p "$LOCAL"
case "${1:-}" in
push)
  { cut -f1 data/cn_vpn_needed.txt 2>/dev/null; cat data/cn_residential_pending.txt 2>/dev/null; } \
    | grep -oE '^https?://[^[:space:]]+' | sed 's/[.,;]$//' | sort -u > "$LOCAL/queue.txt"
  # skip what is already archived with code 200
  awk -F'\t' '$5==200{print $2}' sources/archive/index.tsv | sort -u > "$LOCAL/.have"
  comm -23 "$LOCAL/queue.txt" "$LOCAL/.have" > "$LOCAL/queue.todo"; wc -l < "$LOCAL/queue.todo"
  ssh "$H" "mkdir -p $R/out"
  scp -q tools/cn_worker/worker.py "$LOCAL/queue.todo" "$H:$R/"
  ssh "$H" "cd $R && (pgrep -f worker.py >/dev/null && echo already running) || (nohup python3 worker.py queue.todo out > worker.log 2>&1 &) ; echo started";;
status)
  ssh "$H" "cd $R && wc -l < queue.todo; wc -l < out/index.tsv 2>/dev/null; tail -3 out/index.tsv 2>/dev/null; pgrep -f worker.py >/dev/null && echo running || tail -1 worker.log";;
pull)
  rsync -az --partial "$H:$R/out/" "$LOCAL/out/"
  n=0
  while IFS=$'\t' read -r ts url f m code sha; do
    [ "$code" = 200 ] || continue
    awk -F'\t' -v u="$url" -v s="$sha" '$2==u && $6==s{f=1} END{exit !f}' sources/archive/index.tsv && continue
    cp "$LOCAL/out/$f" "sources/archive/$(basename "$f")"
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$ts" "$url" "$(basename "$f")" cn-worker "$code" "$sha" >> sources/archive/index.tsv; n=$((n+1))
  done < "$LOCAL/out/index.tsv"
  echo "merged $n new files into sources/archive/"
  awk -F'\t' '{c[$5]++} END{for(k in c) print k, c[k]}' "$LOCAL/out/index.tsv" | sort;;
*) sed -n 2,6p "$0"; exit 1;;
esac
