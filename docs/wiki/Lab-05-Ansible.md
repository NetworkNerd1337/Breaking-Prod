# Lab 05 — Ansible

Configure the routers with an Ansible playbook, then run it twice and prove the second run changes nothing.

> **Purpose:** a playbook you can run at 3 a.m. without fear — because the second run proves the first one was safe.

| Time | Level | You need first |
| --- | --- | --- |
| 1–2 hours | Intermediate | Lab 02 done (topology deployed); Lab 04 done (you understand the template and the rendered configs); Ansible installed (`pip install -r requirements.txt` in Lab 00). |

## What it teaches

- Ansible inventory, playbooks, and tasks.
- Why the routers need `raw` instead of the usual modules: Ansible's `command`, `copy`, and `template` modules need Python on the target machine, and the lab routers are Alpine containers with only an SSH server added — there is no Python on them. So every task that runs on a router uses `ansible.builtin.raw`, and template rendering happens on the control node (`delegate_to: localhost`), where Python does exist.
- Idempotency: the property that makes automation safe to re-run. A playbook you can run twice is a playbook you can put in a pipeline.

## Full steps

The complete steps live in the repository: [labs/05-ansible/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/05-ansible/README.md). The short version: read `inventory.ini` (the routers are addressed by their Containerlab names; the rich data still comes from the shared `inventory/devices.yaml`, so there is still one source of truth), gather facts with `playbooks/facts.yml`, configure with `playbooks/configure.yml`, then prove idempotency — change something, run it, run it again unchanged.

## What success looks like

- `facts.yml` writes 9 files to `outputs/` (3 commands × 3 routers) and reports 2 Full adjacencies per router.
- After an inventory change, `configure.yml` changes only the affected router.
- A second, unchanged run reports `changed=0` on all three routers — `ok=7 changed=0 unreachable=0 failed=0` in the recap.
- You can explain why `raw` is used here and what would break if the playbook used `command` instead.

## Common gotchas

- **Using `command` or `copy` against a router.** They need Python on the target, and the routers have none. Use `raw` for everything on the router and delegate rendering to `localhost`.
- **Duplicating the inventory.** The playbooks load the shared `inventory/devices.yaml` with `vars_files` — do not copy interface and OSPF data into `inventory.ini`.
- **A name does not resolve.** If a Containerlab name like `clab-breakingprod-r1` does not resolve, replace it with the management IP from `containerlab inspect`.
- **Forgetting to revert.** Revert your inventory change when you are done, and run once more to put the network back.

**Next:** [Lab 06 — Git & CI](Lab-06-Git-and-CI)
