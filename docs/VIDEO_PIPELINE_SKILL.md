# Wagly Video Pipeline

## What Wagly is

- Make videos only for Wagly, Shoaib's Facebook page about dogs for a USA audience. The bio is "Daily funny & cute dogs 🐶 Your daily dose of happiness!"

- Write everything the audience sees or hears in simple American English. Use Roman Urdu only when talking to Shoaib.

- Keep the brand warm orange and deep navy on cream, with the cute golden retriever mascot. The logo and cover are already made, so reuse them instead of generating a new identity each time.

- Read `~/workspace/wagly/LAUNCH_KIT.md` for posting times, starter captions and the first week plan before planning a batch.

## Format defaults

- Build Facebook Reels at 1080x1920, 9:16, unless Shoaib asks for another format. Keep most videos short and finishable in one sitting.

- Put the funniest or cutest moment in the first 3 seconds. Do not open with a logo, a long intro or a slow build-up.

- Burn in large, short captions, a few words at a time, with a strong outline. Keep captions and faces out of the bottom area where Facebook shows the page name and caption, and out of the right side where the like and comment buttons sit.

- Use the Wagly logo small and unobtrusive, for example a corner watermark that never covers the dog's face or the captions.

- Make thumbnails and covers read at phone size. Use one clear dog face, two to four big words at most, and the orange, navy and cream brand colours.

## Tools actually available here

- Check `~/workspace/tools/INSTALL_REPORT.md` for versions and exact commands. It was verified on this VM on 2026-12-20.

- Use system FFmpeg and FFprobe 9.1, Node 24, npm, Python 3.12 and Git as the base. FFmpeg is the simple default for assembly.

- Use the Python venv at `~/workspace/tools/venv/` for faster-whisper, Pillow, NumPy, pandas, matplotlib, SciPy, seaborn, Plotly, python-docx, openpyxl, fonttools and requests.

- Use the Node project at `~/workspace/tools/node/` for Remotion, HyperFrames, GSAP and React when a video really needs designed motion or HTML animation. Their CLIs are verified, but no full Remotion or HyperFrames render has been tested yet, so expect a first render to fetch runtime pieces and test it on a small clip first.

- Use the headless Chromium under `~/workspace/tools/browsers/` for rendering and screenshots only. It is not a desktop browser, and it needs `--no-sandbox` on this VM.

- Use the local scripts in `~/workspace/tools/scripts/`, copied to `~/workspace/wagly/scripts/`. They are simple scripts written here, not downloaded packages. `transcribe_words.py` makes word timestamps with faster-whisper, `words_to_ass.py` makes ASS captions, `thumbnail_maker.py` makes a Pillow thumbnail, and `video_qc.py` checks a finished file with ffprobe.

- Remember that no Whisper model is downloaded yet. The first real transcription downloads the chosen model, about 145 MB for base, so plan for that instead of treating it as a hang.

- Run heavy work one thing at a time. Do not run a big encode, a browser render and a transcription together on this VM.

- Keep work under `~/workspace`, which persists. Treat apt installs as ephemeral across VM replacements and re-check any system app before relying on it.

## Idea, script and assets

- Start from one clear idea that a dog lover in the USA would share. Funny, cute and genuinely heartwarming beats complicated.

- Write the hook first, then a short script or on-screen text plan in English. End the Facebook caption with an easy question or a tag-someone prompt, because comments drive reach.

- Check any dog fact or number before it goes on screen. If a claim has no reliable source, soften it or leave it out. Never invent a statistic.

- Use only original, AI generated or properly licensed assets, and keep a note of where each asset came from. Never re-upload someone else's video unedited, and do not build the page on lightly edited copies, because Facebook originality and monetization rules can kill reach or earnings.

- Never use animal cruelty, distress, dangerous pranks or fake rescue stories. Do not stage or imply a dog was abandoned, hurt or rescued when it was not.

- Avoid copyrighted music unless Facebook's own licensed library provides it at upload time. A muted or flagged Reel is worse than a simple one.

## Voice

- Prefer no voiceover when the dog moment and captions carry the video. Many Wagly Reels will work better with text, natural sound or licensed music.

- Do not present edge-tts as working voiceover here. edge-tts 7.4.2 is installed in the venv with a wrapper at `~/workspace/tools/scripts/edge_tts_run.py`, but Microsoft's speech service connection failed from this VM in testing, so retest it before promising a voice.

- Use another route when a voice is needed. Ask Shoaib to record a line, check Muse's spoken audio route, or agree on installing an offline voice such as Piper or Kokoro first. None of those offline voices is installed yet.

- Keep any narration short, warm and American in tone. Time scenes to the actual voice, never by dividing the total duration evenly.

## Assembly and captions

- Assemble with FFmpeg by default. Reach for Remotion, HyperFrames or GSAP only when the idea needs real designed animation, counters or typography that FFmpeg would make painful.

- Re-encode exact cuts instead of stream copying, so cuts land where you intend and audio stays in sync.

- Feed zoompan a plain still frame with an explicit frame count. Never feed it a looped still input, and keep zooms slow and small so the dog is never cropped out.

- Keep motion gentle and readable. Small pops and short fades suit cute dog content. Do not add effects that hide the dog or make captions hard to read.

- Generate word timings with `transcribe_words.py`, then align the script words to those timings. Captions must use the script text, never raw Whisper text, because Whisper mishears names and cute dog words.

- Build captions with `words_to_ass.py` and burn them in with FFmpeg. Check the safe zones on a real frame, not from the ASS file alone.

- Leave no silence gap longer than about 2 seconds, and no dead visual stretch. Trim tight, but let the cute payoff breathe for a beat.

- Make the thumbnail with `thumbnail_maker.py` or Pillow in the Wagly style. Look at it small before calling it done.

## Check before delivery

- Run `video_qc.py` and ffprobe on every final. Confirm 1080x1920, duration, codecs and that audio is present when it should be.

- Extract and actually look at frames across the timeline, including the first second, a caption moment and the end. Check faces, caption spelling, safe zones, watermark and colour.

- Listen or spot-check the audio when there is narration. Confirm the words match the script and there is no long silence.

- Call a video local-ready only when the file passes these checks. Local-ready is not posted, and a blocked check means not ready.

- Hand Shoaib the finished file, the ready-to-paste English caption with a few hashtags, and the suggested posting time in Pakistan time.

## Posting and the repo

- Use the launch kit slots in Pakistan time. Post around 5 to 7 PM PKT for the USA East Coast morning, or 10 to 11 PM PKT for the USA lunch scroll. The default rhythm is one post near 6 PM PKT and one near 10:30 PM PKT.

- Re-check those slots when US daylight saving changes, because the launch kit times were worked out in winter and shift by an hour in US summer.

- Leave uploading to Shoaib by default. Post or schedule on Facebook only when he explicitly asks for that, and never claim a video is posted when it is only ready locally.

- Save scripts, captions and docs under `~/workspace/wagly/` and push text files to the public GitHub repo `ranashoaibr488-wq/Wagly` on main when the work is worth keeping. Follow the GitHub connector doc and its snapshot push procedure for pushes.

- Keep large videos out of Git, since they are gitignored. Never put secrets, tokens, passwords or private details in the repo, because it is public.

## Removed from the original, and not installed

- Drop everything tied to the other channel this pipeline came from. That means its people, its page name, Urdu narration and captions, YouTube-first formats and its standing rules. Wagly is English, Facebook and dogs for the USA.

- Do not claim Blender, Krita, Inkscape, GIMP, ImageMagick, melt, SoX, rembg, OpenCV, moviepy, auto-editor, manim, bpy, Piper, a parallax animator, an SFX library, downloaded fonts, topic research venvs or a TTS CLI. None of that was verified on this VM, and several of those apps are absent here.

- Do not claim Helio TTS. No installable product with that name was found, so nothing was installed under a similar name.

- Treat those removed tools as optional later, not as a shopping list. Install one only when a real Wagly video needs it, prefer a persistent install under `~/workspace`, and verify it before writing it into this skill.

- Keep the lessons that are generally true. Voice-exact timing, script words over raw Whisper text, the zoompan still frame rule, exact cuts, frame inspection, no long silence, one heavy tool at a time, and local-ready never meaning posted.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for pushing Wagly scripts and docs to the Wagly repo.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for page work only when Shoaib explicitly asks to post, schedule or check the page.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
