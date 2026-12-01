# Glossary

Terms a novice will meet in these labs, in plain language.

> **Purpose:** look a word up without leaving the wiki.

| Time | Level | You need first |
| --- | --- | --- |
| As needed | Novice | Nothing |

## A–C

- **Ansible** — a tool that configures machines by running a playbook: a list of tasks written in YAML. The labs use it in [Lab 05 — Ansible](Lab-05-Ansible).
- **CI (continuous integration)** — an automated check that runs on every push and pull request. This repo's CI compiles every Python file, validates every YAML file, and syntax-checks every shell script. See [Lab 06 — Git & CI](Lab-06-Git-and-CI).
- **Containerlab** — a tool that turns a YAML topology file into a running network of containers. It wires the links, starts the nodes, and gives them names your machine can resolve. See [Lab 02 — First Network](Lab-02-First-Network).
- **Control node** — the machine Ansible runs on (your laptop). Playbooks render templates and make decisions here; the routers only receive commands. See [Lab 05 — Ansible](Lab-05-Ansible).

## F–J

- **FRR (FRRouting)** — free, open-source routing software that runs OSPF, BGP, and more. The lab routers run FRR inside containers, and its CLI is called `vtysh`. See [The Reference Network](The-Reference-Network).
- **Idempotency** — the property of a task that makes it safe to run twice: the second run changes nothing because the system already matches what you asked for. Ansible playbooks are built around it. See [Lab 05 — Ansible](Lab-05-Ansible).
- **Inventory** — a file that describes the network as data: device names, addresses, interfaces, and OSPF networks. In this project it is `inventory/devices.yaml`, and it is the single source of truth every lab reads. See [Lab 01 — Python Basics](Lab-01-Python-Basics).
- **Jinja2** — a templating language for Python. You write a config once with placeholders like `{{ router.name }}`, and Jinja2 renders one finished config per router from the inventory. See [Lab 04 — Config as Code](Lab-04-Config-as-Code).

## N–O

- **Netmiko** — a Python library that opens SSH connections to network devices and runs commands on them. The labs use it in [Lab 03 — Netmiko](Lab-03-Netmiko).
- **OSPF (Open Shortest Path First)** — the routing protocol the lab network runs. Each router advertises its networks to its neighbors, and every router builds the same picture of the network from those advertisements. All links are in OSPF area 0. See [The Reference Network](The-Reference-Network).

## V–Y

- **vtysh** — the FRR command-line interface. The `admin` user lands straight in it when you SSH to a router; automation runs it with `vtysh -c '…'` for single commands or `vtysh -f <file>` to run a file of commands. See [Lab 03 — Netmiko](Lab-03-Netmiko).
- **YAML** — a plain-text format for structured data, used for the inventory, the topology file, and Ansible playbooks. Indentation matters — it is how YAML knows what belongs to what.

**Next:** [Troubleshooting](Troubleshooting)
