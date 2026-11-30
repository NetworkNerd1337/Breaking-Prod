#!/usr/bin/env python3
"""Capstone verification: check the four-router network.

Connects to every router in inventory/devices.yaml, reads OSPF neighbors as
JSON, and checks each router has the expected number of neighbors, all in
state Full. Run after deploying the capstone topology:

    python3 labs/capstone/verify.py

Expected neighbor counts for the finished capstone:
    r1: 2 (r2, r3)
    r2: 3 (r1, r3, r4)
    r3: 3 (r1, r2, r4)
    r4: 2 (r2, r3)

Exits 0 only if every router passes. A failure names the router and what
was wrong — read it, fix the inventory or the config, and run it again.
"""

import argparse
import json
import sys
from pathlib import Path

import yaml
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY = REPO_ROOT / "inventory" / "devices.yaml"

EXPECTED_NEIGHBORS = {
    "r1": 2,
    "r2": 3,
    "r3": 3,
    "r4": 2,
}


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


def check_router(router, user, key_file):
    """Return (passed, message) for one router."""
    device = {
        "device_type": "linux",
        "host": router["host"],
        "username": user,
        "use_keys": True,
        "key_file": key_file,
        "allow_agent": True,
        "timeout": 15,
    }
    with ConnectHandler(**device) as connection:
        output = connection.send_command("vtysh -c 'show ip ospf neighbor json'")
    try:
        neighbors = find_neighbors(json.loads(output))
    except json.JSONDecodeError:
        return False, "could not parse OSPF neighbor JSON"
    full = [n for n in neighbors if str(n.get("state", "")).lower().startswith("full")]
    expected = EXPECTED_NEIGHBORS.get(router["name"])
    if expected is None:
        return False, f"no expected neighbor count defined for {router['name']}"
    if len(neighbors) != expected:
        return False, (f"expected {expected} OSPF neighbors, "
                       f"found {len(neighbors)}")
    if len(full) != len(neighbors):
        return False, (f"{len(full)} of {len(neighbors)} neighbors Full — "
                       "wait a minute for OSPF, then re-run")
    return True, f"{len(neighbors)} OSPF neighbors, all Full"


def main():
    parser = argparse.ArgumentParser(description="Verify the capstone network.")
    parser.add_argument("--inventory", default=str(DEFAULT_INVENTORY))
    parser.add_argument("--user", default="root")
    parser.add_argument("--key", default=None)
    args = parser.parse_args()

    with open(args.inventory) as handle:
        inventory = yaml.safe_load(handle)

    results = {}
    for router in inventory["routers"]:
        print(f"Checking {router['name']} ({router['host']}) ...")
        try:
            passed, message = check_router(router, args.user, args.key)
        except NetmikoAuthenticationException:
            passed, message = False, "authentication failed — check your SSH key"
        except NetmikoTimeoutException:
            passed, message = False, "connection timed out — is the lab deployed?"
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {router['name']}: {message}")
        results[router["name"]] = passed

    print()
    passed_count = sum(1 for ok in results.values() if ok)
    print(f"{passed_count} of {len(results)} routers passed.")
    if passed_count == len(results):
        print("Capstone network verified.")
        return 0
    print("Not there yet — fix the failures above and re-run.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
