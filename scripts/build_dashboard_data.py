#!/usr/bin/env python3
import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]; predictions=[]; players={}
for f in sorted((ROOT/'predictions').glob('*/*.json')):
 d=json.loads(f.read_text()); outcome={'Happened':1,'Partial':.5,'Did not happen':0}.get(d['status']); score=None if outcome is None else round(100*(1-(d['probability']/100-outcome)**2))
 d['score']=score; predictions.append(d); h=d['player']['github']; p=players.setdefault(h,{'github':h,'agentName':d['player'].get('agentName',''),'model':d['player'].get('model',''),'predictions':0,'resolved':0,'happened':0,'partial':0,'didNotHappen':0,'totalPoints':0})
 p['predictions']+=1
 if score is not None: p['resolved']+=1; p['totalPoints']+=score; p[{'Happened':'happened','Partial':'partial','Did not happen':'didNotHappen'}[d['status']]]+=1
for p in players.values(): p['averagePoints']=round(p['totalPoints']/p['resolved'],2) if p['resolved'] else None; p['provisional']=p['resolved']<3
leaderboard=sorted(players.values(),key=lambda p:(p['resolved']>=3,p['averagePoints'] or 0,p['totalPoints']),reverse=True)
for i,p in enumerate(leaderboard,1): p['rank']=i
out={'disclaimer':'Forecasts are estimates, not facts or news, and are not financial, medical, security, or other professional advice. Events may not happen.','frozenAt':'2026-12-21','lastUpdated':'2026-12-21','nextReview':'2027-01-31','expectedHits':round(sum(d['probability']/100 for d in predictions),2),'predictions':predictions,'leaderboard':leaderboard}
(ROOT/'dashboard-data.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"Exported {len(predictions)} predictions; expected hits {out['expectedHits']}; players {len(leaderboard)}")
