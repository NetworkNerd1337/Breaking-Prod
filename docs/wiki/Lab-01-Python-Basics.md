# Lab 01: Python Basics

Learn the Python a network engineer actually uses, and build the device inventory every later lab reads.

Novice level, 1 to 2 hours, and no Python experience needed beyond a finished Lab 00 (Python 3.11+, virtual environment active, packages installed). This is Python from zero, aimed at a network, and it ends with the one file every other lab depends on.

## Key ideas

- Variables, strings, and f-strings.
- Lists and dictionaries: the shape of every inventory you will ever write.
- Loops and functions: doing the same thing once per device.
- Reading JSON and YAML files.
- The inventory itself: `inventory/devices.yaml` holds the lab name, one entry per router (name, SSH host, role, loopback, router-id, interfaces, and the networks OSPF advertises), and one entry per host (name, SSH host, address, gateway, and which router it hangs off). Every later lab reads this file, so know what is in it.

## The steps

The complete steps, with the worked examples and their expected output, live in the repository: [labs/01-python-basics/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/01-python-basics/README.md). The short version: run the four example scripts in `examples/`, change things to see what happens, then do the exercise, extend `exercises/build_inventory.py` from `r1` alone to the full network and compare your result with the finished inventory using `diff my-inventory.yaml inventory/devices.yaml`.

## Done when

- Each example script runs without errors and prints the output shown in the lab README.
- `diff my-inventory.yaml inventory/devices.yaml` prints nothing; your inventory matches.
- You can explain, in your own words, why the inventory is a list of dictionaries and not three separate files.

## Snags

- **Reading the solution first.** A finished solution lives on the [`solutions` branch](https://github.com/NetworkNerd1337/Breaking-Prod/tree/solutions/labs/01-python-basics/solutions). Try it yourself first; it's there for when you're stuck, not as the first thing to read.
- **Editing the real inventory.** The exercise writes `my-inventory.yaml` in the current directory, so the real inventory is untouched until yours matches it. Do not edit `inventory/devices.yaml` in this lab.
- **The inventory is the point.** When the capstone adds a fourth router, this is the file that changes. If you rush this lab, every later lab is harder.

**Next:** [Lab 02: First Network](Lab-02-First-Network)
