import numpy as np

def compute_keyboard_features(data):
    timestamps = np.array(data["timestamps"])
    if len(timestamps) < 2:
        return {}

    intervals = np.diff(timestamps)

    return {
        "typing_rate": len(timestamps) / (timestamps[-1] - timestamps[0]),
        "typing_variance": np.var(intervals),
        "error_rate": data["backspaces"] / max(len(timestamps), 1)
    }


def compute_mouse_features(data):
    if len(data["positions"]) < 2:
        return {}

    positions = np.array(data["positions"])
    diffs = np.linalg.norm(np.diff(positions, axis=0), axis=1)

    return {
        "mouse_activity": len(diffs),
        "mouse_entropy": np.var(diffs)
    }