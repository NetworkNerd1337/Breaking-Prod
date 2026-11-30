# Lab 06 — Git & CI

## Objective

Put the network under version control, make a change on a branch, let CI
check it, and learn to break things safely — because the lab is where
breaking things is free.

## What you will learn

- A branching workflow for network configuration
- What the CI workflow in this repo checks, and why
- How to revert a bad change with Git instead of by hand

## Prerequisites

- Labs 00–05 done, or at least Lab 04: you can render and push configs
- A GitHub account and a fork of this repository, if you want to open a
  pull request (optional — everything else works locally)

## Steps

### 1. Read the CI workflow

Open `.github/workflows/ci.yml` at the repository root. It runs on every
push and pull request, and it does three things:

1. **Compile every Python file** — `python3 -m py_compile` on all `*.py`
   files. A syntax error fails the build before it reaches a router.
2. **Validate every YAML file** — `yaml.safe_load` on all `*.yml` and
   `*.yaml` files. A broken topology file or inventory fails the build.
3. **Syntax-check every shell script** — `bash -n` on all `*.sh` files.

That is all it does, and that is the point: CI catches the cheap mistakes
automatically, so humans spend their review time on the change itself.

Run the same checks locally before you push:

```bash
find . -name '*.py' -not -path './.git/*' | xargs python3 -m py_compile
```

### 2. Make a change on a branch

Never change the network from `main` directly. Make a branch:

```bash
git checkout -b change/r1-eth1-description
```

Change one thing in `inventory/devices.yaml` — for example, the description
on `r1`'s `eth1`. Then render and look at the diff, exactly as in Lab 04:

```bash
python3 labs/04-config-as-code/render.py
git diff
```

The `git diff` shows two things: your inventory change, and the rendered
config that changed because of it. Review both. Commit them together — the
inventory and the configs it renders are one change:

```bash
git add inventory/devices.yaml labs/04-config-as-code/rendered/
git commit -m "Describe r1 eth1 as the link to r2"
git push -u origin change/r1-eth1-description
```

### 3. Break something on purpose

This is the "break prod safely" lesson. On a new branch, make a change that
is wrong — for example, change one of `r1`'s OSPF network statements in the
inventory to a network that does not exist, `10.99.99.0/30`:

```bash
git checkout -b break/ospf-wrong-network
```

Render, push it with Lab 04's `push.py`, and re-run Lab 03's `facts.py`.
The facts report will show the damage: neighbors drop, routes disappear.
That is what a bad change looks like, and you are seeing it in a lab where
it costs nothing.

### 4. Revert with Git

Do not fix the routers by hand. Revert the commit:

```bash
git revert HEAD
```

That creates a new commit that undoes the bad one — the history shows both
the mistake and the fix, which is exactly what you want in a shared
repository. Re-render, push, and re-run the facts report:

```bash
python3 labs/04-config-as-code/render.py
python3 labs/04-config-as-code/push.py
python3 labs/03-netmiko/facts.py
```

The report should be whole again: 3 of 3 routers, 2 neighbors each, all
`Full`.

### 5. Clean up

Delete the throwaway branches and go back to `main`:

```bash
git checkout main
git branch -D break/ospf-wrong-network change/r1-eth1-description
```

If you pushed the good branch to your fork, open a pull request — the CI
workflow will run on it, and you will see the same three checks pass there
that you ran locally.

## Expected output

- `git diff` after your inventory change shows the inventory edit and the
  matching rendered config change, and nothing else
- CI passes on your branch (all three checks green)
- After the deliberate break, the facts report shows missing neighbors or
  routes; after the revert, it shows 3 of 3 routers with 2 `Full` neighbors
  each

## Check your work

- [ ] You made the change on a branch, not on `main`
- [ ] The CI checks pass locally before you push
- [ ] The deliberate break was visible in the facts report
- [ ] The revert — not a manual fix — restored the network, and the facts
      report proves it
