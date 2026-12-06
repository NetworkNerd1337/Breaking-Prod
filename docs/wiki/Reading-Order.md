# Reading Order

The core path through Breaking Prod, in order. The labs build on each other, skipping ahead works, but you will miss the part where the pieces connect.

> **Purpose:** the one path to follow from zero to the capstone, with a checkpoint at each step so you know when to move on.

| | Time | Level | You need first |
| --- | --- | --- | --- |
| This page | 2 minutes | none | Nothing |

Times are rough guides, not deadlines. Take as long as you need.

## The core path

| Step | Page | Rough time | Checkpoint, move on when… |
| --- | --- | --- | --- |
| 1 | [The Reference Network](The-Reference-Network) | 15 minutes | You can say what each node is, what address it has, and what "healthy" looks like. |
| 2 | [Lab 00: Setup](Lab-00-Setup) | About 30 minutes | `bash labs/00-setup/check-env.sh` ends with `0 failed`. |
| 3 | [Lab 01: Python Basics](Lab-01-Python-Basics) | 1 to 2 hours | Your `my-inventory.yaml` matches `inventory/devices.yaml` (`diff` prints nothing). |
| 4 | [Lab 02: First Network](Lab-02-First-Network) | About 1 hour | All five containers `running`, every router has two OSPF neighbors `Full`, `h1` pings `h2` with no loss. |
| 5 | [Lab 03: Netmiko](Lab-03-Netmiko) | About 1 hour | `facts.py` exits 0, writes `facts-report.md`, and every router shows 2 `Full` neighbors. |
| 6 | [Lab 04: Config as Code](Lab-04-Config-as-Code) | 1 to 2 hours | An inventory change renders to a diff showing only that change, and pushing it leaves every OSPF neighbor `Full`. |
| 7 | [Lab 05: Ansible](Lab-05-Ansible) | 1 to 2 hours | A second, unchanged run of `configure.yml` reports `changed=0` on all three routers. |
| 8 | [Lab 06: Git & CI](Lab-06-Git-and-CI) | 1 to 2 hours | A deliberate break shows in the facts report, and a `git revert` (not a manual fix) restores it. |
| 9 | [Capstone](Capstone) | 1 to 2 hours | `verify.py` exits 0: `r2` and `r3` have 3 neighbors each, `r1` and `r4` have 2, all `Full`. |

## If you only have an evening

Do steps 1 to 4: understand the network, get your machine ready, learn the Python, deploy the topology and ping across it. That is a complete, satisfying evening, and everything after it builds on the same deployment, leave the lab running.

## Lookup pages

Not part of the path, use these when you need them:

- [Contents](Contents): every page in the wiki, grouped by theme.
- [Glossary](Glossary): terms a novice will meet, in plain language.
- [Troubleshooting](Troubleshooting): real failure modes and what to try.
- [Roadmap](Roadmap): what comes next after v1.

**Next:** [The Reference Network](The-Reference-Network)
