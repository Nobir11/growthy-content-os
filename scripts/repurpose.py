#!/usr/bin/env python3
"""Split one script into platform variants (skeleton, agent fills voice)."""
import sys,json
text=open(sys.argv[1]).read() if len(sys.argv)>1 else "Hook. Pain. System. Proof. CTA."
lines=[l.strip() for l in text.replace(". ",".\n").splitlines() if l.strip()]
print(json.dumps({"reel_script":lines,"linkedin":"\n\n".join(lines),"threads":lines[:5],"x":lines[0][:240],"carousel_slides":lines[:7],"caption":lines[0]+" Save this."},indent=2))
