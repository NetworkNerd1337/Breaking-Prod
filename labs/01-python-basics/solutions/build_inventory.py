#!/usr/bin/env python3
"""Lab 01 solution: build the full device inventory.

This is the finished version of the exercise in
labs/01-python-basics/exercises/build_inventory.py. It writes the inventory
the later labs consume, at inventory/devices.yaml.

Run it from anywhere in the repository:

    python3 labs/01-python-basics/solutions/build_inventory.py

It resolves the repository root from its own location, so the output path
does not depend on where you run it from. Re-running it overwrites the
inventory with the same content.
"""

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
OUTPUT = REPO_ROOT / "inventory" / "devices.yaml"

ROUTERS = [
    {
        "name": "r1",
        "host": "clab-breakingprod-r1",
        "role": "core",
        "loopback": "1.1.1.1/32",
        "router_id": "1.1.1.1",
        "interfaces": [
            {
                "name": "eth1",
                "description": "to r2",
                "address": "10.0.12.1/30",
                "ospf": True,
            },
            {
                "name": "eth2",
                "description": "to r3",
                "address": "10.0.13.1/30",
                "ospf": True,
            },
            {
                "name": "eth3",
                "description": "to h1",
                "address": "10.0.1.1/24",
                "ospf": True,
            },
        ],
        "ospf_networks": [
            "10.0.12.0/30",
            "10.0.13.0/30",
            "10.0.1.0/24",
            "1.1.1.1/32",
        ],
    },
    {
        "name": "r2",
        "host": "clab-breakingprod-r2",
        "role": "core",
        "loopback": "2.2.2.2/32",
        "router_id": "2.2.2.2",
        "interfaces": [
            {
                "name": "eth1",
                "description": "to r1",
                "address": "10.0.12.2/30",
                "ospf": True,
            },
            {
                "name": "eth2",
                "description": "to r3",
                "address": "10.0.23.1/30",
                "ospf": True,
            },
        ],
        "ospf_networks": [
            "10.0.12.0/30",
            "10.0.23.0/30",
            "2.2.2.2/32",
        ],
    },
    {
        "name": "r3",
        "host": "clab-breakingprod-r3",
        "role": "core",
        "loopback": "3.3.3.3/32",
        "router_id": "3.3.3.3",
        "interfaces": [
            {
                "name": "eth1",
                "description": "to r1",
                "address": "10.0.13.2/30",
                "ospf": True,
            },
            {
                "name": "eth2",
                "description": "to r2",
                "address": "10.0.23.2/30",
                "ospf": True,
            },
            {
                "name": "eth3",
                "description": "to h2",
                "address": "10.0.3.1/24",
                "ospf": True,
            },
        ],
        "ospf_networks": [
            "10.0.13.0/30",
            "10.0.23.0/30",
            "10.0.3.0/24",
            "3.3.3.3/32",
        ],
    },
]

HOSTS = [
    {
        "name": "h1",
        "host": "clab-breakingprod-h1",
        "address": "10.0.1.10/24",
        "gateway": "10.0.1.1",
        "attached_to": "r1",
    },
    {
        "name": "h2",
        "host": "clab-breakingprod-h2",
        "address": "10.0.3.10/24",
        "gateway": "10.0.3.1",
        "attached_to": "r3",
    },
]


def build_inventory():
    """Return the inventory as a Python dictionary."""
    return {
        "lab_name": "breakingprod",
        "routers": ROUTERS,
        "hosts": HOSTS,
    }


def main():
    inventory = build_inventory()
    OUTPUT.write_text(yaml.safe_dump(inventory, sort_keys=False))
    print(f"Wrote {OUTPUT} with {len(ROUTERS)} routers "
          f"and {len(HOSTS)} hosts.")


if __name__ == "__main__":
    main()
