#!/usr/bin/env python3
"""Lab 01 exercise: build the device inventory.

The later labs read their device list from inventory/devices.yaml. This
script builds that file from a Python data structure and writes it as YAML.

It only knows about r1 so far. Your job: extend it to the full lab network.

    r1: eth1 10.0.12.1/30 (to r2), eth2 10.0.13.1/30 (to r3),
        eth3 10.0.1.1/24 (to h1), loopback 1.1.1.1/32
    r2: eth1 10.0.12.2/30 (to r1), eth2 10.0.23.1/30 (to r3),
        loopback 2.2.2.2/32
    r3: eth1 10.0.13.2/30 (to r1), eth2 10.0.23.2/30 (to r2),
        eth3 10.0.3.1/24 (to h2), loopback 3.3.3.3/32
    h1: 10.0.1.10/24, gateway 10.0.1.1, attached to r1
    h2: 10.0.3.10/24, gateway 10.0.3.1, attached to r3

Rules for the data structure:

- Every router has: name, host (the Containerlab name, clab-breakingprod-<name>),
  role, loopback, router_id, a list of interfaces, and ospf_networks.
- Every interface has: name, description, address, ospf (true when OSPF runs
  on it). Every interface in this lab runs OSPF.
- ospf_networks lists every network OSPF should advertise, including the
  loopback as a /32.
- Every host has: name, host (clab-breakingprod-<name>), address, gateway,
  attached_to.

Run it: it writes my-inventory.yaml in the current directory, so the real
inventory is untouched until yours matches it:

    python3 labs/01-python-basics/exercises/build_inventory.py

Then compare yours with the finished inventory:

    diff my-inventory.yaml inventory/devices.yaml

If you get stuck, a finished solution is on the solutions branch:
https://github.com/NetworkNerd1337/Breaking-Prod/tree/solutions/labs/01-python-basics/solutions
Try it yourself first.
"""

from pathlib import Path

import yaml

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
    # Add r2 here, in the same shape as r1.
    # Add r3 here, in the same shape as r1.
]

HOSTS = [
    # Add h1 here: name, host, address, gateway, attached_to.
    # Add h2 here, in the same shape as h1.
]


def build_inventory():
    """Return the inventory as a Python dictionary."""
    return {
        "lab_name": "breakingprod",
        "routers": ROUTERS,
        "hosts": HOSTS,
    }


def main():
    output = Path("my-inventory.yaml")
    inventory = build_inventory()
    output.write_text(yaml.safe_dump(inventory, sort_keys=False))
    print(f"Wrote {output} with {len(ROUTERS)} router(s) "
          f"and {len(HOSTS)} host(s).")


if __name__ == "__main__":
    main()
