#!/usr/bin/env python3
"""Locally created: ffprobe QC check. Usage: video_qc.py video.mp4 [--expect 1080x1920] [--min-duration 3]
Exit 0 = pass, 1 = fail."""
import argparse, json, subprocess, sys
def main():
    a=argparse.ArgumentParser(); a.add_argument("input"); a.add_argument("--expect"); a.add_argument("--min-duration",type=float,default=0); x=a.parse_args()
    r=subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",x.input],capture_output=True,text=True)
    if r.returncode: print("FAIL: ffprobe cannot read file"); sys.exit(1)
    d=json.loads(r.stdout); v=[s for s in d["streams"] if s["codec_type"]=="video"]; au=[s for s in d["streams"] if s["codec_type"]=="audio"]
    dur=float(d["format"].get("duration",0)); problems=[]
    if not v: problems.append("no video stream")
    else:
        s=v[0]; print(f"video: {s['codec_name']} {s['width']}x{s['height']} {s.get('r_frame_rate')} fps")
        if x.expect and x.expect!=f"{s['width']}x{s['height']}": problems.append(f"size {s['width']}x{s['height']} != {x.expect}")
    print(f"audio: {au[0]['codec_name'] if au else 'NONE'}  duration: {dur:.2f}s  size: {int(d['format'].get('size',0))/1e6:.2f} MB")
    if not au: problems.append("no audio stream")
    if dur<x.min_duration: problems.append(f"duration {dur:.2f}s < {x.min_duration}s")
    print("FAIL: "+"; ".join(problems) if problems else "PASS"); sys.exit(1 if problems else 0)
if __name__=="__main__": main()
