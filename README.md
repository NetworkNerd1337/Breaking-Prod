# Breaking Prod

Network automation, Python and DevOps, learned by breaking a small network and fixing it.

You build one small network on your laptop: three FRR routers running OSPF and two Linux hosts. Then you automate it lab by lab, from Python basics through Netmiko, Jinja2, Ansible and Git CI, until a brand new router goes out and nobody typed a thing by hand. It's written for novice to intermediate folks. Everything runs on real tools, nothing is simulated, and it costs $0.

## The series

This is one of six labs in the [Cloud Ops Series](https://ryanthomashuff.com/learning-labs/cloud-ops/). Same formula every time: one thing, built up lab by lab, on your laptop, for $0. Pick one, start at Lab 00, and go in order.

1. **Breaking Prod** (this repo): network automation with Python, Netmiko and Ansible
2. [Deploy on Friday](https://github.com/NetworkNerd1337/Deploy-on-Friday): CI/CD, shipping a Flask app through a real pipeline
3. [State of Confusion](https://github.com/NetworkNerd1337/State-of-Confusion): Terraform and infrastructure as code, against LocalStack
4. [Hallucination Station](https://github.com/NetworkNerd1337/Hallucination-Station): LLM apps on local models (RAG, evals, prompt injection)
5. [Assume Breach](https://github.com/NetworkNerd1337/Assume-Breach): blue-team detection with Wazuh, Atomic Red Team and Sigma
6. [CrashLoopBackOff](https://github.com/NetworkNerd1337/CrashLoopBackOff): Kubernetes, broken on purpose

The [Infrastructure Fundamentals Series](https://ryanthomashuff.com/learning-labs/infrastructure-fundamentals/) is the other set of labs I put together:

- **[SELECT * FROM Chaos](https://github.com/NetworkNerd1337/Select-Star-From-Chaos)**: databases and SQL, with Postgres in Docker
- **[Permission Denied](https://github.com/NetworkNerd1337/Permission-Denied)**: Linux fundamentals on a real Ubuntu VM
- **[It's Always DNS](https://github.com/NetworkNerd1337/Its-Always-DNS)**: DNS and networking with BIND and Unbound
- **[Blind Spot](https://github.com/NetworkNerd1337/Blind-Spot)**: observability with Grafana, Prometheus, Loki and Tempo
- **[Merge Conflict](https://github.com/NetworkNerd1337/Merge-Conflict)**: Git and GitHub operations
- **[Works On My Machine](https://github.com/NetworkNerd1337/Works-On-My-Machine)**: self-hosting with Docker

## Who this is for

- Network engineers who configure devices by hand and want to stop.
- Anyone who knows a little Python (or none at all. Lab 01 starts from zero) and wants to point it at a network.
- Anyone curious about DevOps who would rather learn it on routers than on a slide deck.

You do not need a homelab, a cloud account, or any hardware. You need a laptop.

## How it fits together

There is one reference network, and every lab after Lab 02 uses it:

- **3 routers** (`r1`, `r2`, `r3`) in a triangle, running FRRouting (FRR) with OSPF
- **2 Linux hosts** (`h1`, `h2`), one hanging off `r1`, one off `r3`

The labs follow one spine; the same network, progressively automated:

| Lab | What you do | What you learn |
| --- | ----------- | -------------- |
| [00: Setup](labs/00-setup/README.md) | Install Docker, Containerlab, Python; verify your machine | The toolchain, and how to prove it works |
| [01: Python Basics](labs/01-python-basics/README.md) | Write Python for networks; build the device inventory | Variables, dicts, loops, functions, YAML |
| [02: First Network](labs/02-first-network/README.md) | Deploy the reference topology; ping across it | Containerlab, FRR, OSPF basics |
| [03: Netmiko](labs/03-netmiko/README.md) | Talk to the routers from Python; build a facts report | SSH automation, JSON output, parsing real data |
| [04: Config as Code](labs/04-config-as-code/README.md) | Render configs from the inventory with Jinja2; push them | Templates, diffing, safe config changes |
| [05: Ansible](labs/05-ansible/README.md) | Configure the routers with a playbook; prove idempotency | Ansible, inventory, handlers, repeatable runs |
| [06: Git & CI](labs/06-git-ci/README.md) | Version the configs; break something and revert it | Git workflow, GitHub Actions, safe failure |
| [Capstone](labs/capstone/README.md) | Add a fourth router using only automation | Everything, end to end |

Each lab is self-contained: its own README, its own files, and a "Check your work" section so you know when you are done.

## Prerequisites

| Tool | Version | Notes |
| --- | --- | --- |
| Linux (or WSL2 on Windows) | Ubuntu 22.04+ / Debian 12+ recommended | Containerlab runs on Linux; macOS needs a Linux VM |
| Docker Engine | 24+ | `docker run hello-world` must work |
| Containerlab | 0.80+ | `bash -c "$(curl -sL https://get.containerlab.dev)"` |
| Python | 3.11+ | `python3 --version` |
| Git | any recent | For Lab 06 |

Lab 00 walks through all of this and includes a script that checks each item and tells you what is missing.

Install the Python packages once:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Cost: $0

Everything here is free software on your own machine. FRR is free. Containerlab is free. The images are free. There is no cloud bill, no license server, no trial that expires. The reading and the exercises are free and always will be.

## How to start

```bash
git clone https://github.com/NetworkNerd1337/Breaking-Prod.git
cd Breaking-Prod
```

Then open [Lab 00: Setup](labs/00-setup/README.md) and go in order. The labs build on each other; skipping ahead works, but you will miss the part where the pieces connect.

## Free, and not for sale

This project exists because the knowledge to run a network should not be locked behind a paywall or a certification. Nothing here is sold. If it helps you, the best way to pay it back is to share it with someone who needs it, or to open an issue when something is wrong, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

Found a mistake, a command that failed, or a confusing explanation? Open an issue; that is how the labs get better. See [CONTRIBUTING.md](CONTRIBUTING.md) for how. Never paste credentials, tokens, or real IP addresses or hostnames into an issue.

## License

Apache License 2.0, see [LICENSE](LICENSE).

Copyright 2026 Ryan Thomas Huff.
