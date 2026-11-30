# Contributing to Breaking Prod

Thanks for helping make the labs better. The fastest contribution is a good issue — you do not need to write code to be useful here.

## Reporting a mistake

Something wrong, a command that failed, a confusing explanation, or a topic you wish was here? Open an issue on GitHub and include:

1. Which lab and which step (for example, "Lab 03, step 4").
2. The exact command you ran and the exact error you got — copy and paste, do not paraphrase.
3. Your environment: OS, Docker version (`docker --version`), Containerlab version (`containerlab version`), Python version (`python3 --version`).

Before opening an issue, check that the lab is deployed (`containerlab inspect -t labs/02-first-network/topology.clab.yml`) and that you are in the project virtual environment, if the lab uses one.

## What never to put in an issue

Never paste credentials, tokens, private keys, account names, real public IP addresses, or real hostnames. The labs use only lab addresses (`10.0.0.0/8`, `172.20.20.0/24`) — keep it that way. Security problems go to the repository owner privately, not through a public issue.

## Contributing a fix or a lab

1. Fork the repository and create a branch for your change (`git checkout -b fix/lab-03-typo`).
2. Keep changes small and focused — one lab, one idea per pull request.
3. Every script must run. Before opening a pull request, run:
   - `python3 -m py_compile` on every Python file you touched.
   - The lab itself, end to end, against a deployed topology.
4. Every file a lab README references must exist at the path the README states.
5. No placeholder text, no fake outputs. If a step cannot be tested, say so in the README and mark which output comes from documentation rather than a live run.
6. Match the style of the lab you are editing: plain language, working code first, explanation second.

## Adding a new lab

Check [ROADMAP.md](ROADMAP.md) first — if the idea is already listed as planned, say so in your issue and build from there. A new lab needs its own directory under `labs/`, a README with objective, prerequisites, steps, expected output, and a "Check your work" section, and it must use the reference topology unless it says otherwise.
