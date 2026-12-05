import json
import os
import shlex

from pathlib import Path

from core.engine import status, get_modules
from core.monitor import snapshot, display
from core.event_log import record, read_logs
from core.module_manager import (
    list_modules,
    health_report,
    set_enabled,
)
from core.github import (
    status as git_status,
    pull as git_pull,
    push as git_push,
    log as git_log,
    remotes as git_remotes,
    branches as git_branches,
)

ROOT = Path(__file__).resolve().parent.parent

CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
WHITE = "\033[97m"


def header():
    print(f"""
{CYAN}╔══════════════════════════════════════════╗
║              NOVA TERMINAL               ║
║         BEYOND CONVENTIONAL TECH         ║
╚══════════════════════════════════════════╝{RESET}
""")


def result(data):
    if data.get("output"):
        print(data["output"])

    if data.get("error"):
        print(f"{RED}{data['error']}{RESET}")

    if data.get("success"):
        print(f"{GREEN}Operation completed.{RESET}")


def show_status():
    data = status()

    print(f"\n{CYAN}NOVA SYSTEM STATUS{RESET}")
    print(f"Platform: {data['system']['platform']}")
    print(f"Architecture: {data['system']['architecture']}")
    print(f"Python: {data['system']['python']}")
    print(f"Git initialized: {data['github']['initialized']}")
    print(f"Modules detected: {len(data['modules'])}")
    print(f"Version: {data['config'].get('version', 'unknown')}")


def dashboard():
    print(f"\n{CYAN}NOVA CONTROL CENTRE{RESET}")
    show_status()

    print(f"\n{CYAN}MODULE OVERVIEW{RESET}")

    for module in health_report():
        state = module["health"]

        if state == "READY":
            colour = GREEN
        elif state in ("SCAFFOLD", "DISABLED"):
            colour = YELLOW
        else:
            colour = RED

        enabled = "ON" if module["enabled"] else "OFF"

        print(
            f"{colour}[{state}]{RESET} "
            f"{module['name']:<10} "
            f"Enabled: {enabled}"
        )

    print(f"\n{CYAN}DEVICE MONITOR{RESET}")
    display()


def help_menu():
    print(f"""
{CYAN}NOVA COMMAND CENTRE{RESET}

SYSTEM
  help                  Show commands
  dashboard             Open control centre
  status                System status
  monitor               Device diagnostics
  health                Module health checks
  version               Show version
  about                 About NOVA

MODULE MANAGEMENT
  modules               List registered modules
  modules health        Check module health
  modules enable NAME   Enable a module
  modules disable NAME  Disable a module

OPERATIONS
  logs                  Show recent event logs
  logs NUMBER           Show a specified number of logs
  config show           Display configuration

GITHUB
  git status            Repository status
  git push              Push commits
  git pull              Pull latest changes
  git log               Recent commits
  git remotes           Show remote repositories
  git branches          Show branches

INTERFACE
  clear                 Clear terminal
  exit                  Shut down NOVA
""")


def show_modules():
    print(f"\n{CYAN}NOVA MODULE REGISTRY{RESET}")

    for module in list_modules():
        state = "ENABLED" if module["enabled"] else "DISABLED"
        installed = "INSTALLED" if module["installed"] else "MISSING"

        colour = GREEN if module["enabled"] else YELLOW

        print(
            f"{colour}[{state}]{RESET} "
            f"{module['name']:<10} "
            f"{installed:<10} "
            f"v{module['version']}"
        )
        print(f"  {module['description']}")


def modules_command(args):
    if not args:
        show_modules()
        return

    action = args[0].lower()

    if action == "health" and len(args) == 1:
        health()
        return

    if action in ("enable", "disable") and len(args) == 2:
        name = args[1].lower()
        enabled = action == "enable"

        success, message = set_enabled(name, enabled)

        if success:
            print(f"{GREEN}{message}{RESET}")
            record("module", message)
        else:
            print(f"{RED}{message}{RESET}")
            record("module_error", message)

        return

    print("Usage:")
    print("  modules")
    print("  modules health")
    print("  modules enable NAME")
    print("  modules disable NAME")


def health():
    print(f"\n{CYAN}NOVA MODULE HEALTH{RESET}")

    for module in health_report():
        state = module["health"]

        if state == "READY":
            colour = GREEN
        elif state in ("SCAFFOLD", "DISABLED"):
            colour = YELLOW
        else:
            colour = RED

        print(f"{colour}[{state}]{RESET} {module['name']}")


def github_command(args):
    if len(args) != 1:
        print("Usage: git status|push|pull|log|remotes|branches")
        return

    action = args[0].lower()

    operations = {
        "status": git_status,
        "push": git_push,
        "pull": git_pull,
        "log": git_log,
        "remotes": git_remotes,
        "branches": git_branches,
    }

    if action not in operations:
        print(f"{RED}Unknown Git operation.{RESET}")
        return

    if action == "push":
        confirm = input("Push local commits to GitHub? (y/n): ")
        if confirm.strip().lower() != "y":
            print("Cancelled.")
            return

    if action == "pull":
        confirm = input("Pull remote changes? (y/n): ")
        if confirm.strip().lower() != "y":
            print("Cancelled.")
            return

    result(operations[action]())
    record("git", action)


def show_config(args):
    if args != ["show"]:
        print("Usage: config show")
        return

    path = ROOT / "config" / "settings.json"

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps(data, indent=4))
    except (OSError, json.JSONDecodeError) as error:
        print(f"{RED}Configuration error: {error}{RESET}")


def show_logs(args):
    if len(args) > 1:
        print("Usage: logs [NUMBER]")
        return

    try:
        limit = int(args[0]) if args else 20
        if limit < 1:
            raise ValueError
    except ValueError:
        print("Log count must be a positive number.")
        return

    print(f"\n{CYAN}NOVA EVENT LOG{RESET}")

    entries = read_logs(limit)

    if not entries:
        print("No events recorded yet.")
        return

    for entry in entries:
        print(entry)


def run():
    header()
    print(f"{GREEN}NOVA operational interface ready.{RESET}")
    print("Type 'help' to see available commands.\n")

    record("startup", "NOVA terminal started")

    while True:
        try:
            raw = input(
                f"{CYAN}NOVA{WHITE}@{CYAN}system {BLUE}~> {RESET}"
            ).strip()

            if not raw:
                continue

            try:
                parts = shlex.split(raw)
            except ValueError as error:
                print(f"{RED}Command parsing error: {error}{RESET}")
                continue

            command = parts[0].lower()
            args = parts[1:]

            try:
                if command == "help":
                    help_menu()

                elif command == "dashboard" and not args:
                    dashboard()

                elif command == "status" and not args:
                    show_status()

                elif command == "monitor" and not args:
                    display()

                elif command == "modules":
                    modules_command(args)

                elif command == "health" and not args:
                    health()

                elif command == "git":
                    github_command(args)

                elif command == "logs":
                    show_logs(args)

                elif command == "config":
                    show_config(args)

                elif command == "version" and not args:
                    print("NOVA version 0.3.0")

                elif command == "about" and not args:
                    print("NOVA Systems")
                    print("Independent modular technology ecosystem.")
                    print("Created by Elarumi.")

                elif command == "clear" and not args:
                    os.system("clear")
                    header()

                elif command in ("exit", "quit") and not args:
                    record("shutdown", "NOVA terminal stopped")
                    print(f"\n{CYAN}NOVA shutting down. Goodbye.{RESET}")
                    break

                else:
                    print(f"{RED}Unknown command or invalid arguments: {raw}{RESET}")

            except (OSError, RuntimeError, ValueError) as error:
                print(f"{RED}Operation failed: {error}{RESET}")
                record("error", str(error))

        except KeyboardInterrupt:
            print("\nUse 'exit' to shut down NOVA.")


if __name__ == "__main__":
    run()
