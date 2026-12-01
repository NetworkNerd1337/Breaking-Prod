# Roadmap

What comes next after v1. Everything here is **planned, not done** — a public list of what comes next, not a promise of when.

> **Purpose:** see where the project is heading, and where your idea fits.

| Time | Level | You need first |
| --- | --- | --- |
| 5 minutes | Novice | Nothing |

## Next

- **NetBox as source of truth** — replace the YAML inventory with NetBox: devices, IPs, and prefixes live in NetBox, and the labs read from its API instead of a file. Teaches the inventory pattern real teams use.
- **BGP lab** — add eBGP between the lab network and a fourth router acting as an upstream, then automate a prefix advertisement and watch it propagate. Builds directly on the capstone.
- **CI/CD pipeline lab — delivered as [Deploy on Friday](https://github.com/NetworkNerd1337/Deploy-on-Friday)** — the pipeline lab now lives in its own repo: GitHub Actions, Docker, staging and prod, canary deploys and rollbacks around a demo app, instead of a network-config pipeline inside Breaking Prod.

## Later

- **Multi-vendor lab** — add a Nokia SR Linux node to the topology and show what changes (and what does not) when the same automation drives a second vendor.
- **Testing lab** — pytest for network config: write tests that assert the rendered configs contain what the inventory says they should, and run them in CI before anything is pushed.
- **IPv6 lab** — dual-stack the reference topology: OSPFv3, IPv6 addressing on the hosts, and the same automation with a second address family.
- **Telemetry lab** — collect interface counters and OSPF state on a schedule and graph them, so the lab network can be watched as well as changed.

## Suggesting something

If you want a lab that is not listed here, open an issue describing who it is for and what the learner can do afterwards that they could not do before. A lab idea needs a learner outcome, not just a topic.

The full roadmap lives in the repository: [ROADMAP.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/ROADMAP.md).

**Next:** [Maintaining This Wiki](Maintaining-This-Wiki)
