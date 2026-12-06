# Lab 03: Netmiko

Talk to the routers from Python: run show commands over SSH, parse the answers as JSON, and build a facts report for the whole lab network.

Novice to intermediate, about an hour. You need Lab 02 (topology up, OSPF converged), Lab 01, and your SSH key from Lab 00, step 5. This is the first time a script, not you, asks the network how it's doing.

## What it teaches

- How Netmiko opens an SSH connection and runs commands.
- Why JSON output beats screen-scraping, and how to parse it defensively.
- How to save raw output so a report is always reproducible.
- Two facts that shape the whole lab: **Netmiko has no FRR device type** (none of its 416 device types is FRR) so the lab uses the `linux` device type, SSH as `root`, and runs `vtysh -c '...'` for every FRR command; and **FRR speaks JSON**, so the script parses `show … json` output with `json.loads` and uses no TextFSM templates.

## Full steps

The complete steps live in the repository: [labs/03-netmiko/README.md](https://github.com/NetworkNerd1337/Breaking-Prod/blob/main/labs/03-netmiko/README.md). The short version: read `facts.py`, run it, read the report it writes, look at the raw JSON in `outputs/`, then break something on purpose, shut `r2`'s `eth1`, and watch the report show the missing neighbor before you bring the interface back.

## How you know it worked

- `facts.py` exits 0 and writes `facts-report.md`.
- The report lists 3 of 3 routers, each with 2 OSPF neighbors in state `Full`, and routes learned via OSPF on every router.
- `outputs/` holds 12 files (4 commands × 3 routers), and every one parses as JSON.
- After shutting `r2`'s `eth1`, the report shows the missing neighbor; after bringing it back, the report is whole again.

## Easy ways to go wrong

- **Trying `device_type='frr'`.** It does not exist. Use `linux` with `root` and `vtysh -c`. The `admin` user lands directly in the vtysh CLI and is for interactive use; automation uses `root`.
- **A router cannot be reached.** The script prints why, skips that router, and keeps going, and exits non-zero if any router failed. Check your SSH key first.
- **The report looks wrong.** Start with the raw JSON in `outputs/`; it is the source of truth, not the script.
- **The sample report's values differ from yours.** The sample in `expected-output/facts-report-sample.md` shows the report format, not a live run. Your numbers should match its shape, not its exact values.
- **This is where the scripts first meet a real (virtual) router.** Until now you've written Python and brought the topology up. `facts.py` is the first script in the series that SSHes into the FRR routers and asks them questions. If your report doesn't look like what the closing check describes, start with the raw JSON in `outputs/`, then check your SSH key. Still stuck? Open an issue.

**Next:** [Lab 04: Config as Code](Lab-04-Config-as-Code)
