#!/usr/bin/env python3
"""Lab 01, example 3: loops and functions.

Automation is a loop: do the same small thing once per device, instead of
once per device by hand. A function names the small thing so the loop reads
like a sentence.

Run it:
    python3 labs/01-python-basics/examples/03_loops_functions.py
"""

routers = [
    {"name": "r1", "loopback": "1.1.1.1/32"},
    {"name": "r2", "loopback": "2.2.2.2/32"},
    {"name": "r3", "loopback": "3.3.3.3/32"},
]


def container_name(lab, router):
    """Return the Containerlab container name for a router."""
    return f"clab-{lab}-{router}"


def ospf_network(loopback):
    """Return the /32 network a loopback belongs in for OSPF."""
    return loopback


# A loop runs the same code once per item.
for router in routers:
    print(f"{router['name']}: loopback {router['loopback']}")

print()

# The loop calls the function, so the body stays short.
for router in routers:
    print(container_name("breakingprod", router["name"]))

print()

# A list comprehension builds a new list from an old one in one line.
loopbacks = [router["loopback"] for router in routers]
print("all loopbacks:", loopbacks)

# A function with a loop inside it does a whole job in one call.
def routers_with_loopback(routers, prefix):
    """Return the names of routers whose loopback starts with prefix."""
    names = []
    for router in routers:
        if router["loopback"].startswith(prefix):
            names.append(router["name"])
    return names


print("routers in 1.x:", routers_with_loopback(routers, "1."))
print("routers in 2.x:", routers_with_loopback(routers, "2."))
