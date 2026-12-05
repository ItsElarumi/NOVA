import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def execute(*args):
    try:
        result = subprocess.run(
            ["git", "-C", str(ROOT), *args],
            capture_output=True,
            text=True,
            timeout=60
        )

        return {
            "success": result.returncode == 0,
            "output": result.stdout.strip(),
            "error": result.stderr.strip()
        }

    except FileNotFoundError:
        return {
            "success": False,
            "output": "",
            "error": "Git is not installed"
        }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": "",
            "error": "Git operation timed out"
        }

def status():
    return execute("status")

def pull():
    return execute("pull", "--ff-only")

def push():
    return execute("push")

def log():
    return execute("log", "-5", "--oneline")

def remotes():
    return execute("remote", "-v")

def branches():
    return execute("branch", "-a")

def publish():
    return execute("push", "-u", "origin", "main")
