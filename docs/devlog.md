# Dev log

## 2026-12-23
- Created the repo and the initial project structure.
- Moved my first VAPIX script (device info over digest auth) into `camctl/cli.py`.
- Learned: pushing over HTTPS fails with a password, so I switched the remote to SSH.
- Next: add `argparse` with an `info` subcommand.
- Turned the first script into an `argparse` CLI (`camctl info`).
- Separated request logic from printing so it can be tested.
- Learned: why passwords shouldn't be command-line flags (shell history).
