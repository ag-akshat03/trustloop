def decide_action(low_conf, repeated, emotion_rising, drift):
    if emotion_rising or repeated:
        return "ESCALATE"
    if low_conf or drift:
        return "CLARIFY"
    return "RESPOND"
