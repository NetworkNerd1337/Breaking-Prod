# Breaking Prod

Network automation, Python and DevOps, learned by breaking a small network and fixing it.

You build one small network on your laptop: three FRR routers running OSPF and two Linux hosts. Then you automate it lab by lab, from Python basics through Netmiko, Jinja2, Ansible and Git CI, until a brand new router goes out and nobody typed a thing by hand. It's written for novice to intermediate folks. Everything runs on real tools, nothing is simulated, and it costs $0.

[![License](https://img.shields.io/badge/license-Apache--2.0-blue?style=flat)](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/LICENSE) [![CI](https://img.shields.io/github/actions/workflow/status/NetworkNerd1337/Breaking-Prod/ci.yml?branch=main&label=CI&style=flat)](https://github.com/NetworkNerd1337/Breaking-Prod/actions)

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

## Pick a path

| If you are… | Start here |
| --- | --- |
| New to Python, or to programming | [Lab 01: Python Basics](Lab-01-Python-Basics) (do [Lab 00: Setup](Lab-00-Setup) first) |
| A network engineer who configures routers by hand | [Lab 02: First Network](Lab-02-First-Network), then [Lab 04: Config as Code](Lab-04-Config-as-Code) |
| Want to understand the design before touching anything | [The Reference Network](The-Reference-Network) |
| Building your own copy of the labs | [Lab 00: Setup](Lab-00-Setup) |
| Looking something up | [Glossary](Glossary) or [Troubleshooting](Troubleshooting) |
| Want the whole journey in order | [Reading Order](Reading-Order) |

## The labs

One network, progressively automated. Every lab after Lab 02 uses the same reference network.

| Lab | What you do | What you learn |
| --- | --- | --- |
| [00: Setup](Lab-00-Setup) | Install Docker, Containerlab, Python; verify your machine | The toolchain, and how to prove it works |
| [01: Python Basics](Lab-01-Python-Basics) | Write Python for networks; build the device inventory | Variables, dicts, loops, functions, YAML |
| [02: First Network](Lab-02-First-Network) | Deploy the reference topology; ping across it | Containerlab, FRR, OSPF basics |
| [03: Netmiko](Lab-03-Netmiko) | Talk to the routers from Python; build a facts report | SSH automation, JSON output, parsing real data |
| [04: Config as Code](Lab-04-Config-as-Code) | Render configs from the inventory with Jinja2; push them | Templates, diffing, safe config changes |
| [05: Ansible](Lab-05-Ansible) | Configure the routers with a playbook; prove idempotency | Ansible, inventory, handlers, repeatable runs |
| [06: Git & CI](Lab-06-Git-and-CI) | Version the configs; break something and revert it | Git workflow, GitHub Actions, safe failure |
| [Capstone](Capstone) | Add a fourth router using only automation | Everything, end to end |

## The reference network

Three FRRouting routers in a triangle, two Linux hosts. This is the network every lab automates.

```mermaid
flowchart LR
    classDef router fill:#1A1A1A,stroke:#4ADE80,stroke-width:2px,color:#E5E5E5
    classDef host fill:#0F2A4A,stroke:#38BDF8,stroke-width:2px,color:#E5E5E5
    classDef you fill:#14532D,stroke:#22C55E,stroke-width:2px,color:#E5E5E5
    YOU[You: your laptop]:::you --> R1[r1, 1.1.1.1]:::router
    R1 --- R2[r2: 2.2.2.2]:::router
    R1 --- R3[r3: 3.3.3.3]:::router
    R2 --- R3
    R1 --- H1[h1: 10.0.1.10]:::host
    R3 --- H2[h2: 10.0.3.10]:::host
```

See [The Reference Network](The-Reference-Network) for the full addressing table and what "healthy" looks like.

## The series

Breaking Prod is the first in a series of hands-on labs, all with the same formula; one thing, progressively built, on your laptop, free:

- [Breaking Prod](https://github.com/NetworkNerd1337/Breaking-Prod): network automation, Python, and DevOps (this repo)
- [Deploy on Friday](https://github.com/NetworkNerd1337/Deploy-on-Friday): CI/CD and DevOps: ship safely, even on a Friday
- [State of Confusion](https://github.com/NetworkNerd1337/State-of-Confusion): Terraform and infrastructure as code, against LocalStack
- [Hallucination Station](https://github.com/NetworkNerd1337/Hallucination-Station): LLM apps: local models, RAG, evals, and prompt-injection defenses
- [Assume Breach](https://github.com/NetworkNerd1337/Assume-Breach): blue-team detection: Wazuh, Atomic Red Team, and Sigma rules
- [CrashLoopBackOff](https://github.com/NetworkNerd1337/CrashLoopBackOff): Kubernetes: break workloads on purpose, and fix them
- [SELECT * FROM Chaos](https://github.com/NetworkNerd1337/Select-Star-From-Chaos): Databases and SQL: Postgres in Docker, from first queries to slow-query fixes and backups
- [Permission Denied](https://github.com/NetworkNerd1337/Permission-Denied): Linux fundamentals: a real Ubuntu VM, permissions, processes, services, networking, and scripting
- [It's Always DNS](https://github.com/NetworkNerd1337/Its-Always-DNS): DNS and networking: BIND, Unbound, zone files, and troubleshooting by layer
- [Blind Spot](https://github.com/NetworkNerd1337/Blind-Spot): Observability: metrics, logs, and traces with Grafana, Prometheus, Loki, and Tempo
- [Merge Conflict](https://github.com/NetworkNerd1337/Merge-Conflict): Git and GitHub operations: branching, rebasing, merge conflicts, hooks, and disaster recovery
- [Works On My Machine](https://github.com/NetworkNerd1337/Works-On-My-Machine): Self-hosting with Docker: Caddy, a notes app on Postgres, and Uptime Kuma

## Free, and not for sale

This project exists because the knowledge to run a network should not be locked behind a paywall or a certification. Nothing here is sold. If it helps you, the best way to pay it back is to share it with someone who needs it, or to open an issue when something is wrong.

## Where this wiki comes from

These pages live in the repository under `docs/wiki/`, and a workflow (`.github/workflows/wiki.yml`) publishes them here on every push to `main`. That means edits made in the wiki editor are overwritten. To fix a page, edit the file in `docs/wiki/` and open a pull request. See [Maintaining This Wiki](Maintaining-This-Wiki).

**Next:** [The Reference Network](The-Reference-Network)
