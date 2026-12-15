#!/bin/bash
# Files over ~95 MB do not fit GitHub (100 MB) or Gitee: keep them as numbered parts.
#   tools/bigfile.sh split <file>   -> <file>.part1, .part2, ... (40 MB each) + <file>.sha256 ; original stays local and git-ignored
#   tools/bigfile.sh join  <file>   -> rebuilds <file> from the parts and verifies the SHA-256
set -e
cmd=$1; f=$2
case $cmd in
 split) sha256sum "$f" | sed "s# .*/# #" > "$f.sha256"; split -b 40M -d --numeric-suffixes=1 -a 1 "$f" "$f.part"; ls -l "$f".part* ;;
 join)  cat $(ls "$f".part* | sort -V) > "$f"; (cd "$(dirname "$f")" && sha256sum -c "$(basename "$f").sha256") ;;
 *) echo "usage: $0 split|join <file>"; exit 1 ;;
esac
