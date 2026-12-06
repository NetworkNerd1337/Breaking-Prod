# Lab 01: Python Basics

Learn the Python a network engineer actually uses, and build the device inventory every later lab reads.

Expect variables, strings and f-strings; lists and dictionaries (the shape of every inventory you'll ever write); loops and functions, for doing the same thing once per device; and reading JSON and YAML files.

All you need is Lab 00 done: Python 3.11+, the virtual environment activated, the packages installed. No Python experience assumed.

## Steps

### 1. Run the worked examples

Each file in `examples/` is a small, runnable script. Run them, read them,
and change things to see what happens:

```bash
python3 labs/01-python-basics/examples/01_variables.py
python3 labs/01-python-basics/examples/02_lists_dicts.py
python3 labs/01-python-basics/examples/03_loops_functions.py
python3 labs/01-python-basics/examples/04_reading_files.py
```

**Example 1: variables** prints:

```text
hostname: r1
router-id: 1.1.1.1
OSPF area: 0
interfaces: 3
Router r1 has router-id 1.1.1.1 in area 0.
container name: clab-breakingprod-r1
SSH target: clab-breakingprod-r1
shouty hostname: R1
A /30 has 4 addresses, 2 usable.
```

**Example 2: lists and dicts** prints:

```text
interfaces: ['eth1', 'eth2', 'eth3']
first interface: eth1
last interface: eth3
how many: 3
router name: r1
loopback: 1.1.1.1/32
second router: r2
r1 role: not set
r1 eth1 address: 10.0.12.1/30
```

**Example 3: loops and functions** prints:

```text
r1: loopback 1.1.1.1/32
r2: loopback 2.2.2.2/32
r3: loopback 3.3.3.3/32

clab-breakingprod-r1
clab-breakingprod-r2
clab-breakingprod-r3

all loopbacks: ['1.1.1.1/32', '2.2.2.2/32', '3.3.3.3/32']
routers in 1.x: ['r1']
routers in 2.x: ['r2']
```

**Example 4: reading files** reads the finished inventory and prints:

```text
JSON: r1 has 2 neighbors.
lab name: breakingprod
routers in the inventory:
  r1: loopback 1.1.1.1/32, 3 interfaces
  r2: loopback 2.2.2.2/32, 2 interfaces
  r3: loopback 3.3.3.3/32, 3 interfaces
hosts in the inventory:
  h1: 10.0.1.10/24 via 10.0.1.1
  h2: 10.0.3.10/24 via 10.0.3.1
```

### 2. Do the exercise: build the inventory

Open `exercises/build_inventory.py`. It builds the inventory for `r1` only.
Extend it to the full lab network; the file tells you exactly what to add:

- `r2` and `r3`, in the same shape as `r1`
- `h1` and `h2`, each with name, host, address, gateway, and which router it
  hangs off

Run it. It writes `my-inventory.yaml` in the current directory, so the real
inventory is untouched until yours matches it:

```bash
python3 labs/01-python-basics/exercises/build_inventory.py
```

Then compare yours with the finished inventory:

```bash
diff my-inventory.yaml inventory/devices.yaml
```

No output from `diff` means your inventory matches. Stuck? A finished solution
lives on the [`solutions` branch](https://github.com/NetworkNerd1337/Breaking-Prod/tree/solutions/labs/01-python-basics/solutions). Try it yourself first, though.

### 3. Understand the inventory

Open `inventory/devices.yaml`. Every later lab reads this file, so know what
is in it:

- `lab_name`: the Containerlab lab name, `breakingprod`
- `routers`: one entry per router: name, SSH host, role, loopback,
  router-id, interfaces (name, description, address, whether OSPF runs on
  it), and the networks OSPF advertises
- `hosts`: one entry per host: name, SSH host, address, gateway, and which
  router it is attached to

When the capstone adds a fourth router, this is the file that changes.

## What you should see

- Each example script runs without errors and prints the output shown above.
- `diff my-inventory.yaml inventory/devices.yaml` prints nothing.

## How to tell you're done

- [ ] All four example scripts run and their output matches what is shown here
- [ ] Your `my-inventory.yaml` matches `inventory/devices.yaml`
- [ ] You can explain, in your own words, why the inventory is a list of
      dictionaries and not three separate files
