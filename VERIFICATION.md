# Verification notes

What was checked before this repo was built, how it was checked, and what could
not be tested here. Read this before trusting any lab step that touches a live
device.

## Checked and confirmed

### Netmiko has no FRR device type

- **How:** installed Netmiko 4.8.0 in a clean virtual environment and listed every
  key in `netmiko.ssh_dispatcher` (416 device types). No key contains `frr`.
- **Result:** Labs 03 and 04 do **not** use a Netmiko FRR driver, because none
  exists. They use the `linux` device type, SSH as `root` (a normal Linux
  shell), and run `vtysh -c '...'` for every FRR command. This is the design
  the labs teach, and the READMEs say so.
- **Why it works:** the Containerlab FRR image ships an OpenSSH server.
  Containerlab installs the host's SSH public keys for both users: `admin`
  (login shell is `vtysh`, the routing CLI) and `root` (a Linux shell).

### Containerlab has a native `frr` kind

- **How:** read the kind documentation at `docs.containerlab.dev/manual/kinds/frr/`
  (checked 2026-11-30).
- **Result:** nodes use `kind: frr`, `image: quay.io/frrouting/frr:containerlab-10.7.1`,
  `startup-config:` to supply the FRR configuration file, and a `daemons:` list
  (here: `ospfd`, `bfdd`) to choose which routing daemons run. Data interfaces
  are `eth1`, `eth2`, …; `eth0` is the management interface. `containerlab save`
  writes the running configuration back to the lab directory.

### The FRR image lives on Quay, not Docker Hub

- **How:** queried the Quay API for the `frrouting/frr` repository tag list.
- **Result:** the tag `containerlab-10.7.1` exists at
  `quay.io/frrouting/frr:containerlab-10.7.1`. The official containerlab image
  is published on Quay. It is **not** on Docker Hub — do not look for it there.
  It requires FRR 10.7.1 or later; older releases have no containerlab image.

### FRR speaks JSON

- **How:** read the FRR documentation (`doc/user/ospfd.rst`, stable/10.0) and
  the FRR source (`tools/frr-reload.py`).
- **Result:** `show ip ospf neighbor json`, `show ip ospf interface json`,
  `show ip route json`, and `show ip ospf json` are documented commands, and
  `vtysh -c 'show ip ospf neighbor json'` is the documented way to run one
  non-interactively. `vtysh -f <file>` executes CLI commands from a file, which
  is how Lab 04 applies a rendered configuration. FRR also ships
  `frr-reload.py`, which diffs a config file against the running config — the
  labs use the simpler `vtysh -f` path and name `frr-reload.py` as the next step.

### Ansible targets have no Python, so Lab 05 uses `raw`

- **How:** read the FRR containerlab image Dockerfile
  (`docker/containerlab/Dockerfile` in the FRRouting repository). It is built
  on Alpine and adds only `openssh` — no Python.
- **Result:** Ansible's normal modules (`command`, `copy`, `template` run
  against a host) cannot work on the routers, because they need Python on the
  target. Lab 05 uses `ansible.builtin.raw` for everything that runs on a
  router, and runs `ansible.builtin.template` delegated to `localhost`
  (the control node, which does have Python) for rendering.
- **Also checked:** `ansible-doc -l` after installing ansible-core 2.21.7
  lists no FRR modules, and the `community.network` collection could not be
  installed in this environment (the Galaxy download failed with an
  `IncompleteRead`). No lab depends on any Ansible collection.

### Install and inspect commands

- **How:** Containerlab documentation and the `inspect` command reference.
- **Result:** install with `bash -c "$(curl -sL https://get.containerlab.dev)"`;
  verify with `containerlab version`. `containerlab inspect -t <topology>
  --format json` returns a `containers` list with `name` and `ipv4_address`
  per node, which is what `scripts/get-mgmt-ips.py` parses. Containerlab also
  adds node names such as `clab-breakingprod-r1` to the host's `/etc/hosts`,
  so the labs address routers by name and fall back to the management IP.

## Could NOT be tested here

- **Deploying the topology.** This machine has no Docker daemon, so
  `containerlab deploy` was never run. The topology file, the FRR startup
  configs, and every command in the lab READMEs are written from the verified
  documentation above, not from a live run. Any command output shown in a lab
  README is labelled as an example from documentation, not a live run.
- **Live SSH, Netmiko, and Ansible runs.** No container was ever up, so no
  script in this repo has executed against a real router. Every script was
  compile-checked (`python3 -m py_compile`) and every YAML file was
  parse-checked, but the first live run is the learner's — Lab 03 says so
  plainly, and each lab's "Check your work" section tells you what a
  successful run looks like.
- **Exact FRR JSON field names.** The JSON commands are documented, but the
  exact field names inside the JSON were not observed from a live router. The
  parsing code in Labs 03 and 05 is written defensively (it walks the structure
  and looks for `state` / neighbor fields rather than assuming an exact schema)
  so minor differences do not break it.
- **The `daemons:` key spelling.** The current FRR kind documentation shows
  `daemons:` as the kind-specific key. The Containerlab 0.80 release notes
  mention `extras.frr.daemons` as the spelling for the same setting. If
  `containerlab deploy` rejects one spelling, use the other — the effect is
  the same.
