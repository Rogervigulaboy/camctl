# Dev log

## 2026-12-23 (evening): output formats
- Added `--format json|csv` to `camctl info`.
- Kept data on stdout and errors on stderr so output can be piped into `jq`.
- Next: `snapshot` subcommand.

## 2026-12-23: argparse CLI
- Turned the first script into an `argparse` CLI (`camctl info`).
- Separated request logic from printing so it can be tested.
- Learned: passwords shouldn't be command-line flags (they end up in shell history).
- Learned: `git branch -d` warns when a branch isn't merged yet. Wait for the PR to merge and `git pull` first.

## 2026-12-23: project setup
- Created the repo and the initial project structure.
- Moved my first VAPIX script (device info over digest auth) into `camctl/cli.py`.
- Learned: pushing over HTTPS fails with a password, so I switched the remote to SSH.
