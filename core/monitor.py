import os
import shutil
import platform
from pathlib import Path

def memory_info():
    info = {}

    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, value = line.split(":", 1)
            info[key] = int(value.strip().split()[0])

        total = info["MemTotal"]
        available = info["MemAvailable"]
        used = total - available

        return {
            "total": total,
            "used": used,
            "available": available,
            "percent": round(used / total * 100, 1)
        }
    except (OSError, KeyError, ValueError):
        return None

def storage_info():
    usage = shutil.disk_usage(Path.home())

    return {
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
        "percent": round(usage.used / usage.total * 100, 1)
    }

def cpu_info():
    try:
        load = os.getloadavg()
        return {
            "cores": os.cpu_count() or 1,
            "load_1m": round(load[0], 2),
            "load_5m": round(load[1], 2),
            "load_15m": round(load[2], 2)
        }
    except (OSError, AttributeError):
        return {
            "cores": os.cpu_count() or 1,
            "load_1m": None,
            "load_5m": None,
            "load_15m": None
        }

def format_bytes(value):
    size = float(value)

    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024

    return f"{size:.1f} PB"

def snapshot():
    return {
        "device": platform.node(),
        "memory": memory_info(),
        "storage": storage_info(),
        "cpu": cpu_info()
    }

def display():
    data = snapshot()

    print("\n========== NOVA MONITOR ==========")
    print(f"Device: {data['device']}")

    memory = data["memory"]

    print("\nMEMORY")
    if memory:
        print(f"Total:     {format_bytes(memory['total'] * 1024)}")
        print(f"Used:      {format_bytes(memory['used'] * 1024)}")
        print(f"Available: {format_bytes(memory['available'] * 1024)}")
        print(f"Usage:     {memory['percent']}%")
    else:
        print("Memory information unavailable")

    storage = data["storage"]

    print("\nSTORAGE")
    print(f"Total: {format_bytes(storage['total'])}")
    print(f"Used:  {format_bytes(storage['used'])}")
    print(f"Free:  {format_bytes(storage['free'])}")
    print(f"Usage: {storage['percent']}%")

    cpu = data["cpu"]

    print("\nPROCESSOR")
    print(f"Logical cores: {cpu['cores']}")

    if cpu["load_1m"] is not None:
        print(f"Load average: {cpu['load_1m']} / "
              f"{cpu['load_5m']} / {cpu['load_15m']}")
    else:
        print("Load average unavailable")

    print("\n==================================")
