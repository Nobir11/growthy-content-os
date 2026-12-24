#!/usr/bin/env python3
"""Score a hook 0-100: pain, number, specificity, curiosity, brevity."""
import sys,re,json
def score(h):
 s=0; notes=[]
 if re.search(r"\d",h): s+=20
 else: notes.append("add a number")
 pain=["client","money","job","reply","enquiry","sales","views","followers","boost","dm","lead","revenue","ghost"]
 if any(p in h.lower() for p in pain): s+=25
 else: notes.append("name a money/client/job pain")
 if len(h.split())<=9: s+=20
 else: notes.append("cut to 9 words or fewer")
 if any(x in h.lower() for x in ["why","because","stop","never","mistake","wrong","secret","truth"]): s+=20
 else: notes.append("add tension: why/stop/mistake")
 if re.search(r"[A-Z]{3,}",h) or "?" in h: s+=15
 else: notes.append("add contrast or a question")
 return {"hook":h,"score":s,"verdict":"ship" if s>=75 else "rewrite","fixes":notes}
if __name__=="__main__":
 print(json.dumps(score(" ".join(sys.argv[1:]) or "50 applications. 0 replies. Why?"),indent=2))
