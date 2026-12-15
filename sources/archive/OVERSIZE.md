# Files split into parts

Files over the 100 MB limit of GitHub (and the single-file limit of Gitee) are stored as numbered parts of 40 MB, with a SHA-256 file. The whole file is git-ignored.

- `sfj.beijing.gov.cn-bdd1976851.agent.pdf` (110 MB): `.part1`, `.part2`, `.part3`, `.sha256`

Rebuild after cloning: `tools/bigfile.sh join sources/archive/sfj.beijing.gov.cn-bdd1976851.agent.pdf` (or `cat file.part1 file.part2 file.part3 > file`, then `sha256sum -c file.sha256`). To split a new oversize file: `tools/bigfile.sh split <file>`, then add the original path to `.gitignore`.
