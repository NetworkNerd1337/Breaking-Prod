#!/usr/bin/env python3
"""Lab 04: push rendered configs to the routers.

Reads the configs rendered by render.py, diffs each one against the router's
running config, and pushes it only if it differs. Pushing means: copy the
file to the router, apply it with `vtysh -f`, verify OSPF, save with
`write memory`.

Run from the repository root:

    python3 labs/04-config-as-code/push.py
    python3 labs/04-config-as-code/push.py --router r1   # one router only

Options:
    --user USER       SSH username (default: root)
    --key PATH        SSH private key file (default: your agent / default keys)
    --rendered-dir D  where render.py wrote the configs
                      (default: labs/04-config-as-code/rendered)

How a config gets onto a router
    There is no file copy in this script. The rendered config is sent as a
    shell heredoc — `cat > /tmp/r1.conf <<'BP_EOF'` followed by the config
    text — over the same Netmiko `linux` connection Lab 03 uses. Then
    `vtysh -f /tmp/r1.conf` tells FRR to execute the file as CLI commands.
    That is the whole deploy: one file, one command, no agent on the router.

How the diff works
    The script fetches `show running-config`, strips the header lines FRR
    adds ("Building configuration...", "Current configuration:"), the "!"
    separators, blank lines, and the `line vty` section FRR adds to the
    running config but which is not part of the file — then compares what
    is left, line by line, with the rendered file. This is a simplified
    diff: it catches real changes and ignores FRR's own formatting. If it
    ever reports a difference you do not expect, read the printed diff
    before pushing.
"""

import argparse
import difflib
import json
import sys
from pathlib import Path

import yaml
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY = REPO_ROOT / "inventory" / "devices.yaml"
DEFAULT_RENDERED_DIR = REPO_ROOT / "labs" / "04-config-as-code" / "rendered"

# Lines the running config contains that the file does not. Dropped from
# both sides before diffing, so they never count as a change.
IGNORED_LINES = {
    "building configuration...",
    "current configuration:",
    "!",
    "line vty",
}


def normalize_config(text):
    """Reduce a config to its meaningful lines, in order."""
    lines = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.lower() in IGNORED_LINES:
            continue
        lines.append(line)
    return lines


def config_diff(desired, running):
    """Return a unified diff between desired and running configs, or []."""
    return list(
        difflib.unified_diff(
            normalize_config(running),
            normalize_config(desired),
            fromfile="running-config",
            tofile="rendered-config",
            lineterm="",
        )
    )


def find_neighbors(data):
    """Walk parsed JSON and collect objects that look like OSPF neighbors."""
    found = []
    if isinstance(data, dict):
        if "state" in data:
            found.append(data)
        for value in data.values():
            found.extend(find_neighbors(value))
    elif isinstance(data, list):
        for item in data:
            found.extend(find_neighbors(item))
    return found


def push_router(router, rendered_text, user, key_file):
    """Push one rendered config to one router. Returns a status string."""
    device = {
        "device_type": "linux",
        "host": router["host"],
        "username": user,
        "use_keys": True,
        "key_file": key_file,
        "allow_agent": True,
        "timeout": 15,
    }
    remote_path = f"/tmp/{router['name']}.conf"
    with ConnectHandler(**device) as connection:
        running = connection.send_command("vtysh -c 'show running-config'")
        diff = config_diff(rendered_text, running)
        if not diff:
            return "no change needed"

        print(f"  {router['name']}: config differs, pushing:")
        print("  " + "\n  ".join(diff))

        # Heredoc upload: the config text goes to the router as a file.
        heredoc = (
            f"cat > {remote_path} <<'BP_EOF'\n{rendered_text}BP_EOF\n"
        )
        connection.send_command(heredoc)
        connection.send_command(f"vtysh -f {remote_path}")
        print(f"  {router['name']}: applied with vtysh -f {remote_path}")

        neighbors_output = connection.send_command(
            "vtysh -c 'show ip ospf neighbor json'"
        )
        try:
            neighbors = find_neighbors(json.loads(neighbors_output))
        except json.JSONDecodeError:
            neighbors = []
        full = [n for n in neighbors if str(n.get("state", "")).lower().startswith("full")]
        print(f"  {router['name']}: {len(full)} of {len(neighbors)} "
              "OSPF neighbors Full after push")
        if len(neighbors) == 0 or len(full) != len(neighbors):
            return "pushed, but not all OSPF neighbors are Full — check the router"

        connection.send_command("vtysh -c 'write memory'")
        return "pushed and saved"


def main():
    parser = argparse.ArgumentParser(description="Push rendered configs to routers.")
    parser.add_argument("--inventory", default=str(DEFAULT_INVENTORY))
    parser.add_argument("--user", default="root")
    parser.add_argument("--key", default=None)
    parser.add_argument("--router", default=None, help="push to one router only")
    parser.add_argument("--rendered-dir", default=str(DEFAULT_RENDERED_DIR))
    args = parser.parse_args()

    with open(args.inventory) as handle:
        inventory = yaml.safe_load(handle)

    rendered_dir = Path(args.rendered_dir)
    routers = inventory["routers"]
    if args.router:
        routers = [r for r in routers if r["name"] == args.router]
        if not routers:
            print(f"error: no router named {args.router} in the inventory",
                  file=sys.stderr)
            return 1

    results = {}
    for router in routers:
        rendered_path = rendered_dir / f"{router['name']}.conf"
        if not rendered_path.exists():
            print(f"{router['name']}: {rendered_path} does not exist — "
                  "run render.py first.")
            results[router["name"]] = "missing rendered config"
            continue
        print(f"Connecting to {router['name']} ({router['host']}) ...")
        try:
            status = push_router(
                router, rendered_path.read_text(), args.user, args.key
            )
        except NetmikoAuthenticationException:
            status = "authentication failed — check your SSH key (Lab 00, step 5)"
        except NetmikoTimeoutException:
            status = "connection timed out — is the lab deployed? (Lab 02)"
        print(f"  {router['name']}: {status}")
        results[router["name"]] = status

    print("\nSummary:")
    for name, status in results.items():
        print(f"  {name}: {status}")

    failed = [n for n, s in results.items() if "pushed" not in s and s != "no change needed"]
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
