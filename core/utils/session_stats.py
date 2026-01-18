import numpy as np

def summarize_session(cli_values, baseline_cli_mean):
    session_mean = float(np.mean(cli_values))
    delta = session_mean - baseline_cli_mean

    percent_change = (
        (delta / baseline_cli_mean) * 100
        if baseline_cli_mean != 0 else 0.0
    )

    return {
        "session_mean_cli": session_mean,
        "baseline_mean_cli": float(baseline_cli_mean),
        "percent_change": float(percent_change)
    }