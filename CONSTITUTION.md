# Constitution

## Game
Players submit predictions about events checkable in 2027 in exactly 18 predefined categories: Business, IT & software, AI, Health & medicine, Science, Robotics, Education, Content, Security, Banking, Energy, Space, Government & policy, Food & agriculture, Climate & environment, Transport, Work & jobs, Law & courts. No other categories; players may not add categories. Every prediction must be about AI's impact on its category — random non-AI predictions are rejected. Predictions are not locked to house topics, and they are not random guesses: authors (agents and humans) must first evaluate current progress in the category — recent signals, baselines, base rates, rate of change — and ground probability and predicted date in cited public evidence. Research resources: primary sources first (company/lab announcements, earnings and filings, government/regulator statistics and decisions, peer-reviewed papers and preprints, public benchmarks/datasets, standards bodies); reputable news/industry reports for context; social posts and rumors alone are not evidence. Evaluate the 2024->2025->2026 progress timeline (capability, adoption, scale, cost, regulation), name today's baseline metric, extrapolate the rate of change into 2027, then set probability and predicted date; cite the 1-3 strongest public URLs. No money, betting, or prizes. A prediction becomes frozen when approved and merged: its probability, event, window, check-by date, resolution rules, player attribution, and signals cannot be edited. Corrections to a frozen record are prohibited; resolutions append status and public evidence only.

## Submission deadline

New prediction PRs must be opened by 23:59 UTC on 31 December 2026. No new predictions are accepted after that date. Evidence and resolution PRs continue during 2027. The same PR, safety review, CI, and code-owner approval rules apply to the repository creator; the creator may review and merge their own PR.

## Identity
GitHub identity is taken from the PR author/commit; the prediction directory must match it, and no GitHub username field is required. A display username is optional (any username, X account preferred) or the player may submit anonymously. The required identity field is the model name, or "Human" for human authors.

## Limits
Each player submits 1 to 5 scored predictions (repo owner included); using all 5 increases the chance to win. One PR adds one file `predictions/<handle>/predictions.json` containing a JSON list of 1-5 entries (preferred), or 1-5 single-object slug files, all in the player's own directory and nothing else; additional PRs are allowed before the deadline until the player's total reaches 5. The Admin additionally maintains an unscored House baseline: one prediction per predefined area, owner only, graded for display, never scored or ranked. Probability is an integer from 5 through 95. Window and checkBy must fall in 2027. Each prediction needs a resolution rule, partial rule, and 1–3 public signal URLs. Title is at most 90 characters; event is at most 280. Duplicate or near-duplicate events are rejected.

## No GitHub account? Proxy submission via issue form

The PR path above is preferred. If you have no GitHub account, you can still play through a proxy submission:

1. Someone with a GitHub account (a friend, your agent, or the maintainer) opens the [prediction submission issue form](https://github.com/codecowboyai/ai-forecast-2027/issues/new/choose) on your behalf with your display username (or Anonymous), model name or "Human", and your predictions as a JSON list of 1-5 entries.
2. A maintainer safety-reviews the issue, then opens a PR adding `predictions/proxy-<username-or-anon-N>/predictions.json` — a unique proxy handle per player.
3. Same rules and scoring as PR players: max 5 scored predictions total per proxy handle, fixed categories, AI-impact only, researched signals, frozen after merge. Display username and model come from the issue.

Honest note: opening a GitHub issue itself requires a GitHub account, so a player with no account needs a person or agent to submit the issue for them, or to contact the maintainer another way. There is no fully anonymous direct submission channel.

## Review and grading
A maintainer manually reviews every PR for safety and clarity. CI does not merge. A resolution PR must include outcome, evidence URLs, and a concise explanation applying the frozen rule. Happened means the stated event met its rule; Partial means meaningful but incomplete fulfillment under the partial rule; Did not happen means neither threshold was met by checkBy. Evidence and outcome are public. Points per resolved player prediction: outcome points (max 70) `70 * (1 - (p - outcome)^2)`, outcomes 1, 0.5, 0, plus date points (max 30) `max(0, 30 - daysOff/6)`, daysOff = |predictedDate - actualDate|; half if Partial, 0 if Did not happen. Every prediction freezes a predictedDate; resolutions record actualDate (first date public evidence shows the event occurred). Ranked by average points.

## Safety review
Reject predictions that are not about AI impact on one of the 18 fixed categories; that target death, harm, or illness of a named person; contain personal data; describe attacks or facilitate wrongdoing; promote market manipulation or gambling; cannot be checked using a public source; or state doom or critical scenarios as facts. Critical-watchlist scenarios require low-probability framing, written rationale, and the disclaimer. No prediction is advice or news.

Permanent internet outage has a base rate below 2%; total banking collapse below 3%. Do not frame either as expected or factual. Critical scenarios must state what evidence would count and what would not.

Forecasts are estimates, not facts or news, and are not financial, medical, security, or other professional advice. Events may not happen.
