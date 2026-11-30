#!/usr/bin/env python3
"""Lab 03: collect facts from the routers with Netmiko.

Connects to every router in inventory/devices.yaml, runs FRR show commands,
and writes a facts report. Run from the repository root:

    python3 labs/03-netmiko/facts.py

Options:
    --user USER     SSH username (default: root)
    --key PATH      SSH private key file (default: your agent / default keys)
    --output-dir D  where to save raw command output (default: labs/03-netmiko/outputs)
    --report FILE   where to write the Markdown report
                    (default: labs/03-netmiko/facts-report.md)

Why Netmiko's `linux` device type?
    Netmiko has no FRR device type (checked: 416 device types in Netmiko
    4.8.0, none for FRR). The lab routers are Linux containers running FRR,
    so this script SSHs in as `root` — a normal Linux shell — and runs
    `vtysh -c '...'` for every FRR command. The `admin` user lands directly
    in the vtysh CLI and is for interactive use; automation uses `root`.

Why JSON output?
    FRR's show commands accept a `json` suffix, for example
    `show ip ospf neighbor json`. JSON parses cleanly; screen-scraped text
    does not. No TextFSM templates are used here — FRR's output format is
    its own, and no template was verified against it.
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY = REPO_ROOT / "inventory" / "devices.yaml"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "labs" / "03-netmiko" / "outputs"
DEFAULT_REPORT = REPO_ROOT / "labs" / "03-netmiko" / "facts-report.md"

# Command (run inside vtysh) -> file the raw output is saved to.
COMMANDS = {
    "ospf-neighbors": "show ip ospf neighbor json",
    "ospf-interfaces": "show ip ospf interface json",
    "routes": "show ip route json",
    "version": "show version",
}


def load_inventory(path):
    """Load the YAML inventory and return the list of routers."""
    with open(path) as handle:
        inventory = yaml.safe_load(handle)
    return inventory["routers"]


def run_vtysh(connection, command):
    """Run one FRR command through vtysh and return its stdout."""
    return connection.send_command(f"vtysh -c '{command}'")


def find_neighbors(data):
    """Walk parsed JSON and collect every object that looks like an OSPF neighbor.

    FRR's exact JSON field names were not observed from a live router, so
    this does not assume a schema: any object carrying a "state" key is
    treated as a neighbor, wherever it sits in the document.
    """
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


def count_routes(data):
    """Return (total prefixes, OSPF prefixes) from `show ip route json`.

    The output is a mapping of prefix -> list of route entries. A route
    entry names its protocol, so OSPF routes are counted by looking for
    "ospf" in the entry.
    """
    if not isinstance(data, dict):
        return 0, 0
    total = len(data)
    ospf = 0
    for entries in data.values():
        if isinstance(entries, list):
            for entry in entries:
                if isinstance(entry, dict):
                    protocol = str(entry.get("protocol", "")).lower()
                    if protocol == "ospf":
                        ospf += 1
                        break
    return total, ospf


def summarize_router(name, host, outputs):
    """Build the report section for one router from its saved outputs."""
    lines = [f"## {name} ({host})", ""]
    neighbors = []
    try:
        neighbors = find_neighbors(json.loads(outputs["ospf-neighbors"]))
    except (json.JSONDecodeError, KeyError):
        lines.append("- OSPF neighbors: could not parse JSON output.")
    if neighbors:
        full = [n for n in neighbors if str(n.get("state", "")).lower().startswith("full")]
        lines.append(f"- OSPF neighbors: {len(neighbors)} ({len(full)} Full)")
        for neighbor in neighbors:
            neighbor_id = (
                neighbor.get("neighborId")
                or neighbor.get("neighbor_id")
                or neighbor.get("routerId")
                or neighbor.get("address")
                or "?"
            )
            address = neighbor.get("address") or neighbor.get("neighborIp") or "?"
            interface = (
                neighbor.get("ifName")
                or neighbor.get("interface")
                or neighbor.get("ifname")
                or "?"
            )
            state = neighbor.get("state", "?")
            lines.append(f"  - {neighbor_id} via {address} on {interface}: {state}")
    elif "ospf-neighbors" in outputs:
        lines.append("- OSPF neighbors: none found.")

    try:
        interfaces = json.loads(outputs["ospf-interfaces"])
        if isinstance(interfaces, dict):
            ospf_ifaces = interfaces.get("interfaces", interfaces)
            count = len(ospf_ifaces) if isinstance(ospf_ifaces, (dict, list)) else 0
        else:
            count = len(interfaces)
        lines.append(f"- OSPF interfaces: {count}")
    except (json.JSONDecodeError, KeyError):
        lines.append("- OSPF interfaces: could not parse JSON output.")

    try:
        total, ospf = count_routes(json.loads(outputs["routes"]))
        lines.append(f"- Routes: {total} prefixes, {ospf} learned via OSPF")
    except (json.JSONDecodeError, KeyError):
        lines.append("- Routes: could not parse JSON output.")

    version = outputs.get("version", "").strip().splitlines()
    if version:
        lines.append(f"- Version: {version[0]}")
    lines.append("")
    return "\n".join(lines)


def collect_facts(router, user, key_file, output_dir):
    """Connect to one router, run the commands, save raw output.

    Returns a dict of command name -> stdout. Raises on connection failure.
    """
    device = {
        "device_type": "linux",
        "host": router["host"],
        "username": user,
        "use_keys": True,
        "key_file": key_file,
        "allow_agent": True,
        "timeout": 15,
    }
    outputs = {}
    with ConnectHandler(**device) as connection:
        for name, command in COMMANDS.items():
            output = run_vtysh(connection, command)
            outputs[name] = output
            suffix = "json" if name != "version" else "txt"
            (output_dir / f"{router['name']}-{name}.{suffix}").write_text(output)
    return outputs


def main():
    parser = argparse.ArgumentParser(description="Collect router facts with Netmiko.")
    parser.add_argument("--inventory", default=str(DEFAULT_INVENTORY))
    parser.add_argument("--user", default="root")
    parser.add_argument("--key", default=None)
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--report", default=str(DEFAULT_REPORT))
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    routers = load_inventory(args.inventory)
    sections = []
    failures = []

    for router in routers:
        print(f"Connecting to {router['name']} ({router['host']}) ...")
        try:
            outputs = collect_facts(router, args.user, args.key, output_dir)
        except NetmikoAuthenticationException:
            print(f"  Authentication failed for {router['name']}. "
                  "Check your SSH key (Lab 00, step 5).")
            failures.append(router["name"])
            continue
        except NetmikoTimeoutException:
            print(f"  Timed out connecting to {router['name']}. "
                  "Is the lab deployed? (Lab 02)")
            failures.append(router["name"])
            continue
        sections.append(summarize_router(router["name"], router["host"], outputs))
        print(f"  Done: {router['name']}")

    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    report = [
        "# Network facts report",
        "",
        f"Generated: {generated}",
        f"Routers checked: {len(sections)} of {len(routers)}",
        "",
    ]
    report.extend(sections)
    if failures:
        report.append("## Failures")
        report.append("")
        for name in failures:
            report.append(f"- {name}: could not connect (see output above)")
        report.append("")

    Path(args.report).write_text("\n".join(report))
    print(f"\nReport written to {args.report}")

    if failures:
        print(f"{len(failures)} router(s) failed. Fix the connection and re-run.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
