import json
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

def log_session(features, z_scores, cli, confidence, regime, summary):
    data_dir = PROJECT_ROOT / "data" / "processed"
    data_dir.mkdir(parents=True, exist_ok=True)

    session = {
        "timestamp": datetime.now().isoformat(),
        "features": features,
        "z_scores": z_scores,
        "cli": cli,
        "confidence": confidence,
        "regime": regime,
        "summary": summary
    }

    fname = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path = data_dir / fname

    with open(path, "w") as f:
        json.dump(session, f, indent=2)

    return path