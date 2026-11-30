# Lab 00 — Setup

## Objective

Install everything the later labs need, and prove each piece works before you
depend on it.

## What you will learn

- What the Breaking Prod toolchain is and why each piece is there
- How to install Docker, Containerlab, Python, and Git
- How to verify an install instead of assuming it worked

## Prerequisites

- A Linux machine (or Windows with WSL2) with internet access
- A user account that can use `sudo`
- About 30 minutes

## Steps

### 1. Install Docker

Docker runs the routers and hosts as containers. Follow the official Docker
install for your distribution, or use Docker's convenience script on Ubuntu
and Debian:

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
newgrp docker
```

Verify it:

```bash
docker run --rm hello-world
```

You should see `Hello from Docker!`. If you see a permission error, log out
and back in so the group change takes effect, then try again.

### 2. Install Containerlab

Containerlab turns a YAML file into a running network. Install it with the
official script:

```bash
bash -c "$(curl -sL https://get.containerlab.dev)"
containerlab version
```

### 3. Install Python 3.11 or later

Most distributions already have it:

```bash
python3 --version
```

You need 3.11 or later. If yours is older, install a newer Python from your
distribution's packages or from [python.org](https://www.python.org/downloads/).

### 4. Install Git

```bash
git --version
```

Install it from your distribution's packages if it is missing
(`sudo apt install git` on Ubuntu/Debian).

### 5. Make an SSH key

Containerlab installs your public SSH key into the lab routers, which is how
Labs 03–05 log in without a password. If you already have a key, skip this:

```bash
ls ~/.ssh/id_ed25519.pub
```

If that file does not exist:

```bash
ssh-keygen -t ed25519 -C "breaking-prod-lab"
```

Accept the defaults. A passphrase is fine — your SSH agent will handle it —
but for the labs, an empty passphrase is simpler.

### 6. Clone this repository and install the Python packages

```bash
git clone https://github.com/NetworkNerd1337/Breaking-Prod.git
cd Breaking-Prod
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Keep the virtual environment activated whenever you run a lab script. If your
shell prompt does not show `(.venv)`, run `source .venv/bin/activate` again.

### 7. Run the environment check

```bash
bash labs/00-setup/check-env.sh
```

## Expected output

The check script prints one line per item, then a summary. On a ready machine
it looks like this:

```text
[PASS] docker is installed (Docker version 28.x)
[PASS] docker daemon is running
[PASS] containerlab is installed (version 0.80.x)
[PASS] python3 is 3.12 (need 3.11+)
[PASS] git is installed
[PASS] SSH public key found (~/.ssh/id_ed25519.pub)
[PASS] netmiko is importable
[PASS] jinja2 is importable
[PASS] yaml (PyYAML) is importable
[PASS] ansible is importable

10 passed, 0 failed.
Your machine is ready for Lab 01.
```

The exact versions will differ on your machine. What matters is that every
line says PASS. A FAIL line tells you what to fix and usually how.

## Check your work

- [ ] `docker run --rm hello-world` prints `Hello from Docker!`
- [ ] `containerlab version` prints a version number
- [ ] `python3 --version` prints 3.11 or later
- [ ] `ls ~/.ssh/id_ed25519.pub` (or `id_rsa.pub`) finds a public key
- [ ] `bash labs/00-setup/check-env.sh` ends with `0 failed`
