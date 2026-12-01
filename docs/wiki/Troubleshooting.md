# Troubleshooting

Real failure modes from these labs: the symptom, the likely cause, and what to try. If a failure is not listed here, open an issue — see [Contributing](Contributing).

> **Purpose:** get unstuck without guessing.

| Time | Level | You need first |
| --- | --- | --- |
| As needed | Novice | The lab you are stuck on |

## Docker and Containerlab

### `docker run hello-world` gives a permission error

**Likely cause:** the Docker group change from install time has not taken effect yet.
**Try:** log out and back in, then try again. (Lab 00)

### `check-env.sh` reports FAIL on the Docker daemon

**Likely cause:** Docker is installed but the daemon is not running.
**Try:** start the Docker service for your distribution, then run `bash labs/00-setup/check-env.sh` again. (Lab 00)

### `containerlab: command not found`

**Likely cause:** Containerlab is not installed.
**Try:** install it with the official script — `bash -c "$(curl -sL https://get.containerlab.dev)"` — then `containerlab version` to confirm. (Lab 00)

### Pulling the FRR image fails or the image is not found

**Likely cause:** you are looking on Docker Hub. The official containerlab image is published on Quay, not Docker Hub.
**Try:** `docker pull quay.io/frrouting/frr:containerlab-10.7.1`. It requires FRR 10.7.1 or later; older releases have no containerlab image. (Lab 02)

### `containerlab deploy` rejects the topology file

**Likely cause:** the `daemons:` key spelling. The current FRR kind documentation shows `daemons:`; the Containerlab 0.80 release notes mention `extras.frr.daemons` for the same setting.
**Try:** use the other spelling — the effect is the same. (Lab 02)

## SSH and the routers

### SSH to a router asks for a password or refuses your key

**Likely cause:** your SSH public key was not installed into the nodes — either you had no key at deploy time, or you created one afterwards.
**Try:** create a key with `ssh-keygen -t ed25519` if you have none, then redeploy so Containerlab installs it. In the meantime, the `admin` user works with password `admin`. (Lab 00, Lab 02)

### Netmiko reports no device type `frr`

**Likely cause:** there is no FRR device type — Netmiko 4.8.0 ships 416 device types and none of them is FRR.
**Try:** use the `linux` device type, SSH as `root`, and run `vtysh -c '…'` for every FRR command. The `admin` user is for interactive use; automation uses `root`. (Lab 03)

### An OSPF neighbor is missing or not `Full`

**Likely cause:** OSPF is still forming, or the link is down.
**Try:** wait thirty seconds after boot and look again — adjacencies take a moment to form. If it is still missing, check the interface is up on both ends. (Lab 02)

### You cannot SSH to a host

**Likely cause:** nothing is wrong — the hosts have no SSH server.
**Try:** reach `h1` with `docker exec -it clab-breakingprod-h1`, not SSH. (Lab 02)

## Scripts and automation

### A lab script fails with `ModuleNotFoundError`

**Likely cause:** the virtual environment is not activated, or the packages were never installed.
**Try:** `source .venv/bin/activate`, then `pip install -r requirements.txt`. Keep the environment activated whenever you run a lab script. (Lab 00)

### The facts report looks wrong

**Likely cause:** the report is built from parsed JSON — the parsing, not the network, may be off.
**Try:** start with the raw JSON in `labs/03-netmiko/outputs/`. It is the source of truth; if the report ever looks wrong, look there, not in the script. (Lab 03)

### An Ansible task fails because Python is missing on the router

**Likely cause:** the task uses a module that needs Python on the target — the routers are Alpine containers with only an SSH server, so there is no Python on them.
**Try:** use `ansible.builtin.raw` for everything that runs on a router, and delegate template rendering to `localhost`, where Python exists. (Lab 05)

### `h1` cannot ping `h2`

**Likely cause:** OSPF has not converged, or a host address or gateway is wrong.
**Try:** check `show ip ospf neighbor` on every router — each should show two neighbors, both `Full` — then check the host addresses and gateways against [The Reference Network](The-Reference-Network). (Lab 02)

**Next:** [Contributing](Contributing)
