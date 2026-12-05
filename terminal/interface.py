import os
import sys
from core.engine import status, get_modules

CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"

def header():
    print(f"""
{CYAN}╔══════════════════════════════════════════╗
║              NOVA TERMINAL               ║
║        Independent Technology OS         ║
╚══════════════════════════════════════════╝{RESET}
""")

def show_status():
    data = status()
    system = data["system"]
    github = data["github"]

    print(f"\n{CYAN}SYSTEM INFORMATION{RESET}")
    print(f"Platform:      {system['platform']}")
    print(f"Architecture:  {system['architecture']}")
    print(f"Python:        {system['python']}")
    print(f"Device:        {system['device']}")

    print(f"\n{CYAN}GITHUB CONNECTION{RESET}")

    if github["initialized"]:
        print(f"{GREEN}Git repository detected{RESET}")
        print(f"Branch: {github['branch']}")
        print(f"Remote: {github['remote'] or 'Not configured'}")
    else:
        print(f"{RED}Git repository not initialised{RESET}")

    print(f"\n{CYAN}MODULES{RESET}")
    for module in data["modules"]:
        print(f"  {GREEN}●{RESET} {module}")

def help_menu():
    print(f"""
{CYAN}AVAILABLE COMMANDS{RESET}

  help       Display commands
  status     System diagnostics
  modules    List installed modules
  github     GitHub connection status
  clear      Clear terminal
  version    Display version
  about      About NOVA
  exit       Shut down NOVA
""")

def run():
    header()
    print(f"{GREEN}NOVA terminal is ready.{RESET}")
    print("Type 'help' to see available commands.\n")

    while True:
        try:
            command = input(f"{CYAN}NOVA{WHITE}@{CYAN}system {BLUE}~> {RESET}").strip().lower()

            if command == "help":
                help_menu()

            elif command == "status":
                show_status()

            elif command == "modules":
                for module in get_modules():
                    print(f"{GREEN}[ACTIVE]{RESET} {module}")

            elif command == "github":
                github = status()["github"]
                print(github)

            elif command == "version":
                print("NOVA version 0.1.0")

            elif command == "about":
                print("NOVA - A modular technology ecosystem.")
                print("Created by Elarumi.")

            elif command == "clear":
                os.system("clear")
                header()

            elif command in ("exit", "quit"):
                print(f"\n{CYAN}NOVA shutting down. Goodbye.{RESET}\n")
                break

            elif command == "":
                continue

            else:
                print(f"{RED}Unknown command: {command}{RESET}")

        except KeyboardInterrupt:
            print(f"\n{CYAN}Use 'exit' to shut down NOVA.{RESET}")

if __name__ == "__main__":
    run()
