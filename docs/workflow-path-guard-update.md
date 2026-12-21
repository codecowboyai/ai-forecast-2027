# Maintainer action: workflow path guard for one-file player PRs

Player submission PRs (exactly ONE file `predictions/<handle>/predictions.json` containing a JSON list of 1-5 entries — the only player format) require updating
`.github/workflows/validate.yml`. The Muse GitHub App cannot push workflow
files (no workflows permission), so a maintainer must apply this change.

Replace the contributor path-guard condition with logic that allows exactly
one added file, `predictions/<handle>/predictions.json`, and nothing else:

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
          ok=len(changed)==1
          for line in changed:
            m=re.fullmatch(r'A\tpredictions/([A-Za-z0-9-]+)/predictions\.json',line)
            if not m: ok=False; break
            handles.add(m.group(1).lower())
          if not ok or len(handles)!=1:
            print('Contributor PRs must add exactly one new predictions/<github-handle>/predictions.json file and nothing else.'); sys.exit(1)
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

Until this is applied, the existing guard may reject or mis-handle one-file list PRs; validator already enforces the one-file rule.
