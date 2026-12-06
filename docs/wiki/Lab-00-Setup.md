# Lab 00: Setup

Install everything the later labs need, and prove each piece works before you depend on it.

> **Purpose:** a working toolchain, verified; not assumed.

| Time | Level | You need first |
| --- | --- | --- |
| About 30 minutes | Novice | A Linux machine (or Windows with WSL2), internet access, a user account that can use `sudo` |

## What it teaches

- What the Breaking Prod toolchain is and why each piece is there: Docker runs the routers and hosts as containers; Containerlab turns a YAML file into a running network; Python is the automation language; Git is how changes are tracked.
- How to install Docker, Containerlab, Python 3.11 or later, and Git.
- How to verify an install instead of assuming it worked, and how to make an SSH key, because Containerlab installs your public key into the lab routers and Labs 03 to 05 log in with it.

## Full steps

The complete steps live in the repository: [labs/00-setup/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/00-setup/README.md). The short version: install Docker and confirm `docker run --rm hello-world` prints `Hello from Docker!`; install Containerlab with the official script; confirm Python 3.11+; clone the repo; create a virtual environment and `pip install -r requirements.txt`; then run `bash labs/00-setup/check-env.sh`.

## What success looks like

The check script prints one line per item, then a summary. On a ready machine every line says PASS and it ends with:

```text
10 passed, 0 failed.
Your machine is ready for Lab 01.
```

The exact versions will differ on your machine. What matters is that every line says PASS. A FAIL line tells you what to fix and usually how.

## Common gotchas

- **Docker permission error on `hello-world`.** The group change from install time has not taken effect yet. Log out and back in, then try again.
- **The virtual environment is not active.** Keep it activated whenever you run a lab script. If your shell prompt does not show `(.venv)`, run `source .venv/bin/activate` again.
- **No SSH key.** If `ls ~/.ssh/id_ed25519.pub` finds nothing, make one with `ssh-keygen -t ed25519` before you deploy anything. Labs 03 to 05 log in with it.
- **macOS.** Containerlab runs on Linux; on a Mac you need a Linux VM. The prerequisites table in the repository README lists the supported setups.

**Next:** [Lab 01: Python Basics](Lab-01-Python-Basics)
