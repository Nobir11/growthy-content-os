#!/usr/bin/env python3
"""Validate storyboard JSON: shots, timing, hook, CTA, captions."""
import json,sys
def check(d):
 errs=[]; shots=d.get("shots",[])
 if len(shots)<8: errs.append(f"only {len(shots)} shots, need 8+")
 total=sum(s.get("duration",0) for s in shots)
 if not 12<=total<=60: errs.append(f"duration {total}s outside 12-60")
 if shots and shots[0].get("duration",9)>3: errs.append("hook shot over 3s")
 for i,s in enumerate(shots):
  if not s.get("visual"): errs.append(f"shot {i} missing visual")
  if not s.get("caption"): errs.append(f"shot {i} missing caption")
 if not d.get("cta"): errs.append("missing cta")
 return {"ok":not errs,"shots":len(shots),"duration":total,"errors":errs}
if __name__=="__main__":
 d=json.load(open(sys.argv[1])); print(json.dumps(check(d),indent=2)); sys.exit(0 if check(d)["ok"] else 1)
