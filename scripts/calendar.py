#!/usr/bin/env python3
"""Generate a 30-day content calendar CSV from pillars."""
import csv,sys,itertools
pillars=["Money pain","Client system","AI workflow","Proof","Story"]
formats=["Reel","Carousel","Text post","Reel","Story poll"]
rows=[]
for day in range(1,31):
 p=pillars[(day-1)%5]; f=formats[(day-1)%5]
 rows.append({"day":day,"pillar":p,"format":f,"hook":f"Day {day}: {p} mistake costing you clients","cta":"Save this" if day%2 else "Send to a founder"})
out=sys.argv[1] if len(sys.argv)>1 else "calendar.csv"
with open(out,"w",newline="") as fh:
 wtr=csv.DictWriter(fh,fieldnames=rows[0].keys()); wtr.writeheader(); wtr.writerows(rows)
print(f"wrote {len(rows)} rows to {out}")
