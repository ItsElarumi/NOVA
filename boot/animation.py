import os
import sys
import time
import shutil

CYAN = "\033[96m"
BLUE = "\033[94m"
PURPLE = "\033[95m"
GREEN = "\033[92m"
WHITE = "\033[97m"
GREY = "\033[90m"
RESET = "\033[0m"
BOLD = "\033[1m"

def clear():
    os.system("clear")

def typewrite(text, delay=0.018):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def logo():
    print(PURPLE + r"""
     _   _  _____  _   _   _
    | \ | ||  _  || \ | | / \
    |  \| || | | ||  \| |/ _ \
    | |\  || | | || |\  / ___ \
    |_| \_|\_| |_||_| \/_/   \_\
    """ + RESET)

def progress(label, duration=0.8):
    width = min(shutil.get_terminal_size((60, 20)).columns - 20, 30)
    width = max(width, 10)

    print(CYAN + f"  {label:<27}" + RESET, end="")

    for i in range(width + 1):
        filled = "█" * i
        empty = "░" * (width - i)
        percent = int((i / width) * 100)

        sys.stdout.write(
            f"\r  {CYAN}{label:<27}{RESET}"
            f"{BLUE}{filled}{GREY}{empty}{RESET}"
            f" {percent:3d}%"
        )
        sys.stdout.flush()
        time.sleep(duration / width)

    print(f" {GREEN}OK{RESET}")

def boot():
    clear()
    print(BLUE + "=" * 48 + RESET)
    logo()
    print(CYAN + BOLD + "       NOVA SYSTEMS INITIALISATION" + RESET)
    print(GREY + "       NEXT GENERATION TECHNOLOGY" + RESET)
    print(BLUE + "=" * 48 + RESET)
    print()

    steps = [
        "Loading NOVA core",
        "Initialising services",
        "Loading system modules",
        "Checking configuration",
        "Initialising terminal",
        "Checking Git environment",
        "Preparing interface",
    ]

    for step in steps:
        progress(step)

    print()
    typewrite(GREEN + "  [SYSTEM] NOVA initialisation complete." + RESET)
    time.sleep(0.4)
    print()
    print(CYAN + BOLD + "  WELCOME TO NOVA." + RESET)
    print()

if __name__ == "__main__":
    boot()
