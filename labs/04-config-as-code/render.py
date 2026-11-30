#!/usr/bin/env python3
"""Lab 04: render FRR configs from the inventory with Jinja2.

Reads inventory/devices.yaml, renders templates/frr.conf.j2 once per
router, and writes the result to rendered/<router>.conf. Then it diffs each
rendered file against the router's startup config in
labs/02-first-network/configs/, so you can see whether the template produces
exactly what the lab already runs.

Run from the repository root:

    python3 labs/04-config-as-code/render.py

The diff should be empty: the template is written to reproduce the startup
configs exactly. If it is not empty, the template and the startup configs
disagree, and the diff tells you where. The script exits non-zero when any
diff exists — that is how you know to look. A router with no Lab 02 startup
config (a new router, as in the capstone) is reported and skipped, not
treated as a failure.
"""

import difflib
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

REPO_ROOT = Path(__file__).resolve().parents[2]
LAB_DIR = REPO_ROOT / "labs" / "04-config-as-code"
INVENTORY = REPO_ROOT / "inventory" / "devices.yaml"
STARTUP_CONFIGS = REPO_ROOT / "labs" / "02-first-network" / "configs"


def main():
    env = Environment(
        loader=FileSystemLoader(LAB_DIR / "templates"),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("frr.conf.j2")

    with open(INVENTORY) as handle:
        inventory = yaml.safe_load(handle)

    rendered_dir = LAB_DIR / "rendered"
    rendered_dir.mkdir(exist_ok=True)

    differences = 0
    for router in inventory["routers"]:
        rendered = template.render(router=router)
        if not rendered.endswith("\n"):
            rendered += "\n"
        output_path = rendered_dir / f"{router['name']}.conf"
        output_path.write_text(rendered)

        startup_path = STARTUP_CONFIGS / f"{router['name']}.conf"
        if not startup_path.exists():
            print(
                f"{router['name']}: no Lab 02 startup config to compare "
                "against (new router — expected in the capstone)."
            )
            continue
        startup = startup_path.read_text()
        diff = list(
            difflib.unified_diff(
                startup.splitlines(keepends=True),
                rendered.splitlines(keepends=True),
                fromfile=str(startup_path),
                tofile=str(output_path),
            )
        )
        if diff:
            differences += 1
            print(f"{router['name']}: rendered config DIFFERS from startup config:")
            print("".join(diff))
        else:
            print(f"{router['name']}: rendered config matches startup config.")

    print(f"\nRendered {len(inventory['routers'])} configs to {rendered_dir}")
    if differences:
        print(f"{differences} router(s) differ — see the diff above.")
        return 1
    print("All rendered configs match the startup configs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
