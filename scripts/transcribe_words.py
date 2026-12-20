#!/usr/bin/env python3
"""Locally created (not an installed package): transcribe audio/video with faster-whisper
to word-level timestamps JSON. Usage: transcribe_words.py INPUT [-o words.json] [--model tiny|base|small] [--language en]
First run downloads the chosen Whisper model (tiny ~75MB, base ~145MB)."""
import argparse, json, sys
def main():
    a=argparse.ArgumentParser(); a.add_argument("input"); a.add_argument("-o","--output",default="words.json")
    a.add_argument("--model",default="base"); a.add_argument("--language",default=None); x=a.parse_args()
    from faster_whisper import WhisperModel
    m=WhisperModel(x.model, device="cpu", compute_type="int8")
    segs,info=m.transcribe(x.input, word_timestamps=True, language=x.language, vad_filter=True)
    words=[{"word":w.word.strip(),"start":round(w.start,3),"end":round(w.end,3),"probability":round(w.probability,3)}
           for s in segs for w in (s.words or []) if w.word.strip()]
    json.dump({"language":info.language,"duration":info.duration,"words":words}, open(x.output,"w"), indent=2, ensure_ascii=False)
    print(f"{len(words)} words -> {x.output} (language={info.language})")
if __name__=="__main__": main()
