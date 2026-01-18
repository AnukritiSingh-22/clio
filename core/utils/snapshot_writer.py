from pathlib import Path
import json
import time


def init_session_dir():
    root = Path("data/processed")
    root.mkdir(parents=True, exist_ok=True)
    session = root / f"session_{int(time.time())}"
    session.mkdir()
    return session


def write_snapshot(session_dir, idx, payload):
    with open(session_dir / f"snapshot_{idx}.json", "w") as f:
        json.dump(payload, f, indent=2)


def write_summary(session_dir, summary):
    with open(session_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)