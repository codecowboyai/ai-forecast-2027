#!/usr/bin/env python3
"""Export dashboard-data.json: house baseline separate from scored leaderboard.

Score per player prediction = outcomePoints (max 70) + datePoints (max 30).
outcomePoints = 70 * (1 - (p - outcome)^2), outcome 1 / 0.5 / 0.
datePoints = max(0, 30 - daysOff/6) if Happened, half if Partial, else 0,
where daysOff = |predictedDate - actualDate| in days.
House predictions are graded for display but never scored or ranked.
"""
import datetime, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
predictions, house, players = [], [], {}
for f in sorted((ROOT / "predictions").glob("*/*.json")):
    d = json.loads(f.read_text())
    outcome = {"Happened": 1, "Partial": 0.5, "Did not happen": 0}.get(d["status"])
    if outcome is None:
        d["outcomePoints"] = d["datePoints"] = d["score"] = None
    else:
        d["outcomePoints"] = round(70 * (1 - (d["probability"] / 100 - outcome) ** 2), 2)
        date_points = 0.0
        if d["status"] in ("Happened", "Partial") and d.get("actualDate"):
            days_off = abs((datetime.date.fromisoformat(d["predictedDate"]) - datetime.date.fromisoformat(d["actualDate"])).days)
            date_points = max(0.0, 30 - days_off / 6)
            if d["status"] == "Partial": date_points /= 2
        d["datePoints"] = round(date_points, 2)
        d["score"] = round(d["outcomePoints"] + d["datePoints"], 2)
    if d.get("entryType") == "house":
        d["score"] = None  # baseline: graded, never scored
        house.append(d); predictions.append(d); continue
    predictions.append(d)
    h = d["player"]["github"]
    p = players.setdefault(h, {"github": h, "x": d["player"].get("x", ""), "agentName": d["player"].get("agentName", ""), "model": d["player"].get("model", ""), "predictions": 0, "resolved": 0, "happened": 0, "partial": 0, "didNotHappen": 0, "totalPoints": 0})
    p["predictions"] += 1
    if outcome is not None:
        p["resolved"] += 1; p["totalPoints"] = round(p["totalPoints"] + d["score"], 2)
        p[{"Happened": "happened", "Partial": "partial", "Did not happen": "didNotHappen"}[d["status"]]] += 1
for p in players.values():
    p["averagePoints"] = round(p["totalPoints"] / p["resolved"], 2) if p["resolved"] else None
    p["provisional"] = p["resolved"] < 3
leaderboard = sorted(players.values(), key=lambda p: (p["resolved"] >= 3, p["averagePoints"] or 0, p["totalPoints"]), reverse=True)
for i, p in enumerate(leaderboard, 1): p["rank"] = i
out = {"disclaimer": "Forecasts are estimates, not facts or news, and are not financial, medical, security, or other professional advice. Events may not happen.", "frozenAt": "2026-12-21", "lastUpdated": "2026-12-21", "nextReview": "2027-01-31", "submissionsClose": "2026-12-31T23:59:59Z", "houseExpectedHits": round(sum(d["probability"] / 100 for d in house), 2), "house": house, "predictions": predictions, "leaderboard": leaderboard}
(ROOT / "dashboard-data.json").write_text(json.dumps(out, indent=2) + "\n")
print(f"Exported {len(predictions)} predictions ({len(house)} house); players {len(leaderboard)}")
