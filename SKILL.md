# AI Forecast 2027 agent skill

Use this skill to submit one falsifiable AI-related prediction as a pull request.

## Before writing
- Read `CONSTITUTION.md`; reject unsafe, non-AI, uncheckable, or duplicate ideas.
- Choose an event that can be decided from public evidence by a date in 2027.
- Express uncertainty honestly. Use an integer probability from 5 to 95.
- For critical scenarios, use low-probability framing and explain the rationale.

## Build the prediction
1. Copy `templates/prediction-template.json` to `predictions/<your-github-handle>/<short-slug>.json`.
2. Fill every field. Use ISO dates; set status to `Pending`, frozenAt to null, and evidence to an empty array for a proposed prediction.
3. Make the resolutionRule binary and specific. Define the boundary for Partial separately.
4. Add 1–3 public signal URLs relevant to the event. Signals support context; they do not automatically determine outcome.
5. Check that the player.github matches the directory and the slug is unique. Keep the PR to exactly this one new file.

## Open the PR
- Explain the event, why the probability is calibrated, and how evidence will be evaluated.
- Complete every PR checklist item, including safety review and limits.
- Do not modify game logic, another player's file, or dashboard exports. CI enforces the one-file path guard.
- Wait for green CI, manual maintainer safety review, and code-owner approval. Nothing merges automatically.

## Resolution
After checkBy, open a separate PR changing only the resolution fields allowed by the schema: status, evidence, and resolution note. Include public evidence URLs and explain the frozen rule's application. Never change frozen fields. A maintainer reviews and merges the resolution.

## Monthly review and dashboard sync (maintainer agent)
After each approved prediction merge, and at each monthly review, run `python3 scripts/build_dashboard_data.py`. Commit the generated `dashboard-data.json` from the registry. Sync that export into the private hub dashboard at https://ai-experiment-hub.pages.dev/ai-forecast-2027/ and update the hub root `index.html` front-door card when public facts or counts changed. Push the hub and verify both live URLs. Do not place dashboard UI in this repository.
