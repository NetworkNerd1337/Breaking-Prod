# Lab 02 — First Network

Deploy the reference topology — three FRR routers and two Linux hosts — and prove it works by passing traffic across it.

> **Purpose:** a real network on your laptop, and the skill of verifying it.

| Time | Level | You need first |
| --- | --- | --- |
| About 1 hour | Novice | Lab 00 done (Docker and Containerlab installed and verified); Lab 01 done (you know what is in `inventory/devices.yaml`). |

## What it teaches

- What a Containerlab topology file is: the `nodes` section says what each device is, `startup-config` points at the FRR configuration each router boots with, and `links` wires the interfaces together like cables.
- How FRR startup configuration works.
- How to verify a network: inspect, log in, ping, check OSPF.

## The network

```mermaid
flowchart TB
    classDef router fill:#1A1A1A,stroke:#4ADE80,stroke-width:2px,color:#E5E5E5
    classDef host fill:#0F2A4A,stroke:#38BDF8,stroke-width:2px,color:#E5E5E5
    R1[r1 — 1.1.1.1]:::router ---|10.0.12.0/30| R2[r2 — 2.2.2.2]:::router
    R1 ---|10.0.13.0/30| R3[r3 — 3.3.3.3]:::router
    R2 ---|10.0.23.0/30| R3
    R1 ---|10.0.1.0/24| H1[h1 — 10.0.1.10]:::host
    R3 ---|10.0.3.0/24| H2[h2 — 10.0.3.10]:::host
```

Full details — addressing table, what each node runs, and what "healthy" looks like — are on [The Reference Network](The-Reference-Network).

## Full steps

The complete steps live in the repository: [labs/02-first-network/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/02-first-network/README.md). The short version: pull the images, `containerlab deploy -t labs/02-first-network/topology.clab.yml`, inspect it, log in to a router and check OSPF, then ping `h2` from `h1`.

## What success looks like

- `containerlab inspect` shows five nodes, all `running`.
- `show ip ospf neighbor` on each router shows two neighbors in state `Full`.
- `ping -c 4 10.0.3.10` from `h1` shows `0% packet loss`.
- `traceroute` from `h1` to `h2` goes through `10.0.1.1` then `10.0.3.1` — and you can explain why the ping TTL is 62.

## Common gotchas

- **The FRR image is on Quay, not Docker Hub.** Pull `quay.io/frrouting/frr:containerlab-10.7.1`. Looking for it on Docker Hub will fail.
- **A neighbor is missing.** OSPF takes a moment to form adjacencies after boot. Wait thirty seconds and look again.
- **You cannot SSH to a host.** The hosts have no SSH server — reach `h1` with `docker exec -it clab-breakingprod-h1`, not SSH.
- **The topology file is rejected.** The current FRR kind documentation shows `daemons:` as the key; the Containerlab 0.80 release notes mention `extras.frr.daemons` as the spelling for the same setting. If `containerlab deploy` rejects one spelling, use the other.
- **Destroying the lab when you finish.** Do not. Labs 03–06 use this same deployment. Leave it running.

**Next:** [Lab 03 — Netmiko](Lab-03-Netmiko)
