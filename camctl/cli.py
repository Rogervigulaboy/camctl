"""camctl - command-line tool for querying network cameras via VAPIX."""
import argparse
import csv
import getpass
import io
import json
import os
import sys

import requests
from requests.auth import HTTPDigestAuth

TIMEOUT = 5
FORMATS = ["text", "json", "csv"]


class CamctlError(Exception):
    """An error that should be shown to the user as one clean line."""


def parse_params(text):
    """Parse the 'key=value' lines returned by param.cgi into a dict."""
    data = {}
    for line in text.splitlines():
        key, sep, value = line.partition("=")
        if sep:
            data[key.strip()] = value.strip()
    return data


def find_value(data, suffix):
    """Return the value of the first key ending in `suffix`, or 'unknown'."""
    return next((v for k, v in data.items() if k.endswith(suffix)), "unknown")


def get_device_info(ip, user, password):
    """Return {'model': ..., 'firmware': ...}. Raises CamctlError on failure."""
    url = f"http://{ip}/axis-cgi/param.cgi"
    params = {"action": "list", "group": "Brand.ProdNbr,Properties.Firmware.Version"}
    try:
        r = requests.get(
            url, params=params, auth=HTTPDigestAuth(user, password), timeout=TIMEOUT
        )
    except requests.exceptions.Timeout:
        raise CamctlError(f"Timed out connecting to {ip}")
    except requests.exceptions.ConnectionError:
        raise CamctlError(f"Cannot connect to {ip}")
    except requests.exceptions.RequestException as e:
        raise CamctlError(f"Request failed: {e}")

    if r.status_code == 401:
        raise CamctlError("Authentication failed (check username and password)")
    if r.status_code != 200:
        raise CamctlError(f"Unexpected response from {ip}: HTTP {r.status_code}")

    data = parse_params(r.text)
    return {
        "model": find_value(data, "Brand.ProdNbr"),
        "firmware": find_value(data, "Properties.Firmware.Version"),
    }


def format_info(info, fmt="text"):
    """Return the device info as a string in the requested format."""
    if fmt == "json":
        return json.dumps(info, indent=2)
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=["model", "firmware"], lineterminator="\n")
        writer.writeheader()
        writer.writerow(info)
        return buf.getvalue().rstrip("\n")
    return f"Model:    {info['model']}\nFirmware: {info['firmware']}"


def build_parser():
    parser = argparse.ArgumentParser(
        prog="camctl", description="Query network cameras via VAPIX."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    info = sub.add_parser("info", help="show camera model and firmware version")
    info.add_argument("--ip", default=os.environ.get("CAM_IP"),
                      help="camera IP address (or set CAM_IP)")
    info.add_argument("--user", default=os.environ.get("CAM_USER"),
                      help="username (or set CAM_USER)")
    info.add_argument("--format", choices=FORMATS, default="text",
                      help="output format (default: text)")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "info":
        if not args.ip:
            parser.error("--ip is required (or set CAM_IP)")
        if not args.user:
            parser.error("--user is required (or set CAM_USER)")
        try:
            password = os.environ.get("CAM_PASS") or getpass.getpass("Password: ")
            info = get_device_info(args.ip, args.user, password)
        except KeyboardInterrupt:
            print(file=sys.stderr)
            return 130
        except CamctlError as e:
            print(f"error: {e}", file=sys.stderr)
            return 1
        print(format_info(info, args.format))
    return 0


if __name__ == "__main__":
    sys.exit(main())
