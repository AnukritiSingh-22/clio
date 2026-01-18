import numpy as np

def compute_session_insights(session_cli, session_regimes, baseline):
    """
    Generate session-level insights using CLI history,
    regime distribution, and learned baseline.
    """

    cli_array = np.array(session_cli)

    insights = {}

    # --- Basic statistics ---
    insights["session_mean_cli"] = float(cli_array.mean()) if len(cli_array) else 0.0
    insights["session_max_cli"] = float(cli_array.max()) if len(cli_array) else 0.0
    insights["session_min_cli"] = float(cli_array.min()) if len(cli_array) else 0.0

    # --- Regime distribution ---
    total = len(session_regimes)
    insights["focused_percent"] = (
        session_regimes.count("focused") / total * 100 if total else 0.0
    )
    insights["strained_percent"] = (
        session_regimes.count("strained") / total * 100 if total else 0.0
    )
    insights["fragmented_percent"] = (
        session_regimes.count("fragmented") / total * 100 if total else 0.0
    )

    # --- Baseline context ---
    insights["baseline_features"] = {
        k: float(v) for k, v in baseline.mean.items()
    }

    # --- Interpretation ---
    if insights["strained_percent"] > 40:
        insights["interpretation"] = "High sustained cognitive strain detected."
    elif insights["fragmented_percent"] > 40:
        insights["interpretation"] = "Frequent context switching and fragmentation detected."
    else:
        insights["interpretation"] = "Stable and focused cognitive pattern."

    return insights