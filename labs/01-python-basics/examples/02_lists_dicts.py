#!/usr/bin/env python3
"""Lab 01, example 2: lists and dictionaries.

A list holds things in order. A dictionary holds things by name. A network
inventory is a list of dictionaries: one dictionary per device, each with
the same keys.

Run it:
    python3 labs/01-python-basics/examples/02_lists_dicts.py
"""

# A list of interface names, in order.
interfaces = ["eth1", "eth2", "eth3"]
print("interfaces:", interfaces)
print("first interface:", interfaces[0])
print("last interface:", interfaces[-1])
print("how many:", len(interfaces))

# A dictionary describes one router. Keys are names, values are the data.
r1 = {
    "name": "r1",
    "loopback": "1.1.1.1/32",
    "router_id": "1.1.1.1",
    "interfaces": ["eth1", "eth2", "eth3"],
}

print("router name:", r1["name"])
print("loopback:", r1["loopback"])

# A list of dictionaries is the whole inventory.
routers = [
    {"name": "r1", "loopback": "1.1.1.1/32"},
    {"name": "r2", "loopback": "2.2.2.2/32"},
    {"name": "r3", "loopback": "3.3.3.3/32"},
]

# Indexing: routers[1] is the second router, ["name"] is its name.
print("second router:", routers[1]["name"])

# .get() reads a key without crashing if it is missing.
print("r1 role:", r1.get("role", "not set"))

# A dictionary can hold a list, and a list can hold a dictionary.
# This nesting is exactly how the YAML inventory in inventory/devices.yaml
# is structured, and how the Jinja2 templates in Lab 04 read it.
r1_full = {
    "name": "r1",
    "interfaces": [
        {"name": "eth1", "address": "10.0.12.1/30", "description": "to r2"},
        {"name": "eth2", "address": "10.0.13.1/30", "description": "to r3"},
    ],
}
print("r1 eth1 address:", r1_full["interfaces"][0]["address"])
