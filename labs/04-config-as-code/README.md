# Lab 04 — Config as Code

## Objective

Stop typing configuration into routers. Render it from the inventory with a
template, check the difference before you push, and push it with a script.

## What you will learn

- Jinja2 templates: one template, one config per router
- Diffing desired config against running config before you change anything
- Pushing a config with Netmiko and verifying the network afterwards

## Prerequisites

- Lab 02 done: the topology is deployed
- Lab 03 done: you have talked to the routers with Netmiko
- Lab 01 done: you know what is in `inventory/devices.yaml`

## The idea

The inventory is the source of truth. The template in `templates/frr.conf.j2`
says what a router config looks like. `render.py` combines the two and
writes one config file per router into `rendered/`. Nothing is typed into a
router by hand.

Read the template before you run anything:

```jinja
frr defaults traditional
hostname {{ router.name }}
log stdout
!
{% for iface in router.interfaces %}
interface {{ iface.name }}
 description {{ iface.description }}
 ip address {{ iface.address }}
!
{% endfor %}
interface lo
 ip address {{ router.loopback }}
!
router ospf
 ospf router-id {{ router.router_id }}
{% for network in router.ospf_networks %}
 network {{ network }} area 0
{% endfor %}
!
```

`{{ router.name }}` is a value from the inventory. `{% for %}` repeats a
block once per interface or network. Change the inventory, re-render, and
every router's config changes with it.

## Steps

### 1. Render the configs

```bash
python3 labs/04-config-as-code/render.py
```

Expected output:

```text
r1: rendered config matches startup config.
r2: rendered config matches startup config.
r3: rendered config matches startup config.

Rendered 3 configs to labs/04-config-as-code/rendered
All rendered configs match the startup configs.
```

The render step also diffs each rendered file against the startup config in
`labs/02-first-network/configs/`. The template was written to reproduce those
configs exactly, so the diff is empty. If it is not empty, the template and
the startup configs disagree — read the diff before going further.

### 2. Make a change in the inventory

This is the moment config-as-code earns its keep. Change one thing in
`inventory/devices.yaml` — for example, add a description to `r1`'s `eth1`,
or change a router-id — then re-render and look at the diff:

```bash
python3 labs/04-config-as-code/render.py
```

The script prints the diff between the rendered config and the startup
config. Read it. That diff is the entire change you are about to make to the
network, and you have seen it before touching a router.

### 3. Push the change

```bash
python3 labs/04-config-as-code/push.py
```

For each router, the script:

1. Fetches the running config and diffs it against the rendered file. If
   they match, it does nothing and says so.
2. If they differ, it prints the diff, uploads the rendered file to the
   router, and applies it with `vtysh -f`.
3. Verifies OSPF afterwards — every neighbor must be `Full`.
4. Saves the running config with `write memory`.

Then persist the change so the next deploy keeps it:

```bash
containerlab save -t labs/02-first-network/topology.clab.yml
```

### 4. Undo the change

Revert your inventory edit, re-render, and push again. The diff now shows
the change being removed, and the network returns to where it was. That
round trip — change, push, verify, revert — is the whole workflow, and it is
what Lab 06 turns into a Git habit.

## Before and after

Before this lab, a config change meant logging into three routers and typing
the same thing three times, hoping you typed it the same way each time.
After it, a config change means editing one file, reading one diff, and
running one command — and the diff is the same on every router.

## Expected output

- `render.py` exits 0 and writes three files to `rendered/`
- After your inventory change, `render.py` prints a diff showing only that
  change
- `push.py` reports each router as `no change needed` or `pushed and saved`,
  with all OSPF neighbors `Full` afterwards

## Check your work

- [ ] Rendered configs match the startup configs before you change anything
- [ ] After an inventory change, the diff shows only that change
- [ ] After pushing, every router's OSPF neighbors are `Full`
- [ ] After reverting the inventory change and pushing again, the network is
      back to its original state
