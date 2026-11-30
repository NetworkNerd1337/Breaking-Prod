#!/usr/bin/env python3
"""Lab 01, example 4: reading files.

Automation reads its input from files instead of hard-coding it. This lab
reads the inventory two ways: JSON for data that comes from a device, YAML
for data a human writes. YAML is what inventory/devices.yaml uses.

Run it from the repository root:
    python3 labs/01-python-basics/examples/04_reading_files.py
"""

import json
from pathlib import Path

import yaml

# __file__ is this script's path. Its parents walk up the directory tree:
# examples/ -> 01-python-basics/ -> labs/ -> the repository root.
REPO_ROOT = Path(__file__).resolve().parents[3]
INVENTORY = REPO_ROOT / "inventory" / "devices.yaml"


def main():
    # JSON: strict, machine-written. json.load turns text into Python data.
    sample = '{"router": "r1", "neighbors": 2, "ospf_up": true}'
    data = json.loads(sample)
    print("JSON:", data["router"], "has", data["neighbors"], "neighbors.")

    # YAML: the human-written equivalent. yaml.safe_load does the same job.
    inventory = yaml.safe_load(INVENTORY.read_text())
    print("lab name:", inventory["lab_name"])
    print("routers in the inventory:")
    for router in inventory["routers"]:
        print(f"  {router['name']}: loopback {router['loopback']}, "
              f"{len(router['interfaces'])} interfaces")
    print("hosts in the inventory:")
    for host in inventory["hosts"]:
        print(f"  {host['name']}: {host['address']} via {host['gateway']}")


if __name__ == "__main__":
    main()
