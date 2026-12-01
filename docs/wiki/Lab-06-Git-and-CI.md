# Lab 06 — Git & CI

Put the network under version control, make a change on a branch, let CI check it, and learn to break things safely — because the lab is where breaking things is free.

> **Purpose:** the "break prod safely" lesson — a bad change is cheap here, and Git is how you undo it.

| Time | Level | You need first |
| --- | --- | --- |
| 1–2 hours | Intermediate | Labs 00–05 done, or at least Lab 04 (you can render and push configs). A GitHub account and a fork, if you want to open a pull request (optional). |

## What it teaches

- A branching workflow for network configuration: never change the network from `main` directly.
- What the CI workflow in this repo checks, and why. `.github/workflows/ci.yml` runs on every push and pull request and does three things: compile every Python file (`python3 -m py_compile`), validate every YAML file (`yaml.safe_load`), and syntax-check every shell script (`bash -n`). CI catches the cheap mistakes automatically, so humans spend their review time on the change itself.
- How to revert a bad change with Git instead of by hand.

## Full steps

The complete steps live in the repository: [labs/06-git-ci/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/06-git-ci/README.md). The short version: make a change on a branch, render and review the diff, commit the inventory and the rendered configs together; then, on a throwaway branch, make a change that is wrong — for example, an OSPF network that does not exist — watch the facts report show the damage, and revert it with `git revert HEAD`.

## What success looks like

- `git diff` after your inventory change shows the inventory edit and the matching rendered config change, and nothing else.
- CI passes on your branch (all three checks green).
- After the deliberate break, the facts report shows missing neighbors or routes; after the revert, it shows 3 of 3 routers with 2 `Full` neighbors each.
- You made the change on a branch, not on `main`, and the CI checks pass locally before you push.

## Common gotchas

- **Changing `main` directly.** Make a branch first. The whole point is that a change is reviewed and checked before it reaches the network.
- **Committing only the inventory.** Commit the inventory and the configs it renders together — they are one change.
- **Fixing the routers by hand.** Do not. Revert the commit with `git revert HEAD`, re-render, push, and let the facts report prove the network is whole again. The history shows both the mistake and the fix, which is exactly what you want in a shared repository.
- **Skipping the local checks.** Run the same three checks locally before you push — a syntax error should fail on your machine, not in CI.

**Next:** [Capstone](Capstone)
