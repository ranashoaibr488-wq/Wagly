#!/usr/bin/env python3
"""Locally created: words.json (from transcribe_words.py) -> ASS karaoke-style captions.
Usage: words_to_ass.py words.json [-o out.ass] [--per-line 4] [--width 1080] [--height 1920] [--font-size 64]"""
import argparse, json
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
def main():
    a=argparse.ArgumentParser(); a.add_argument("input"); a.add_argument("-o","--output",default="captions.ass")
    a.add_argument("--per-line",type=int,default=4); a.add_argument("--width",type=int,default=1080)
    a.add_argument("--height",type=int,default=1920); a.add_argument("--font-size",type=int,default=64); x=a.parse_args()
    d=json.load(open(x.input)); words=d["words"] if isinstance(d,dict) else d
    head=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {x.width}
PlayResY: {x.height}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,{x.font_size},&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,180,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines=[]
    for i in range(0,len(words),x.per_line):
        g=words[i:i+x.per_line]
        text=" ".join(r"{\k%d}%s"%(max(1,round((w["end"]-w["start"])*100)), w["word"]) for w in g)
        lines.append(f"Dialogue: 0,{ts(g[0]['start'])},{ts(g[-1]['end'])},Default,,0,0,0,,{text}")
    open(x.output,"w").write(head+"\n".join(lines)+"\n"); print(f"{len(lines)} caption lines -> {x.output}")
if __name__=="__main__": main()
