import os
import json
import platform
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "settings.json"

DEFAULT_CONFIG = {
    "name": "NOVA",
    "version": "0.1.0",
    "creator": "Elarumi",
    "github": "https://github.com/ItsElarumi",
    "environment": "Termux",
    "modules": [
        "core",
        "terminal",
        "security",
        "network",
        "cloud",
        "api",
        "web"
    ]
}

def load_config():
    CONFIG.parent.mkdir(parents=True, exist_ok=True)

    if not CONFIG.exists():
        CONFIG.write_text(
            json.dumps(DEFAULT_CONFIG, indent=4)
        )

    return json.loads(CONFIG.read_text())

def system_info():
    return {
        "platform": platform.system(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "device": platform.node()
    }

def git_info():
    try:
        branch = subprocess.check_output(
            ["git", "-C", str(ROOT), "branch", "--show-current"],
            stderr=subprocess.DEVNULL,
            text=True
        ).strip()

        remote = subprocess.check_output(
            ["git", "-C", str(ROOT), "remote", "get-url", "origin"],
            stderr=subprocess.DEVNULL,
            text=True
        ).strip()

        return {
            "initialized": True,
            "branch": branch,
            "remote": remote
        }

    except subprocess.CalledProcessError:
        return {
            "initialized": False,
            "branch": None,
            "remote": None
        }

def get_modules():
    modules = [
        p.name for p in ROOT.iterdir()
        if p.is_dir() and p.name not in {
            ".git", "__pycache__"
        }
    ]
    return sorted(modules)

def status():
    return {
        "config": load_config(),
        "system": system_info(),
        "github": git_info(),
        "modules": get_modules()
    }
