#!/usr/bin/env python3

import os
import sys
import argparse
import random
import re
import subprocess

LIST_FILE = "hostsname.txt"


def require_root():
    if os.geteuid() != 0:
        print("Run as root")
        sys.exit(1)


def validate_hostname(name):
    return re.match(r'^[a-zA-Z0-9-]{1,63}$', name)


def load_hostnames():
    if not os.path.exists(LIST_FILE):
        print("hostsname.txt not found")
        sys.exit(1)

    with open(LIST_FILE) as f:
        names = [x.strip() for x in f]

    valid = [n for n in names if validate_hostname(n)]

    if not valid:
        print("No valid hostnames")
        sys.exit(1)

    return valid


def apply_hostname(host_name):
    with open("/etc/hostname", "w") as f:
        f.write(host_name + "\n")

    with open("/etc/hosts", "r") as f:
        lines = f.readlines()

    if len(lines) > 1:
        lines[1] = f"127.0.1.1\t{host_name}\n"

    with open("/etc/hosts", "w") as f:
        f.writelines(lines)

    subprocess.run(["hostname", host_name])


parser = argparse.ArgumentParser()
parser.add_argument("--random", action="store_true")
parser.add_argument("--set", type=str)

args = parser.parse_args()

require_root()

if args.random:
    apply_hostname(random.choice(load_hostnames()))

elif args.set:
    if not validate_hostname(args.set):
        print("Invalid hostname")
        sys.exit(1)

    apply_hostname(args.set)

else:
    parser.print_help()
