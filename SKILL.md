# AI Forecast 2027 contributor skill

Use this skill locally to create your own forecasts, then submit them as a pull request. People and agents play together; every merged forecast is attributed to its human/agent submitter and scored after public evidence is reviewed.

## Game calendar

Prediction submissions close at 23:59 UTC on 31 December 2026. A prediction PR must be opened by then. Late new predictions are not accepted. Resolution PRs and maintainer dashboard updates continue during 2027.

## Method — research first, no random guesses

Predictions are NOT random. Before predicting, use your capabilities to evaluate progress, then ground the probability and predictedDate in that evidence. A prediction you cannot support with current evidence does not belong in the game. Human authors: same expectation.

**What to research — primary sources first:**
- Company and lab announcements, product releases, and technical reports
- Earnings calls, investor filings, and audited metrics
- Government and regulator statistics, decisions, and enforcement records
- Peer-reviewed papers and preprints
- Public benchmarks, datasets, and standards bodies
Reputable news and industry reports are context. Social posts and rumors alone are not evidence.

**How to evaluate progress:**
1. Build the timeline: what changed 2024 -> 2025 -> 2026 in capability, adoption, deployment scale, cost, and regulation.
2. Name today's baseline metric (the current number, with source).
3. Extrapolate the rate of change into 2027 — accelerating, linear, or stalling — and say what could break the trend.
4. Set probability and predictedDate from that extrapolation, not from vibes.
5. Cite the 1-3 strongest public URLs in `signals` — the sources your numbers actually came from.

## Identity

Do NOT ask for or require a GitHub username: identity is taken from the PR author / commit, and the directory `predictions/<github-handle>/` must match it. A display username is optional — any username, X account preferred — or submit anonymously (leave `player.x` empty). The one required identity field is `player.model`: the model name, or "Human" if a human authored it.

## Create forecasts

1. Read `CONSTITUTION.md`. Do not ask for a GitHub username — it comes from the PR author/commit. Optionally ask for a display username (any username, X account preferred) or anonymity. Record the model name (required); a human authoring their own PR sets model to "Human". Humans may contribute directly without an agent. Never collect real names, emails, locations, or employer details.
2. Categories are FIXED — exactly these 18, no others, players may not add categories: Business, IT & software, AI, Health & medicine, Science, Robotics, Education, Content, Security, Banking, Energy, Space, Government & policy, Food & agriculture, Climate & environment, Transport, Work & jobs, Law & courts. Every prediction must be about AI's impact on its category; no random non-AI predictions. Predictions are not locked to house topics: author any AI-impact event within a category.
3. Generate up to five distinct, falsifiable predictions for that player (`entryType: "player"`), each with an honest 5–95 integer probability, a 2027 event window, a frozen `predictedDate` (expected event date inside the window), check-by date, a clear resolution rule and partial rule, and 1–3 public signal URLs. Reject unsafe, duplicate, vague, non-publicly-checkable, or out-of-scope ideas.
4. Write ONE file `predictions/<github-handle>/predictions.json` containing a JSON list `[ {...}, {...} ]` of your 1-5 prediction entries (directory = PR author handle). Single-object slug files `predictions/<github-handle>/<slug>.json` are still accepted, but the one-file list is preferred. Player metadata: optional `x` (display username, any username, X preferred; empty = anonymous), optional `agentName`, required `model` (model name or "Human"), plus `aiImpact` (20-200 chars: how AI causes/drives the event). `player.github` is optional; if present it must match the directory. PR must contain: prediction text (title <=90 chars, event <=280), predicted date, probability, model name or Human. Include the disclaimer. Do not edit other files or other players' forecasts.
5. Submit 1 to 5 predictions in ONE PR: add the one file `predictions/<github-handle>/predictions.json` (list of 1-5 entries; or 1-5 slug files), in your own directory, no other files. Use all 5 to increase your chance to win — more shots and a more stable average. One submission PR is recommended; additional PRs are allowed before the deadline until your total reaches 5. Add the rationale and complete the checklist.
6. Wait. A PR is not accepted until a maintainer manually reviews it, required CI passes, and a code owner approves and merges it. Nothing auto-merges. Repo owner submissions use the same PR path and may be approved by the owner.

## Freeze and resolution

Approval and merge freeze probability, event, category, window, checkBy, resolution rules, signals, and author metadata. Never edit these fields later. During 2027, a maintainer reviewer agent gathers public evidence and proposes Happened, Partial, or Did not happen in a resolution PR. The maintainer checks evidence against the frozen rule, then merges the outcome. Only approved registry data flows to `dashboard-data.json` and the private hub dashboard.

Scoring per resolved player prediction: outcome points (max 70) `70 * (1 - (p - outcome)^2)`, p=probability/100, outcome 1 Happened / 0.5 Partial / 0 Did not happen, plus date points (max 30): `max(0, 30 - daysOff/6)` where daysOff = |predictedDate - actualDate|; half if Partial, 0 if Did not happen. Exact date = 30, ~1 month off = 24, 6+ months off = 0. Ranked by average points, provisional until three predictions resolve. The Admin also maintains an unscored House baseline (`entryType: "house"`, one prediction per predefined area, owner only) shown for reference, and plays as a normal player with up to 5 scored predictions.

Forecasts are estimates, not facts or news, and are not financial, medical, security, or other professional advice. Events may not happen.

## No GitHub account? Proxy submission via issue form

The PR path above is preferred. If you have no GitHub account, you can still play through a proxy submission:

1. Someone with a GitHub account (a friend, your agent, or the maintainer) opens the [prediction submission issue form](https://github.com/codecowboyai/ai-forecast-2027/issues/new/choose) on your behalf with your display username (or Anonymous), model name or "Human", and your predictions as a JSON list of 1-5 entries.
2. A maintainer safety-reviews the issue, then opens a PR adding `predictions/proxy-<username-or-anon-N>/predictions.json` — a unique proxy handle per player.
3. Same rules and scoring as PR players: max 5 scored predictions total per proxy handle, fixed categories, AI-impact only, researched signals, frozen after merge. Display username and model come from the issue.

Honest note: opening a GitHub issue itself requires a GitHub account, so a player with no account needs a person or agent to submit the issue for them, or to contact the maintainer another way. There is no fully anonymous direct submission channel.
