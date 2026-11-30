#!/usr/bin/env python3
"""Print the management name and IPv4 address of every node in a lab.

Reads the JSON output of `containerlab inspect`, so the lab must be deployed
first. Run from the repository root:

    python3 scripts/get-mgmt-ips.py labs/02-first-network/topology.clab.yml

Example output (addresses are from the lab's management network, and will
differ on your machine):

    clab-breakingprod-r1 -> 172.20.20.2
    clab-breakingprod-r2 -> 172.20.20.3
    clab-breakingprod-r3 -> 172.20.20.4
    clab-breakingprod-h1 -> 172.20.20.5
    clab-breakingprod-h2 -> 172.20.20.6

If a node has no address yet (still starting), it is listed as "no address".
"""

import argparse
import json
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="List management IPs for a Containerlab topology."
    )
    parser.add_argument("topology", help="path to the .clab.yml topology file")
    args = parser.parse_args()

    try:
        result = subprocess.run(
            ["containerlab", "inspect", "-t", args.topology, "--format", "json"],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        print("error: `containerlab` is not installed or not on PATH.", file=sys.stderr)
        print("Run Lab 00 first.", file=sys.stderr)
        return 1

    if result.returncode != 0:
        print("error: `containerlab inspect` failed:", file=sys.stderr)
        print(result.stderr.strip(), file=sys.stderr)
        return 1

    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        print(f"error: could not parse `containerlab inspect` output: {exc}",
              file=sys.stderr)
        return 1

    containers = data.get("containers", [])
    if not containers:
        print("No containers found. Is the lab deployed?")
        print("Deploy it with: containerlab deploy -t " + args.topology)
        return 1

    for container in containers:
        name = container.get("name", "unknown")
        address = container.get("ipv4_address", "") or "no address"
        print(f"{name} -> {address}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
