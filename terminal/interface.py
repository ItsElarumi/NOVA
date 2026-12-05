import os
import shlex

from core.engine import status, get_modules
from core.monitor import display
from core.github import (
    status as git_status,
    pull as git_pull,
    push as git_push,
    log as git_log,
    remotes as git_remotes,
    branches as git_branches
)

CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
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
    if data["output"]:
        print(data["output"])

    if data["error"]:
        print(f"{RED}{data['error']}{RESET}")

    if data["success"]:
        print(f"{GREEN}Operation completed.{RESET}")

def show_status():
    data = status()
    print(f"\n{CYAN}NOVA SYSTEM STATUS{RESET}")
    print(f"Platform: {data['system']['platform']}")
    print(f"Architecture: {data['system']['architecture']}")
    print(f"Python: {data['system']['python']}")
    print(f"Git initialized: {data['github']['initialized']}")
    print(f"Modules detected: {len(data['modules'])}")

def help_menu():
    print(f"""
{CYAN}NOVA COMMAND CENTRE{RESET}

SYSTEM
  help          Show commands
  status        System status
  monitor       Live device diagnostics
  modules       List modules
  health        Check NOVA modules
  version       Show version
  about         About NOVA

GITHUB
  git status    Repository status
  git push      Push commits
  git pull      Pull latest changes
  git log       Recent commits
  git remotes   Show remote repositories
  git branches  Show branches

INTERFACE
  clear         Clear terminal
  exit          Shut down NOVA
""")

def github_command(args):
    if len(args) != 1:
        print("Usage: git status|push|pull|log|remotes|branches")
        return

    action = args[0]

    operations = {
        "status": git_status,
        "push": git_push,
        "pull": git_pull,
        "log": git_log,
        "remotes": git_remotes,
        "branches": git_branches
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

def health():
    print(f"\n{CYAN}NOVA MODULE HEALTH{RESET}")

    required = [
        "boot",
        "core",
        "terminal",
        "config",
        "security",
        "network",
        "cloud",
        "api",
        "web"
    ]

    for module in required:
        path = os.path.join(os.path.dirname(__file__), "..", module)

        if os.path.isdir(path):
            print(f"{GREEN}[AVAILABLE]{RESET} {module}")
        else:
            print(f"{RED}[MISSING]{RESET} {module}")

def run():
    header()
    print(f"{GREEN}NOVA operational interface ready.{RESET}")
    print("Type 'help' to see available commands.\n")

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

            if command == "help":
                help_menu()

            elif command == "status":
                show_status()

            elif command == "monitor":
                display()

            elif command == "modules":
                for module in get_modules():
                    print(f"{GREEN}[AVAILABLE]{RESET} {module}")

            elif command == "health":
                health()

            elif command == "git":
                github_command(args)

            elif command == "version":
                print("NOVA version 0.2.0")

            elif command == "about":
                print("NOVA Systems")
                print("Independent modular technology ecosystem.")
                print("Created by Elarumi.")

            elif command == "clear":
                os.system("clear")
                header()

            elif command in ("exit", "quit"):
                print(f"\n{CYAN}NOVA shutting down. Goodbye.{RESET}")
                break

            else:
                print(f"{RED}Unknown command: {command}{RESET}")

        except KeyboardInterrupt:
            print("\nUse 'exit' to shut down NOVA.")

if __name__ == "__main__":
    run()
