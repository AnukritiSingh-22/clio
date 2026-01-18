import math

def compute_baseline_cli(features, baseline):
    """
    Compute Cognitive Load Index using z-score distance
    from baseline statistics.
    """

    z_sum = 0.0

    for k, v in features.items():
        if k not in baseline.mean:
            continue

        mean = baseline.mean[k]
        var = baseline.var.get(k, 1e-6)
        std = math.sqrt(max(var, 1e-6))

        z = (v - mean) / std
        z_sum += z * z

    return math.sqrt(z_sum)