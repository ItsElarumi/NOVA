import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "config" / "modules.json"

BUILTIN_MODULES = {
    "boot": {
        "description": "Startup sequence and animation",
        "critical": True,
    },
    "core": {
        "description": "Core NOVA engine and system services",
        "critical": True,
    },
    "terminal": {
        "description": "Interactive command interface",
        "critical": True,
    },
    "security": {
        "description": "Security tools and services",
        "critical": False,
    },
    "network": {
        "description": "Network tools and services",
        "critical": False,
    },
    "cloud": {
        "description": "Cloud platform services",
        "critical": False,
    },
    "api": {
        "description": "API services and integrations",
        "critical": False,
    },
    "web": {
        "description": "Web platform services",
        "critical": False,
    },
}


def _write(data):
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    temporary = REGISTRY.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=4) + "\n")
    temporary.replace(REGISTRY)


def initialise():
    if REGISTRY.exists():
        return

    registry = {}

    for name, details in BUILTIN_MODULES.items():
        registry[name] = {
            "version": "0.3.0",
            "enabled": True,
            "description": details["description"],
            "critical": details["critical"],
        }

    _write(registry)


def load_registry():
    initialise()

    try:
        data = json.loads(REGISTRY.read_text())
    except (json.JSONDecodeError, OSError):
        raise RuntimeError("Module registry is unreadable.")

    if not isinstance(data, dict):
        raise RuntimeError("Module registry has an invalid format.")

    return data


def list_modules():
    registry = load_registry()
    result = []

    for name, details in registry.items():
        path = ROOT / name

        result.append({
            "name": name,
            "version": details.get("version", "unknown"),
            "enabled": bool(details.get("enabled", False)),
            "installed": path.is_dir(),
            "description": details.get("description", ""),
            "critical": bool(details.get("critical", False)),
        })

    return sorted(result, key=lambda item: item["name"])


def set_enabled(name, enabled):
    registry = load_registry()

    if name not in registry:
        return False, f"Unknown module: {name}"

    details = registry[name]

    if not (ROOT / name).is_dir():
        return False, f"Module directory is missing: {name}"

    if details.get("critical", False) and not enabled:
        return False, f"{name} is a critical module and cannot be disabled."

    details["enabled"] = bool(enabled)
    _write(registry)

    state = "enabled" if enabled else "disabled"
    return True, f"Module {name} {state}."


def health_report():
    report = []

    for module in list_modules():
        path = ROOT / module["name"]
        initialiser = path / "__init__.py"

        if not module["installed"]:
            state = "MISSING"
        elif not module["enabled"]:
            state = "DISABLED"
        elif initialiser.is_file():
            state = "READY"
        else:
            state = "SCAFFOLD"

        report.append({
            **module,
            "health": state,
        })

    return report
