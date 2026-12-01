# Contents

Every page in this wiki, grouped by theme.

> **Purpose:** find the page you need without guessing where it lives.

| | Time | Level | You need first |
| --- | --- | --- | --- |
| This page | 2 minutes | — | Nothing |

## Start here

- [Home](Home) — what Breaking Prod is, who it is for, and where to start.
- [Reading Order](Reading-Order) — the core path from zero to the capstone, with a checkpoint at each step.
- [Contents](Contents) — this page.

## The labs

One network, progressively automated. Each page explains why the lab exists, what it teaches, and what success looks like; the full steps live in the repository.

- [Lab 00 — Setup](Lab-00-Setup) — install Docker, Containerlab, Python, and Git, and prove each one works.
- [Lab 01 — Python Basics](Lab-01-Python-Basics) — the Python a network engineer uses, and the device inventory every later lab reads.
- [Lab 02 — First Network](Lab-02-First-Network) — deploy the reference topology and prove it works by passing traffic across it.
- [Lab 03 — Netmiko](Lab-03-Netmiko) — talk to the routers from Python and build a facts report for the whole network.
- [Lab 04 — Config as Code](Lab-04-Config-as-Code) — render configs from the inventory with a template, read the diff, then push.
- [Lab 05 — Ansible](Lab-05-Ansible) — configure the routers with a playbook and prove the second run changes nothing.
- [Lab 06 — Git & CI](Lab-06-Git-and-CI) — version the configs, break something on purpose, and revert it with Git.
- [Capstone](Capstone) — add a fourth router using only automation.

## Reference

- [The Reference Network](The-Reference-Network) — the topology in full: diagram, addressing table, what each node runs, and what "healthy" looks like.
- [Glossary](Glossary) — FRR, OSPF, Containerlab, Netmiko, Jinja2, Ansible, idempotency, and the rest, in plain language.
- [Troubleshooting](Troubleshooting) — real failure modes, likely causes, and what to try.

## Project

- [Contributing](Contributing) — how to fix a page or a lab.
- [Roadmap](Roadmap) — what comes next after v1.
- [Maintaining This Wiki](Maintaining-This-Wiki) — how this wiki is published, its style, and how to add a page.

**Next:** [Reading Order](Reading-Order)
