#!/usr/bin/env python3
"""Render carousel slides as PNGs with Pillow."""
import sys,os
from PIL import Image,ImageDraw,ImageFont
slides=["50 APPLICATIONS.\n0 REPLIES.","The problem is\nthe first line.","Show proof.\nName the pain.","Save this.\nSend to a founder."]
out=sys.argv[1] if len(sys.argv)>1 else "demo/carousel"; os.makedirs(out,exist_ok=True)
for i,t in enumerate(slides,1):
 im=Image.new("RGB",(1080,1350),(255,255,255)); d=ImageDraw.Draw(im)
 d.rectangle([0,0,1080,18],fill=(255,106,0))
 try: f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",84)
 except: f=ImageFont.load_default()
 d.multiline_text((80,420),t,fill=(17,17,17),font=f,spacing=24)
 d.text((80,1240),f"{i}/{len(slides)}  @nobir.smm",fill=(255,106,0),font=f)
 im.save(f"{out}/slide-{i}.png")
print(f"wrote {len(slides)} slides to {out}")
