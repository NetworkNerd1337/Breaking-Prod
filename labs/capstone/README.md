# Capstone — Add a Router, Touch Nothing by Hand

## Objective

Grow the network from three routers to four, using only automation: an
inventory change, a rendered config, and a script. No typing into a router.

## What you will prove

- The inventory is the source of truth — a network change is a data change
- The template renders a new router's whole config from that data
- The verification script, not your memory, decides whether the network is
  correct

## Prerequisites

- Labs 00–06 done. You have deployed the reference topology, rendered
  configs, pushed them, run Ansible, and reverted a bad change with Git.

## The change

Add `r4` to the network:

```
        r1
       /  \
  10.0.12.0/30  10.0.13.0/30
     /      \
   r2 ------ r3
    | \    / |
    |  \  /  |
  10.0.24.0/30  10.0.34.0/30
    |    \/   |
    +--- r4 ---+
```

- `r4` connects to `r2` (`10.0.24.0/30`) and to `r3` (`10.0.34.0/30`)
- Loopback `4.4.4.4/32`, router-id `4.4.4.4`, OSPF area 0
- `r2` gains `eth3` (`10.0.24.1/30`); `r3` gains `eth4` (`10.0.34.1/30`)

## Steps

### 1. Update the inventory

Open `labs/capstone/inventory-addition.yaml`. It shows exactly what to add:
the `r4` entry for the `routers:` list in `inventory/devices.yaml`, one new
interface and one new network on `r2`, and the same on `r3`. Merge it in by
hand — this is the one manual step, and it is data entry, not device
configuration.

### 2. Render and read the diff

```bash
python3 labs/04-config-as-code/render.py
```

The diff should show exactly four things: a new `r4.conf`, and one new
interface plus one new network on each of `r2` and `r3`. Nothing else. If
the diff shows anything else, your inventory edit is wrong — fix it before
you go further. `render.py` exits non-zero when configs differ; that is
expected here — the diff is the point. It also reports that `r4` has no Lab
02 startup config to compare against, which is expected for a new router.

### 3. Commit the change

```bash
git checkout -b capstone/add-r4
git add inventory/devices.yaml labs/04-config-as-code/rendered/
git commit -m "Add r4 to the lab network"
```

### 4. Redeploy the topology

The capstone topology is a new file, `labs/capstone/topology.clab.yml`, and
it uses the rendered configs as its startup configs — including the new
`r4.conf`. It replaces the Lab 02 deployment (same lab name), so destroy
that first:

```bash
containerlab destroy -t labs/02-first-network/topology.clab.yml
containerlab deploy -t labs/capstone/topology.clab.yml
```

Redeploying is cheap. That is the lesson: the topology is code, and
rebuilding it from code is a normal operation, not an emergency.

### 5. Push the configs

The new deployment boots `r1`–`r3` from the rendered configs, and `r4`
from its new one. Push everything again so the running configs match the
rendered ones, exactly as in Lab 04:

```bash
python3 labs/04-config-as-code/push.py
```

Or use the Lab 05 playbook instead — same result, your choice:

```bash
cd labs/05-ansible
ansible-playbook playbooks/configure.yml
```

### 6. Verify

```bash
python3 labs/capstone/verify.py
```

The script checks every router's OSPF neighbors against what the finished
network should have:

- `r1`: 2 neighbors (`r2`, `r3`)
- `r2`: 3 neighbors (`r1`, `r3`, `r4`)
- `r3`: 3 neighbors (`r1`, `r2`, `r4`)
- `r4`: 2 neighbors (`r2`, `r3`)

All `Full`, or it is not done.

## Checklist

- [ ] The render diff shows only the four expected changes
- [ ] The change is committed on a branch
- [ ] The capstone topology deploys with all six nodes `running`
- [ ] `verify.py` exits 0: every router has the expected neighbors, all `Full`
- [ ] `h1` can still ping `h2` (`docker exec -it clab-breakingprod-h1 ping -c 4 10.0.3.10`)
- [ ] You can explain, without looking, which file you changed to add a router — and why no other file needed changing
