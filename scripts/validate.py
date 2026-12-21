#!/usr/bin/env python3
"""Validate the AI Forecast 2027 prediction registry.

- Exactly 18 predefined categories; no Other, no player-added categories.
- Every prediction is about AI impact on its category; aiImpact field required.
- Every prediction has a frozen predictedDate in 2027 (date closeness scored).
- entryType house = Admin baseline, one per category, unscored, owner only.
- entryType player = scored, max 5 entries per directory handle (owner included).
- ONLY player format: predictions/<handle>/predictions.json = JSON list of 1-5 entries.
  Player slug files are rejected; house baseline slug files (owner only) are exempt.
- Identity: directory = PR author handle; player.github optional (must match if present);
  player.x optional display username / anonymous; player.model REQUIRED (model or Human).
- New predictions close 2026-12-31 23:59 UTC; resolutions allowed in 2027.
"""
import collections, datetime, json, os, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
OWNER = "codecowboyai"
DEADLINE = datetime.datetime(2026, 12, 31, 23, 59, 59, tzinfo=datetime.timezone.utc)
CATS = {"Business","IT & software","AI","Health & medicine","Science","Robotics","Education","Content","Security","Banking","Energy","Space","Government & policy","Food & agriculture","Climate & environment","Transport","Work & jobs","Law & courts"}
REQUIRED = {"id","title","event","category","entryType","probability","window","predictedDate","checkBy","resolutionRule","partialRule","signals","critical","criticalRationale","aiImpact","player","frozenAt","status","evidence"}
errors, items = [], []
for path in sorted((ROOT / "predictions").glob("*/*.json")):
    try: raw = json.loads(path.read_text())
    except Exception as e: errors.append(f"{path}: invalid JSON: {e}"); continue
    # Players: ONLY predictions/<handle>/predictions.json, a JSON list of 1-5 entries.
    # House baseline slug files (single object, owner only) remain valid.
    entries = raw if isinstance(raw, list) else [raw]
    if isinstance(raw, list) and not 1 <= len(raw) <= 5:
        errors.append(f"{path}: predictions list must contain 1-5 entries ({len(raw)})")
    for d in entries:
      if not isinstance(d, dict): errors.append(f"{path}: each entry must be a JSON object"); continue
      items.append((path, d))
      missing = REQUIRED - set(d)
      for k in sorted(missing): errors.append(f"{path}: missing {k}")
      if missing: continue
      handle = path.parent.name.lower()
      gh = str(d["player"].get("github", "")).strip().lower()
      if gh and gh != handle: errors.append(f"{path}: player.github must match directory (PR author) if present")
      if d["entryType"] not in ("house", "player"): errors.append(f"{path}: entryType must be house or player")
      if d["entryType"] == "house" and handle != OWNER: errors.append(f"{path}: house entries are repo-owner only")
      if d["entryType"] == "player" and (path.name != "predictions.json" or not isinstance(raw, list)):
          errors.append(f"{path}: player predictions must be a JSON list in predictions/<handle>/predictions.json (only format; no slug files)")
      if type(d["probability"]) is not int or not 5 <= d["probability"] <= 95: errors.append(f"{path}: probability must be integer 5-95")
      if not 1 <= len(d["title"]) <= 90: errors.append(f"{path}: title must be 1-90 chars")
      if not 1 <= len(d["event"]) <= 280: errors.append(f"{path}: event must be 1-280 chars")
      if d["category"] not in CATS: errors.append(f"{path}: invalid category")
      if "proposedCategory" in d: errors.append(f"{path}: proposedCategory not allowed; categories are fixed")
      if not 20 <= len(str(d.get("aiImpact","")).strip()) <= 200: errors.append(f"{path}: aiImpact must be 20-200 chars explaining AI impact")
      if not str(d["player"].get("model","")).strip(): errors.append(f"{path}: player.model REQUIRED (model name or Human)")
      for field in ("predictedDate", "checkBy"):
          try:
              day = datetime.date.fromisoformat(d[field]); assert day.year == 2027
          except Exception: errors.append(f"{path}: {field} must be a valid date in 2027")
      if d.get("actualDate") is not None:
          try: datetime.date.fromisoformat(d["actualDate"])
          except Exception: errors.append(f"{path}: actualDate must be a valid date or null")
      if d["status"] in ("Happened", "Partial") and not d.get("actualDate"): errors.append(f"{path}: Happened/Partial requires actualDate")
      for key in ("resolutionRule", "partialRule"):
          if not isinstance(d[key], str) or len(d[key].strip()) < 10: errors.append(f"{path}: {key} is required")
      if not 1 <= len(d["signals"]) <= 3 or any(not re.match(r"^https://", u) for u in d["signals"]): errors.append(f"{path}: signals must contain 1-3 https URLs")
      if d["critical"] and not d["criticalRationale"].strip(): errors.append(f"{path}: critical prediction needs criticalRationale")
      if d["status"] not in ("Pending", "Happened", "Partial", "Did not happen"): errors.append(f"{path}: invalid status")
      if not isinstance(d["evidence"], list): errors.append(f"{path}: evidence must be an array")
# Exact copies banned per player; same event by different players allowed.
seen = {}
for path, d in items:
    norm = re.sub(r"\W+", " ", d.get("event", "").lower()).strip()
    key = (path.parent.name.lower(), norm)
    if norm and key in seen: errors.append(f"{path}: same-player duplicate of {seen[key]}")
    seen[key] = path
counts = collections.Counter(p.parent.name.lower() for p, d in items if d.get("entryType") == "player")
for handle, n in counts.items():
    if n > 5: errors.append(f"{handle}: exceeds 5 player predictions ({n})")
house_cats = collections.Counter(d["category"] for _, d in items if d.get("entryType") == "house")
for cat, n in house_cats.items():
    if n > 3: errors.append(f"house: more than 3 baseline predictions for {cat} ({n})")
if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
    added = [l for l in os.environ.get("ADDED_PREDICTION_FILES", "").splitlines() if l]
    if added and datetime.datetime.now(datetime.timezone.utc) > DEADLINE:
        errors.append("New predictions closed 2026-12-31 23:59 UTC; this PR adds new prediction file(s).")
if errors:
    print("\n".join("ERROR: " + x for x in errors)); sys.exit(1)
house = sum(1 for _, d in items if d.get("entryType") == "house")
print(f"Validated {len(items)} predictions ({house} house, {len(items)-house} player).")
