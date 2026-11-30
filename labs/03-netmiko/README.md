# Lab 03 — Netmiko

## Objective

Talk to the routers from Python: run show commands over SSH, parse the
answers as JSON, and build a facts report for the whole lab network.

## What you will learn

- How Netmiko opens an SSH connection and runs commands
- Why JSON output beats screen-scraping, and how to parse it defensively
- How to save raw output so a report is always reproducible

## Prerequisites

- Lab 02 done: the topology is deployed and OSPF is up
- Lab 01 done: you know what is in `inventory/devices.yaml`
- Your SSH key is in place (Lab 00, step 5) — Containerlab installs it into
  the routers at deploy time

## Two things to know before you start

**Netmiko has no FRR device type.** Netmiko 4.8.0 ships 416 device types and
none of them is FRR (checked — see `VERIFICATION.md` at the repository root).
The routers are Linux containers running FRR, so this lab uses Netmiko's
`linux` device type: SSH in as `root`, which gets a normal Linux shell, and
run `vtysh -c '...'` for every FRR command. The `admin` user lands directly
in the vtysh CLI and is for interactive use; automation uses `root`.

**FRR speaks JSON.** Most FRR show commands accept a `json` suffix, for
example `show ip ospf neighbor json`. The script parses that JSON with
`json.loads` — no TextFSM templates. No TextFSM template was verified
against FRR's output, so this lab does not use one.

## Steps

### 1. Read the script

Open `facts.py` and read it before you run it. It does four things:

1. Loads the routers from `inventory/devices.yaml`.
2. Connects to each one with Netmiko (`linux` device type, `root`, your SSH
   key) and runs four commands through `vtysh -c`:
   - `show ip ospf neighbor json`
   - `show ip ospf interface json`
   - `show ip route json`
   - `show version`
3. Saves the raw output of every command to `outputs/`, one file per router
   per command, so the report can be rebuilt without touching the routers.
4. Parses the JSON and writes a Markdown report to `facts-report.md`.

If a router cannot be reached, the script prints why, skips that router, and
keeps going with the rest. It exits non-zero if any router failed.

### 2. Run it

From the repository root, with the virtual environment activated:

```bash
python3 labs/03-netmiko/facts.py
```

### 3. Read the report

```bash
cat labs/03-netmiko/facts-report.md
```

Compare it with the sample in `expected-output/facts-report-sample.md`. The
sample shows the report format with values from a three-router OSPF triangle
like the one Lab 02 builds — it was not produced by a live run, and your
numbers should match its shape, not its exact values.

### 4. Look at the raw output

```bash
ls labs/03-netmiko/outputs/
cat labs/03-netmiko/outputs/r1-ospf-neighbors.json
```

The raw JSON is the source of truth. If the report ever looks wrong, start
here, not in the script.

### 5. Break something (on purpose)

This is a lab for breaking things. On `r2`, stop OSPF from forming on one
link — log in and shut the interface down:

```bash
ssh admin@clab-breakingprod-r2
r2# configure terminal
r2(config)# interface eth1
r2(config-if)# shutdown
r2(config-if)# end
```

Re-run the script. The report should now show `r1` and `r2` with one
neighbor instead of two. Then bring the interface back up:

```bash
r2(config-if)# no shutdown
```

Re-run the script once more and confirm the report is whole again. This is
the whole point of a facts report: it tells you the network changed before
anyone complains about it.

## Expected output

On a healthy lab, the report lists 3 of 3 routers, each with 2 OSPF
neighbors in state `Full`, and routes learned via OSPF on every router.
`outputs/` holds 12 files (4 commands × 3 routers).

## Check your work

- [ ] `facts.py` exits 0 and writes `facts-report.md`
- [ ] Every router shows 2 OSPF neighbors, both `Full`
- [ ] The raw JSON files exist in `outputs/` and parse as JSON
- [ ] After shutting `r2`'s `eth1`, the report shows the missing neighbor;
      after bringing it back, the report is whole again
