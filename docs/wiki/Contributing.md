# Contributing

Thanks for helping make the labs — and these pages — better. The fastest contribution is a good issue. You do not need to write code to be useful here.

> **Purpose:** fix a page or a lab without breaking the thing you are fixing.

| Time | Level | You need first |
| --- | --- | --- |
| As needed | Novice | A GitHub account |

## Reporting a mistake

Something wrong, a command that failed, a confusing explanation, or a topic you wish was here? Open an issue on GitHub and include:

1. Which lab and which step (for example, "Lab 03, step 4").
2. The exact command you ran and the exact error you got — copy and paste, do not paraphrase.
3. Your environment: OS, Docker version (`docker --version`), Containerlab version (`containerlab version`), Python version (`python3 --version`).

Before opening an issue, check that the lab is deployed (`containerlab inspect -t labs/02-first-network/topology.clab.yml`) and that you are in the project virtual environment, if the lab uses one.

## What never to put in an issue

Never paste credentials, tokens, private keys, account names, real public IP addresses, or real hostnames. The labs use only lab addresses (`10.0.0.0/8`, `172.20.20.0/24`) — keep it that way. Security problems go to the repository owner privately, not through a public issue.

## Fixing a wiki page

These pages live in the repository under `docs/wiki/`, not in the wiki editor — edits made in the wiki editor are overwritten by the publish workflow. To fix a page:

1. Fork the repository and edit the page in `docs/wiki/`.
2. Keep the page furniture: a one-line purpose, the small meta table (`Time | Level | You need first`), and a `**Next:**` link at the end. See [Maintaining This Wiki](Maintaining-This-Wiki).
3. Open a pull request. The CI workflow runs on it.

## Contributing a fix or a lab

The full rules are in the repository's [CONTRIBUTING.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/CONTRIBUTING.md). The short version: fork, branch, keep changes small and focused (one lab, one idea per pull request), run every script you touched before opening the pull request, and no placeholder text or fake outputs.

**Next:** [Roadmap](Roadmap)
