# Maintainer action: workflow path guard for batch PRs

Batch submission PRs (preferred: ONE file `predictions/<handle>/predictions.json` containing a JSON list of 1-5 entries; or 1-5 slug files) require updating
`.github/workflows/validate.yml`. The Muse GitHub App cannot push workflow
files (no workflows permission), so a maintainer must apply this change.

Replace the contributor path-guard condition with logic that allows 1-5 added
files, all in the same `predictions/<handle>/` directory, and nothing else
(the preferred single `predictions.json` list file matches this pattern):

```yaml
      - name: Contributor path guard
        env:
          BASE: ${{ github.event.pull_request.base.sha }}
          LABELS: ${{ toJson(github.event.pull_request.labels.*.name) }}
        run: |
          python - <<'PY'
          import json,os,re,subprocess,sys
          changed=subprocess.check_output(['git','diff','--name-status',os.environ['BASE']+'...HEAD'],text=True).splitlines()
          labels=json.loads(os.environ['LABELS'])
          if 'maintainer' in labels: sys.exit(0)
          handles=set()
          ok=1<=len(changed)<=5
          for line in changed:
            m=re.fullmatch(r'A\tpredictions/([A-Za-z0-9-]+)/[a-z0-9]+(?:-[a-z0-9]+)*\.json',line)
            if not m: ok=False; break
            handles.add(m.group(1).lower())
          if not ok or len(handles)!=1:
            print('Contributor PRs must add 1-5 new predictions/<github-handle>/<slug>.json files, all in one handle directory, and nothing else.'); sys.exit(1)
          PY
```

Also pass added files to the deadline check in the validate step:

```yaml
      - name: Validate prediction registry
        env:
          BASE: ${{ github.event.pull_request.base.sha }}
        run: |
          ADDED_PREDICTION_FILES=$(git diff --name-only --diff-filter=A "$BASE"...HEAD -- 'predictions/*/*.json') python3 scripts/validate.py
```

Until this is applied, batch PRs with more than one file fail the path guard.
