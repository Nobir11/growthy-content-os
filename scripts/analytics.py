#!/usr/bin/env python3
"""Diagnose reel metrics: sends/reach, skip, save rate."""
import json,sys
d=json.load(open(sys.argv[1])) if len(sys.argv)>1 else {"views":55,"sends":0,"saves":0,"skip_rate":90.7,"watch_s":2}
v=max(d["views"],1)
diag=[]
if d["sends"]/v<0.01: diag.append("sends/reach under 1%: not send-worthy, name one person it is for")
if d.get("skip_rate",0)>80: diag.append("skip over 80%: first frame lacks pain+contrast")
if d["saves"]/v<0.01: diag.append("saves weak: add a checklist/framework payoff")
print(json.dumps({"metrics":d,"sends_per_reach":round(d["sends"]/v,4),"diagnosis":diag or ["healthy, double down"]},indent=2))
