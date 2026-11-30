# Lab 05 — Ansible

## Objective

Configure the routers with an Ansible playbook, then run it twice and prove
the second run changes nothing.

## What you will learn

- Ansible inventory, playbooks, and tasks
- Why the routers need `raw` instead of the usual modules
- Idempotency: the property that makes automation safe to re-run

## Prerequisites

- Lab 02 done: the topology is deployed
- Lab 04 done: you understand the template and the rendered configs
- Ansible installed (`pip install -r requirements.txt` in Lab 00)

## Why `raw`?

Ansible's usual modules — `command`, `copy`, `template` run against a
host — need Python on the target machine. The lab routers are Alpine
containers with only an SSH server added; there is no Python on them
(verified from the image Dockerfile — see `VERIFICATION.md` at the
repository root). So every task that runs on a router in this lab uses
`ansible.builtin.raw`, which sends a command over SSH and needs nothing on
the target but a shell. Template rendering happens on the control node
(`delegate_to: localhost`), where Python does exist.

This is not a limitation to work around — it is the lesson. Automation
tools assume things about their targets. Part of the job is finding out
what is actually true about yours.

## Steps

### 1. Read the inventory

Open `inventory.ini`. The routers are addressed by their Containerlab names
(`clab-breakingprod-r1` and so on), which Containerlab adds to your
machine's `/etc/hosts` at deploy time. If a name does not resolve, replace
it with the management IP from `containerlab inspect`.

The rich data — interfaces, addresses, OSPF networks — is not duplicated
here. The playbooks load it from the shared `inventory/devices.yaml` with
`vars_files`, so there is still one source of truth.

### 2. Gather facts

```bash
cd labs/05-ansible
ansible-playbook playbooks/facts.yml
```

This is the Ansible version of Lab 03: it runs the same three `vtysh`
JSON commands on each router and saves the output to `outputs/`, one file
per router per command. The summary line per router should read `2 Full
OSPF adjacencies`.

### 3. Configure the routers

```bash
ansible-playbook playbooks/configure.yml
```

Per router, the playbook:

1. Renders the config from `templates/frr.conf.j2` on the control node.
2. Copies it to the router.
3. Compares it with the running config. If they match, it does nothing. If
   they differ, it applies the config with `vtysh -f` and saves it with
   `write memory`.
4. Verifies OSPF neighbors are `Full`.

On a lab that already matches the inventory, the first run should report
no changes on the apply step.

### 4. Prove idempotency

Change something in `inventory/devices.yaml` — for example, the description
on `r1`'s `eth1` — and run the playbook. The apply step should report
`changed` on `r1` only. Then run it again, without changing anything:

```bash
ansible-playbook playbooks/configure.yml
ansible-playbook playbooks/configure.yml
```

Example output of the second run — from the playbook's shape; your
playbook names and task counts will match, your hostnames will be the same:

```text
PLAY RECAP *********************************************************************
r1    : ok=7    changed=0    unreachable=0    failed=0
r2    : ok=7    changed=0    unreachable=0    failed=0
r3    : ok=7    changed=0    unreachable=0    failed=0
```

`changed=0` on every router is the whole point. A playbook you can run
twice is a playbook you can run at 3 a.m. without fear, and a playbook you
can put in a pipeline. Revert your inventory change when you are done, and
run once more to put the network back.

## Expected output

- `facts.yml` writes 9 files to `outputs/` (3 commands × 3 routers) and
  reports 2 Full adjacencies per router
- `configure.yml` reports `changed=0` on every router on a second,
  unchanged run

## Check your work

- [ ] `facts.yml` runs clean and the outputs parse as JSON
- [ ] After an inventory change, `configure.yml` changes only the affected
      router
- [ ] A second, unchanged run reports `changed=0` on all three routers
- [ ] You can explain why `raw` is used here and what would break if the
      playbook used `command` instead
