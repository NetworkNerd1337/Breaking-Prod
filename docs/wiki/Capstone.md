# Capstone

Grow the network from three routers to four, using only automation: an inventory change, a rendered config, and a script. No typing into a router.

> **Purpose:** prove the whole spine — the inventory is the source of truth, and a network change is a data change.

| Time | Level | You need first |
| --- | --- | --- |
| 1–2 hours | Intermediate | Labs 00–06 done. You have deployed the reference topology, rendered configs, pushed them, run Ansible, and reverted a bad change with Git. |

## What it proves

- The inventory is the source of truth — a network change is a data change.
- The template renders a new router's whole config from that data.
- The verification script, not your memory, decides whether the network is correct.

## The change

Add `r4` to the network: it connects to `r2` (`10.0.24.0/30`) and to `r3` (`10.0.34.0/30`), loopback `4.4.4.4/32`, router-id `4.4.4.4`, OSPF area 0. `r2` gains `eth3` (`10.0.24.1/30`); `r3` gains `eth4` (`10.0.34.1/30`).

## Full steps

The complete steps live in the repository: [labs/capstone/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/capstone/README.md). The short version: merge `labs/capstone/inventory-addition.yaml` into `inventory/devices.yaml`, render and read the diff, commit on a branch, destroy the Lab 02 deployment and deploy `labs/capstone/topology.clab.yml`, push the configs, then run `python3 labs/capstone/verify.py`.

## What success looks like

- The render diff shows only the four expected changes: a new `r4.conf`, and one new interface plus one new network on each of `r2` and `r3`.
- The capstone topology deploys with all six nodes `running`.
- `verify.py` exits 0: `r1` has 2 neighbors (`r2`, `r3`); `r2` has 3 (`r1`, `r3`, `r4`); `r3` has 3 (`r1`, `r2`, `r4`); `r4` has 2 (`r2`, `r3`). All `Full`.
- `h1` can still ping `h2`.
- You can explain, without looking, which file you changed to add a router — and why no other file needed changing.

## Common gotchas

- **The render diff shows more than four changes.** Your inventory edit is wrong — fix it before you go further.
- **`render.py` exits non-zero.** That is expected here — the diff is the point. It also reports that `r4` has no Lab 02 startup config to compare against, which is expected for a new router.
- **Deploying without destroying first.** The capstone topology replaces the Lab 02 deployment (same lab name), so destroy that first.
- **Redeploying feels wrong.** It is not. The topology is code, and rebuilding it from code is a normal operation, not an emergency. Redeploying is cheap — that is the lesson.

**Next:** [Roadmap](Roadmap)
