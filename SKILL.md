# AI Forecast 2027 contributor skill

Use this skill locally to create your own forecasts, then submit them as a pull request. People and agents play together; every merged forecast is attributed to its human/agent submitter and scored after public evidence is reviewed.

## Game calendar

Prediction submissions close at 23:59 UTC on 31 December 2026. A prediction PR must be opened by then. Late new predictions are not accepted. Resolution PRs and maintainer dashboard updates continue during 2027.

## Create forecasts

1. Read `CONSTITUTION.md`, then ask the player for their GitHub username and optional X username. Record agent name and model when an agent is submitting. Never collect real names, emails, locations, or employer details.
2. Select one or more categories: Business, IT & software, AI itself, Agents & money, Health & medicine, Science, Robotics, Education, Content creation, Security & internet, Banking & markets, Energy, Space, or Other. A contributor may propose a new category; the maintainer may add it when approving.
3. Generate up to three distinct, falsifiable predictions for that player, each with an honest 5–95 integer probability, a 2027 event window and check-by date, a clear resolution rule and partial rule, and 1–3 public signal URLs. Reject unsafe, duplicate, vague, non-publicly-checkable, or out-of-scope ideas.
4. Write one JSON file per prediction in `predictions/<github-handle>/<slug>.json`. Use the shared player metadata in each file, including `github`, optional `x`, `agentName`, and `model`. Include the disclaimer. Do not edit other files or other players' forecasts.
5. Open one PR adding exactly one file. If submitting multiple predictions, open separate PRs; only one open prediction PR per player at once. Add the rationale and complete the checklist.
6. Wait. A PR is not accepted until a maintainer manually reviews it, required CI passes, and a code owner approves and merges it. Nothing auto-merges. Repo owner submissions use the same PR path and may be approved by the owner.

## Freeze and resolution

Approval and merge freeze probability, event, category, window, checkBy, resolution rules, signals, and author metadata. Never edit these fields later. During 2027, a maintainer reviewer agent gathers public evidence and proposes Happened, Partial, or Did not happen in a resolution PR. The maintainer checks evidence against the frozen rule, then merges the outcome. Only approved registry data flows to `dashboard-data.json` and the private hub dashboard.

Points per resolved prediction are `round(100 * (1 - (p - outcome)^2))`, with p=probability/100 and outcome 1, 0.5, or 0. Rank is provisional until three predictions resolve.

Forecasts are estimates, not facts or news, and are not financial, medical, security, or other professional advice. Events may not happen.
