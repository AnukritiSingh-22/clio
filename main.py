import os
import time
import argparse
import subprocess

from core.sensors.keyboard import collect_keyboard_features
from core.sensors.mouse import collect_mouse_features
from core.sensors.camera import collect_camera_features
from core.sensors.microphone import collect_microphone_features

from core.model.baseline import BaselineModel
from core.utils.baseline_cli import compute_baseline_cli
from core.regimes.detector import detect_regime
from core.utils.session_insights import compute_session_insights
from core.utils.snapshot_writer import (
    init_session_dir,
    write_snapshot,
    write_summary
)

# ------------------ ARGUMENTS ------------------
parser = argparse.ArgumentParser()
parser.add_argument("--duration", type=int, default=300)
parser.add_argument("--interval", type=int, default=20)
parser.add_argument("--camera", action="store_true")
parser.add_argument("--mic", action="store_true")
parser.add_argument("--no-ui", action="store_true")
args = parser.parse_args()

# ------------------ START ------------------
print("\nCLIO — Cognitive Load Inference System")
print("Backend session started\n")

# init_session_dir returns Path
session_dir = init_session_dir()
session_id = session_dir.name

# tell frontend which session is active
active_session_file = os.path.join("data", "processed", "active_session.txt")
with open(active_session_file, "w") as f:
    f.write(session_id)

baseline = BaselineModel(alpha=0.2)

session_cli = []
session_regimes = []

start_time = time.time()
snapshot_index = 0

# ------------------ MAIN LOOP ------------------
while time.time() - start_time < args.duration:
    snapshot_start = time.time()

    features = {}
    features.update(collect_keyboard_features(1))
    features.update(collect_mouse_features(1))

    if args.camera:
        features.update(collect_camera_features(1))

    if args.mic:
        features.update(collect_microphone_features(1))

    # update baseline
    baseline.update(features)

    # compute metrics
    cli = compute_baseline_cli(features, baseline)
    confidence = max(0.0, 1.0 - abs(cli) / 6.0)
    regime = detect_regime(cli, confidence)

    session_cli.append(cli)
    session_regimes.append(regime)

    # ✅ CORRECT SNAPSHOT FORMAT
    snapshot = {
        "timestamp": time.time(),
        "features": features,
        "cli": cli,
        "confidence": confidence,
        "regime": regime
    }

    write_snapshot(session_dir, snapshot_index, snapshot)

    print(
        f"[{snapshot_index}] "
        f"CLI={cli:.2f} | Conf={confidence:.2f} | Regime={regime}",
        flush=True
    )

    snapshot_index += 1

    elapsed = time.time() - snapshot_start
    if elapsed < args.interval:
        time.sleep(args.interval - elapsed)

# ------------------ SUMMARY ------------------
summary = compute_session_insights(session_cli, session_regimes, baseline)
write_summary(session_dir, summary)

print("\nSession finished.")
print("Saved to:", session_dir)

# ------------------ AUTO-LAUNCH FRONTEND ------------------
if not args.no_ui:
    print("\nLaunching CLIO Dashboard...")
    subprocess.Popen(
        ["streamlit", "run", "ui/dashboard/app.py"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )