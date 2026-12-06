# Lab 04: Config as Code

Stop typing configuration into routers. Render it from the inventory with a template, check the difference before you push, and push it with a script.

Novice to intermediate, 1 to 2 hours. Finish Labs 01 to 03 first, so the topology is deployed and you've talked to the routers with Netmiko. After this, a config change is one edit, one diff and one command, and you see the diff before you touch a router.

## What it teaches

- Jinja2 templates: one template, one config per router. `{{ router.name }}` is a value from the inventory; `{% for %}` repeats a block once per interface or network. Change the inventory, re-render, and every router's config changes with it.
- Diffing desired config against running config before you change anything.
- Pushing a config with Netmiko and verifying the network afterwards.

## Walkthrough

The complete steps live in the repository: [labs/04-config-as-code/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/04-config-as-code/README.md). The short version: run `render.py` and confirm the rendered configs match the startup configs; change one thing in `inventory/devices.yaml` and read the diff; run `push.py` to apply it; then undo the change the same way.

## What success looks like

- `render.py` exits 0 and writes three files to `rendered/`, and before you change anything they match the startup configs exactly.
- After your inventory change, the diff shows only that change.
- `push.py` reports each router as `no change needed` or `pushed and saved`, with all OSPF neighbors `Full` afterwards.
- After reverting the inventory change and pushing again, the network is back to its original state.

## Snags

- **The first render shows a diff.** The template was written to reproduce the startup configs exactly, so the diff should be empty. If it is not, the template and the startup configs disagree, read the diff before going further.
- **The change does not survive a redeploy.** `push.py` applies the config to the running router; persist it with `containerlab save -t labs/02-first-network/topology.clab.yml` so the next deploy keeps it.
- **Before and after.** Before this lab, a config change meant logging into three routers and typing the same thing three times, hoping you typed it the same way each time. After it, a config change means editing one file, reading one diff, and running one command, and the diff is the same on every router.

**Next:** [Lab 05: Ansible](Lab-05-Ansible)
