# camctl

Command-line tool for querying network cameras via VAPIX.

> Unofficial personal project, not affiliated with or endorsed by any camera manufacturer. Work in progress.

## Status

Early development. Right now it reads basic device info (model and firmware) from a camera. See the [roadmap](#roadmap) for what's planned.

## Setup

```bash
git clone git@github.com:Rogervigulaboy/camctl.git
cd camctl
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python -m camctl.cli info --ip 192.0.2.10 --user root
```

The password is read from the `CAM_PASS` environment variable, or prompted for (hidden) if it isn't set. `--ip` and `--user` can also come from `CAM_IP` and `CAM_USER`. Use `--help` for all options.. Credentials can also be set with the `CAM_IP`, `CAM_USER`, and `CAM_PASS` environment variables. They are never stored in the code.

### Output formats

```bash
camctl info --ip 192.0.2.10 --user root --format json
camctl info --ip 192.0.2.10 --user root --format csv
```

`--format` accepts `text` (default), `json`, or `csv`. Data goes to stdout and errors to stderr, so output can be piped, for example into `jq`.

## Roadmap

- [ ] `argparse` interface with an `info` subcommand
- [ ] `--format json|csv` output
- [ ] `snapshot` subcommand
- [ ] Tests with `pytest` and mocked responses
- [ ] GitHub Actions workflow to run the tests

## Progress

See the [dev log](docs/devlog.md).

## License

MIT
