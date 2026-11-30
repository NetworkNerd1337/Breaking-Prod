#!/usr/bin/env bash
# check-env.sh — verify the Breaking Prod toolchain, one item at a time.
#
# Usage:
#   bash labs/00-setup/check-env.sh
#
# Prints PASS or FAIL per item and exits 0 only if everything passes.
# A FAIL line means that item needs installing or fixing before Lab 01.

set -u

passed=0
failed=0

pass() { printf '[PASS] %s\n' "$1"; passed=$((passed + 1)); }
fail() { printf '[FAIL] %s\n' "$1"; failed=$((failed + 1)); }

# --- Docker ---------------------------------------------------------------
if command -v docker >/dev/null 2>&1; then
    pass "docker is installed ($(docker --version | head -n1))"
else
    fail "docker is not installed — see Lab 00, step 1"
fi

if docker info >/dev/null 2>&1; then
    pass "docker daemon is running"
else
    fail "docker daemon is not running — start Docker and try again"
fi

# --- Containerlab ----------------------------------------------------------
if command -v containerlab >/dev/null 2>&1; then
    pass "containerlab is installed ($(containerlab version 2>&1 | head -n1))"
else
    fail "containerlab is not installed — see Lab 00, step 2"
fi

# --- Python ----------------------------------------------------------------
if command -v python3 >/dev/null 2>&1; then
    py_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
    py_major=$(python3 -c 'import sys; print(sys.version_info[0])')
    py_minor=$(python3 -c 'import sys; print(sys.version_info[1])')
    if [ "$py_major" -gt 3 ] || { [ "$py_major" -eq 3 ] && [ "$py_minor" -ge 11 ]; }; then
        pass "python3 is $py_version (need 3.11+)"
    else
        fail "python3 is $py_version — need 3.11 or later"
    fi
else
    fail "python3 is not installed — see Lab 00, step 3"
fi

# --- Git -------------------------------------------------------------------
if command -v git >/dev/null 2>&1; then
    pass "git is installed ($(git --version))"
else
    fail "git is not installed — see Lab 00, step 4"
fi

# --- SSH key ---------------------------------------------------------------
if [ -f "$HOME/.ssh/id_ed25519.pub" ]; then
    pass "SSH public key found (~/.ssh/id_ed25519.pub)"
elif [ -f "$HOME/.ssh/id_rsa.pub" ]; then
    pass "SSH public key found (~/.ssh/id_rsa.pub)"
else
    fail "no SSH public key found — run ssh-keygen (Lab 00, step 5)"
fi

# --- Python packages (only checked if python3 exists) -----------------------
if command -v python3 >/dev/null 2>&1; then
    for module in netmiko jinja2 yaml ansible; do
        if python3 -c "import $module" >/dev/null 2>&1; then
            pass "$module is importable"
        else
            fail "$module is not importable — activate the venv and run: pip install -r requirements.txt"
        fi
    done
fi

# --- Summary ---------------------------------------------------------------
echo
echo "$passed passed, $failed failed."
if [ "$failed" -eq 0 ]; then
    echo "Your machine is ready for Lab 01."
    exit 0
else
    echo "Fix the FAIL items above, then run this script again."
    exit 1
fi
