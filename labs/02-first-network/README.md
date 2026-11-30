# Lab 02 — First Network

## Objective

Deploy the reference topology — three FRR routers and two Linux hosts — and
prove it works by passing traffic across it.

## What you will learn

- What a Containerlab topology file is
- How FRR startup configuration works
- How to verify a network: inspect, log in, ping, check OSPF

## Prerequisites

- Lab 00 done: Docker and Containerlab installed and verified
- Lab 01 done: you know what is in `inventory/devices.yaml`

## The topology

```
        r1
       /  \
  10.0.12.0/30  10.0.13.0/30
     /      \
   r2 ------ r3
  10.0.23.0/30
   |        |
  h1       h2
```

- `r1`, `r2`, `r3`: FRRouting routers, OSPF area 0, loopbacks `1.1.1.1`,
  `2.2.2.2`, `3.3.3.3`
- `h1` (`10.0.1.10/24`) hangs off `r1`; `h2` (`10.0.3.10/24`) hangs off `r3`
- Every router link is a `/30`; every host subnet is advertised into OSPF,
  so `h1` can reach `h2` through the routers with no static routes

The topology file is `topology.clab.yml` in this directory. Read it before
you deploy it: the `nodes` section says what each device is, `startup-config`
points at the FRR configuration each router boots with (in `configs/`), and
`links` wires the interfaces together like cables.

Two things to notice in the file:

- The routers use `kind: frr` and the image
  `quay.io/frrouting/frr:containerlab-10.7.1` — the official containerlab
  image from Quay. It is not on Docker Hub.
- The hosts are plain `alpine:3.20` Linux containers. Their addresses and
  default routes are set by `exec` commands in the topology file, so the lab
  needs no further setup after deploy.

## Steps

### 1. Pull the images

```bash
docker pull quay.io/frrouting/frr:containerlab-10.7.1
docker pull docker.io/library/alpine:3.20
```

### 2. Deploy

```bash
containerlab deploy -t labs/02-first-network/topology.clab.yml
```

The first deploy downloads the images if you skipped step 1, then starts five
containers and wires the links. It takes under a minute.

### 3. Inspect

```bash
containerlab inspect -t labs/02-first-network/topology.clab.yml
```

Example output — from the Containerlab documentation; your container IDs,
image digests, and management IPs will differ:

```text
+---+--------------------------+----------------+---------+---------+-----------------+--------------+
| # |           Name           | Container ID   | Image   | Kind    |     State       | IPv4 Address |
+---+--------------------------+----------------+---------+---------+-----------------+--------------+
| 1 | clab-breakingprod-r1     | 3c8262034088   | ...     | frr     | running         | 172.20.20.2  |
| 2 | clab-breakingprod-r2     | 6c1d0b0a6f2e   | ...     | frr     | running         | 172.20.20.3  |
| 3 | clab-breakingprod-r3     | 9a7e33c1d44b   | ...     | frr     | running         | 172.20.20.4  |
| 4 | clab-breakingprod-h1     | 1f0c9d2e7a55   | ...     | linux   | running         | 172.20.20.5  |
| 5 | clab-breakingprod-h2     | 7b2a41f0c9d3   | ...     | linux   | running         | 172.20.20.6  |
+---+--------------------------+----------------+---------+---------+-----------------+--------------+
```

All five nodes should say `running`. The IPv4 addresses are the management
addresses — how you SSH to the routers. Write them down, or get them as JSON
any time with:

```bash
python3 scripts/get-mgmt-ips.py labs/02-first-network/topology.clab.yml
```

### 4. Log in to a router

Containerlab adds the node names to your machine's `/etc/hosts`, so the
routers are reachable by name. The `admin` user lands straight in the
routing CLI (`vtysh`); `root` gets a Linux shell:

```bash
ssh admin@clab-breakingprod-r1
```

The password is `admin`, unless you changed the node's credentials. Your SSH
key works too — Containerlab installs your public key into the nodes at
deploy time.

Once in, look at OSPF:

```text
r1# show ip ospf neighbor
```

You should see two neighbors, one per link, both in state `Full`. If a
neighbor is missing, wait thirty seconds and look again — OSPF takes a
moment to form adjacencies after boot.

### 5. Ping across the network

From `h1`, ping `h2`. The hosts have no SSH server, so reach `h1` with
`docker exec`:

```bash
docker exec -it clab-breakingprod-h1 ping -c 4 10.0.3.10
```

Expected output:

```text
PING 10.0.3.10 (10.0.3.10): 56 data bytes
64 bytes from 10.0.3.10: seq=0 ttl=62 time=0.8 ms
64 bytes from 10.0.3.10: seq=1 ttl=62 time=0.7 ms
64 bytes from 10.0.3.10: seq=2 ttl=62 time=0.6 ms
64 bytes from 10.0.3.10: seq=3 ttl=62 time=0.7 ms

--- 10.0.3.10 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
```

The TTL of 62 tells you the story: the packet started at 64 and crossed two
routers (`r1` and `r3`) to get there. Try a traceroute to see the path:

```bash
docker exec -it clab-breakingprod-h1 traceroute 10.0.3.10
```

### 6. Look at the routes

On any router, check what OSPF learned:

```bash
ssh admin@clab-breakingprod-r1 'vtysh -c "show ip route ospf json"'
```

Every router should know every loopback and every host subnet. If `h1` can
ping `h2`, this is already true — but look anyway, because reading a routing
table is a skill of its own.

### 7. Leave the lab running

Do not destroy the lab when you finish. Labs 03–06 use this same deployment.
When you are done for the day, leave it up; when you come back, deploy again
and you are back where you left it. To tear it down for good:

```bash
containerlab destroy -t labs/02-first-network/topology.clab.yml
```

## Expected output

- `containerlab inspect` shows five nodes, all `running`
- `show ip ospf neighbor` on each router shows two neighbors in state `Full`
- `ping -c 4 10.0.3.10` from `h1` shows `0% packet loss`
- `traceroute` from `h1` to `h2` goes through `10.0.1.1` then `10.0.3.1`

## Check your work

- [ ] All five containers are `running`
- [ ] Each router has two OSPF neighbors, both `Full`
- [ ] `h1` pings `h2` with no loss
- [ ] You can explain why the TTL is 62 and what the traceroute hops are
