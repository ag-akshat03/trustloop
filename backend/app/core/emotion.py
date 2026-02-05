def emotion_trend(sentiments):
    score_map = {"POSITIVE": 1, "NEGATIVE": -1}
    trend = sum(score_map.get(s["label"], 0) for s in sentiments[-3:])
    return trend < 0
