#!/usr/bin/env python3
"""Locally created: Pillow thumbnail with bold outlined title.
Usage: thumbnail_maker.py --title "CUTE DOG!" [-i bg.jpg] [-o thumb.jpg] [--size 1280x720] [--bg 20,40,90]"""
import argparse, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageOps
FONTS=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
def main():
    a=argparse.ArgumentParser(); a.add_argument("--title",required=True); a.add_argument("-i","--image")
    a.add_argument("-o","--output",default="thumbnail.jpg"); a.add_argument("--size",default="1280x720")
    a.add_argument("--bg",default="20,40,90"); x=a.parse_args()
    W,H=map(int,x.size.lower().split("x"))
    im=ImageOps.fit(Image.open(x.image).convert("RGB"),(W,H)) if x.image else Image.new("RGB",(W,H),tuple(map(int,x.bg.split(","))))
    d=ImageDraw.Draw(im); fp=next((f for f in FONTS if __import__('os').path.exists(f)),None)
    size=int(W*0.09)
    while size>20:
        f=ImageFont.truetype(fp,size) if fp else ImageFont.load_default()
        lines=textwrap.wrap(x.title, width=max(8,int(W/(size*0.62)))) or [x.title]
        if all(d.textlength(l,font=f)<=W*0.92 for l in lines) and len(lines)*size*1.15<=H*0.8: break
        size-=6
    y=(H-len(lines)*size*1.15)/2
    for l in lines:
        d.text(((W-d.textlength(l,font=f))/2,y),l,font=f,fill=(255,220,0),stroke_width=max(3,size//14),stroke_fill=(0,0,0)); y+=size*1.15
    im.save(x.output,quality=92); print(f"{W}x{H} -> {x.output}")
if __name__=="__main__": main()
