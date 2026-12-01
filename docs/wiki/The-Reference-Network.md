# The Reference Network

The one network every lab uses. Three FRRouting routers in a triangle, two Linux hosts — built once in [Lab 02 — First Network](Lab-02-First-Network) and automated by every lab after it.

> **Purpose:** know exactly what you are automating before you automate it.

| Time | Level | You need first |
| --- | --- | --- |
| 15 minutes | Novice | Nothing |

## Diagram

```mermaid
flowchart TB
    classDef router fill:#1A1A1A,stroke:#4ADE80,stroke-width:2px,color:#E5E5E5
    classDef host fill:#0F2A4A,stroke:#38BDF8,stroke-width:2px,color:#E5E5E5
    classDef you fill:#14532D,stroke:#22C55E,stroke-width:2px,color:#E5E5E5
    YOU[You — your laptop]:::you --> R1[r1 — loopback 1.1.1.1]:::router
    R1 ---|10.0.12.0/30| R2[r2 — loopback 2.2.2.2]:::router
    R1 ---|10.0.13.0/30| R3[r3 — loopback 3.3.3.3]:::router
    R2 ---|10.0.23.0/30| R3
    R1 ---|10.0.1.0/24| H1[h1 — 10.0.1.10]:::host
    R3 ---|10.0.3.0/24| H2[h2 — 10.0.3.10]:::host
```

## Addressing

All router links and loopbacks are in OSPF area 0. Every host subnet is advertised into OSPF, so `h1` can reach `h2` through the routers with no static routes.

| Link | Network | Endpoints |
| --- | --- | --- |
| r1 – r2 | 10.0.12.0/30 | r1 eth1 `10.0.12.1`, r2 eth1 `10.0.12.2` |
| r1 – r3 | 10.0.13.0/30 | r1 eth2 `10.0.13.1`, r3 eth1 `10.0.13.2` |
| r2 – r3 | 10.0.23.0/30 | r2 eth2 `10.0.23.1`, r3 eth2 `10.0.23.2` |
| r1 – h1 | 10.0.1.0/24 | r1 eth3 `10.0.1.1`, h1 `10.0.1.10` (gateway `10.0.1.1`) |
| r3 – h2 | 10.0.3.0/24 | r3 eth3 `10.0.3.1`, h2 `10.0.3.10` (gateway `10.0.3.1`) |

| Node | Loopback / router-id | Role |
| --- | --- | --- |
| r1 | `1.1.1.1/32` | core |
| r2 | `2.2.2.2/32` | core |
| r3 | `3.3.3.3/32` | core |

## What each node runs

- **r1, r2, r3** — FRRouting routers, Containerlab `kind: frr`, image `quay.io/frrouting/frr:containerlab-10.7.1` (the official containerlab image from Quay — it is not on Docker Hub). Running daemons: `ospfd` and `bfdd`. Each router boots from a startup config in `labs/02-first-network/configs/`. Data interfaces are `eth1`, `eth2`, …; `eth0` is the management interface.
- **h1, h2** — plain `alpine:3.20` Linux containers. Their addresses and default routes are set by `exec` commands in the topology file, so the lab needs no further setup after deploy.

The topology file is [`labs/02-first-network/topology.clab.yml`](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/02-first-network/topology.clab.yml). The data that describes it — names, addresses, OSPF networks — lives in [`inventory/devices.yaml`](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/inventory/devices.yaml). That inventory is the source of truth every later lab reads.

## How to inspect it

```bash
containerlab inspect -t labs/02-first-network/topology.clab.yml
```

All five nodes should say `running`. The IPv4 addresses shown are the management addresses. Get them as JSON any time with:

```bash
python3 scripts/get-mgmt-ips.py labs/02-first-network/topology.clab.yml
```

Containerlab adds the node names (like `clab-breakingprod-r1`) to your machine's `/etc/hosts`, so the routers are reachable by name. The `admin` user lands straight in the routing CLI (`vtysh`); `root` gets a Linux shell. The `admin` password is `admin`. Your SSH key works too — Containerlab installs your public key into the nodes at deploy time.

Check OSPF on any router:

```bash
ssh admin@clab-breakingprod-r1 'vtysh -c "show ip ospf neighbor"'
```

## What "healthy" looks like

- `containerlab inspect` shows five nodes, all `running`.
- `show ip ospf neighbor` on each router shows two neighbors, both in state `Full`. If a neighbor is missing, wait thirty seconds and look again — OSPF takes a moment to form adjacencies after boot.
- `h1` pings `h2` with no loss. The TTL of 62 tells the story: the packet started at 64 and crossed two routers (`r1` and `r3`) to get there.
- Every router knows every loopback and every host subnet — check with `show ip route ospf json`.

Leave the lab running when you finish Lab 02. Labs 03–06 use this same deployment.

**Next:** [Lab 00 — Setup](Lab-00-Setup)
