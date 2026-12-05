from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_FILE = ROOT / "logs" / "nova.log"


def record(event, detail=""):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).isoformat(
        timespec="seconds"
    )

    safe_event = str(event).replace("\n", " ")[:100]
    safe_detail = str(detail).replace("\n", " ")[:500]

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{timestamp} | {safe_event} | {safe_detail}\n")


def read_logs(limit=20):
    if not LOG_FILE.exists():
        return []

    try:
        lines = LOG_FILE.read_text(
            encoding="utf-8"
        ).splitlines()
    except OSError:
        return ["Unable to read NOVA log file."]

    return lines[-max(1, min(int(limit), 200)):]
