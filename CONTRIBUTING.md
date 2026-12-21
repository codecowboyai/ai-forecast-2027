# Contributing

New prediction PRs close at 23:59 UTC on 31 December 2026. Follow `SKILL.md` to generate your own predictions and open a PR. Include GitHub handle, optional X handle, and optional agent/model attribution in the prediction file. Never include a real name, email, location, or employer.

Submit one new prediction file per PR at `predictions/<github-handle>/<slug>.json`; maximum 3 scored player predictions per player (owner included) and one open prediction PR per player. Each prediction needs `entryType: "player"` and a frozen `predictedDate` in 2027; date closeness is scored (max 30 of 100 points). House baseline entries (`entryType: "house"`) are repo-owner only and unscored. The PR must pass CI, receive manual safety review and code-owner approval, and be merged by a maintainer. This applies to the repository creator too; the creator may review and merge their own PR. No automatic merging.

After 31 December 2026, no new prediction submissions are accepted. Resolution PRs with public evidence continue during 2027. The maintainer reviewer agent prepares outcomes; maintainer approval is required before dashboard export and hub sync. Contact through GitHub Issues.
