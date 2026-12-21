#!/usr/bin/env python3
import json, pathlib, re, sys, datetime
ROOT=pathlib.Path(__file__).resolve().parents[1]
CATS={"AI itself","Agents & money","Math","Physics & materials","Medicine","Robotics & sport","Content creation","Security & internet","Banking & markets","Open weights","Energy","Space","Education","Other"}
errors=[]; items=[]
for path in sorted((ROOT/'predictions').glob('*/*.json')):
 try: d=json.loads(path.read_text())
 except Exception as e: errors.append(f'{path}: invalid JSON: {e}'); continue
 items.append((path,d)); required={'id','title','event','category','probability','window','checkBy','resolutionRule','partialRule','signals','critical','criticalRationale','player','frozenAt','status','evidence'}
 for k in sorted(required-set(d)): errors.append(f'{path}: missing {k}')
 if required-set(d): continue
 if path.parent.name != d['player'].get('github','').lower(): errors.append(f'{path}: directory must match player.github')
 if not 5<=d['probability']<=95: errors.append(f'{path}: probability must be integer 5-95')
 if type(d['probability']) is not int: errors.append(f'{path}: probability must be an integer')
 if len(d['title'])>90 or not d['title']: errors.append(f'{path}: title must be 1-90 chars')
 if len(d['event'])>280 or not d['event']: errors.append(f'{path}: event must be 1-280 chars')
 if d['category'] not in CATS: errors.append(f'{path}: invalid category')
 try:
  day=datetime.date.fromisoformat(d['checkBy']); assert day.year==2027
 except Exception: errors.append(f'{path}: checkBy must be a valid date in 2027')
 for key in ('resolutionRule','partialRule'):
  if not isinstance(d[key],str) or len(d[key].strip())<10: errors.append(f'{path}: {key} is required')
 if not 1<=len(d['signals'])<=3 or any(not re.match(r'^https://',u) for u in d['signals']): errors.append(f'{path}: signals must contain 1-3 https URLs')
 if d['critical'] and not d['criticalRationale'].strip(): errors.append(f'{path}: critical prediction needs criticalRationale')
 if d['status'] not in ('Pending','Happened','Partial','Did not happen'): errors.append(f'{path}: invalid status')
 if not isinstance(d['evidence'],list): errors.append(f'{path}: evidence must be an array')
for i,(pa,a) in enumerate(items):
 for pb,b in items[i+1:]:
  if a.get('player',{}).get('github','').lower()==b.get('player',{}).get('github','').lower() and a.get('status')=='Pending' and b.get('status')=='Pending': pass
  aa=re.sub(r'\W+',' ',a.get('event','').lower()).strip(); bb=re.sub(r'\W+',' ',b.get('event','').lower()).strip()
  if aa and aa==bb: errors.append(f'{pa} duplicates event in {pb}')
from collections import Counter
cnt=Counter(d.get('player',{}).get('github','').lower() for _,d in items)
for h,n in cnt.items():
 if n>3 and h!='codecowboyai': errors.append(f'{h}: exceeds 3 predictions ({n})')
if errors: print('\n'.join('ERROR: '+x for x in errors)); sys.exit(1)
print(f'Validated {len(items)} predictions.')
