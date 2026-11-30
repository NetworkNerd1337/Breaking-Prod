#!/usr/bin/env python3
"""Lab 01, example 1: variables and f-strings.

A network is mostly names and numbers: hostnames, addresses, interface
names. Python stores them in variables, and f-strings turn them into the
commands and filenames you actually use.

Run it:
    python3 labs/01-python-basics/examples/01_variables.py
"""

# A string is text. An integer is a whole number.
hostname = "r1"
router_id = "1.1.1.1"
ospf_area = 0
interface_count = 3

print("hostname:", hostname)
print("router-id:", router_id)
print("OSPF area:", ospf_area)
print("interfaces:", interface_count)

# An f-string plugs variables into text. The { } parts are replaced.
print(f"Router {hostname} has router-id {router_id} in area {ospf_area}.")

# Build the names the labs use. Containerlab names a container
# clab-<lab name>-<node name>, and the labs SSH to that name.
lab_name = "breakingprod"
container_name = f"clab-{lab_name}-{hostname}"
print("container name:", container_name)
print("SSH target:", container_name)

# Strings have methods. upper() is handy for hostnames in output.
print("shouty hostname:", hostname.upper())

# Numbers do arithmetic. A /30 subnet has 4 addresses; 2 are usable.
subnet_size = 4
usable = subnet_size - 2
print(f"A /30 has {subnet_size} addresses, {usable} usable.")
