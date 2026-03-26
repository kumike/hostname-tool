#!/usr/bin/env python3

import os
import sys
import argparse
import random
import re
import shutil
import time
import subprocess
import socket

HOSTS_FILE = "/etc/hosts"
HOSTNAME_FILE = "/etc/hostname"
LIST_FILE = "hostsname.txt"
LOG_FILE = "/var/log/hostname_tool.log"


# -------------------- UTILS --------------------

def require_root():
    if os.geteuid() != 0:
        print("Нужно запускать от root (sudo)")
        sys.exit(1)


def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write(msg + "\n")


def backup():
    backup_dir = f"/root/hostname_backup_{int(time.time())}"
    os.makedirs(backup_dir, exist_ok=True)

    shutil.copy(HOSTNAME_FILE, backup_dir + "/hostname.bak")
    shutil.copy(HOSTS_FILE, backup_dir + "/hosts.bak")

    print(f"Бэкап: {backup_dir}")
    return backup_dir


def restore(path):
    try:
        shutil.copy(path + "/hostname.bak", HOSTNAME_FILE)
        shutil.copy(path + "/hosts.bak", HOSTS_FILE)
        print("Восстановлено")
    except Exception as e:
        print("Ошибка восстановления:", e)


def validate_hostname(name):
    return re.match(r'^[a-zA-Z0-9-]{1,63}$', name)


def load_hostnames():
    if not os.path.exists(LIST_FILE):
        print("Файл hostsname.txt не найден")
        sys.exit(1)

    with open(LIST_FILE) as f:
        names = [x.strip() for x in f]

    valid = [n for n in names if validate_hostname(n)]

    if not valid:
        print("Нет валидных hostname")
        sys.exit(1)

    return valid


def apply_hostname(host_name):
    print(f"Применяю hostname: {host_name}")

    # backup
    backup()

    # /etc/hostname
    with open(HOSTNAME_FILE, "w") as f:
        f.write(host_name + "\n")

    # /etc/hosts
    with open(HOSTS_FILE, "r") as f:
        lines = f.readlines()

    if len(lines) > 1:
        lines[1] = f"127.0.1.1\t{host_name}\n"

    with open(HOSTS_FILE, "w") as f:
        f.writelines(lines)

    # apply system
    subprocess.run(["hostname", host_name])
    subprocess.run(["systemctl", "try-reload-or-restart", "networking", "NetworkManager"])

    # verify
    current = socket.gethostname()
    print("Текущий hostname:", current)

    if current != host_name:
        print("⚠️ Не применился полностью")

    log(f"{time.ctime()} -> {host_name}")


# -------------------- CLI --------------------

parser = argparse.ArgumentParser(description="Hostname Tool v2.0")

parser.add_argument("--random", action="store_true", help="Случайный hostname")
parser.add_argument("--set", type=str, help="Установить hostname вручную")
parser.add_argument("--list", action="store_true", help="Показать список")
parser.add_argument("--backup", action="store_true", help="Сделать бэкап")
parser.add_argument("--restore", type=str, help="Восстановить из папки")

args = parser.parse_args()

require_root()

# -------------------- ACTIONS --------------------

if args.list:
    names = load_hostnames()
    print("Доступные hostname:")
    for n in names:
        print(" -", n)

elif args.random:
    names = load_hostnames()
    apply_hostname(random.choice(names))

elif args.set:
    if not validate_hostname(args.set):
        print("Невалидный hostname")
        sys.exit(1)

    apply_hostname(args.set)

elif args.backup:
    backup()

elif args.restore:
    restore(args.restore)

else:
    parser.print_help()


