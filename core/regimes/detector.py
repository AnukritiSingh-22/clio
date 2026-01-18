def detect_regime(cli, confidence):
    if confidence < 0.3:
        return "unstable"

    if cli < 1.0:
        return "focused"
    elif cli < 2.5:
        return "strained"
    else:
        return "fragmented"