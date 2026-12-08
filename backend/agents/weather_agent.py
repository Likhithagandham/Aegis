"""Weather Agent: turns severity + rainfall into a risk level per village.

Pure function: no I/O, no AI model.
Score = base severity (Critical 3, Severe 2, Moderate 1)
        + 1 if 24h rainfall >= 150 mm
        + 1 more if that rain is forecast to worsen.
Level: score >= 4 Critical, 2-3 Severe, otherwise Moderate.
"""

BASE_SCORE = {"Critical": 3, "Severe": 2, "Moderate": 1}
RANK = {"Critical": 0, "Severe": 1, "Moderate": 2}
HEAVY_RAIN_MM = 150


def _level(score: int) -> str:
    if score >= 4:
        return "Critical"
    return "Severe" if score >= 2 else "Moderate"


def run_weather_agent(emergency: dict, villages: list[dict], weather: dict) -> dict:
    assessments = []
    for v in villages:
        rain = weather["rainfall_mm_24h"].get(v["id"], 0)
        score = BASE_SCORE.get(v["severity"], 1)
        reasons = [f"Reported severity: {v['severity']}"]
        if rain >= HEAVY_RAIN_MM:
            score += 1
            reasons.append(f"Heavy rainfall: {rain} mm in 24h")
            if weather.get("worsening"):
                score += 1
                reasons.append("Rain forecast to worsen")
        assessments.append({
            "village_id": v["id"],
            "village_name": v["name"],
            "risk_score": score,
            "risk_level": _level(score),
            "reasons": reasons,
        })

    levels = [a["risk_level"] for a in assessments]
    return {
        "emergency_id": emergency["id"],
        "overall_risk": min(levels, key=RANK.get) if levels else "Moderate",
        "assessments": assessments,
        "urgent_village_ids": [a["village_id"] for a in assessments if a["risk_level"] == "Critical"],
        "forecast": weather.get("forecast"),
        "data_source": weather.get("source", "Simulated"),
    }