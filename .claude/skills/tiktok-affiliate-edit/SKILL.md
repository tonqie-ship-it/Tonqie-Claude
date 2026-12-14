---
name: tiktok-affiliate-edit
description: Edit raw talking-head + product footage into a 9:16 TikTok affiliate video (Malay/BM) with HyperFrames, in the "TARIK JE!" style - one-word captions, neon motion graphics, punch-in zooms, colour flashes, SFX, colour grade - plus a matching thumbnail. Use when the user shares footage (often a Google Drive folder) and asks to edit it "ikut gaya video contoh", make a TikTok/affiliate video, add captions/overlays/SFX, or make a thumbnail for it.
---

# TikTok affiliate edit (HyperFrames, Bahasa Melayu)

Talk to the user in Bahasa Melayu (casual, "korang/awak"). All on-screen copy, captions and script in BM unless told otherwise. Read `/hyperframes` (contract, captions, motion, sound) before writing compositions; this skill only adds the house style and the workflow that worked.

## 0. Ask / confirm only what is missing
- Product name + real specs, price/promo, social proof (rating, % positive review, terjual, creators). Never invent claims; use only what the user gives (screenshots of the TikTok Shop page are fine). When two sources disagree (e.g. "10H" vs "sehingga 9 jam") use the safer one and say so.
- Music: HeyGen catalog needs a HeyGen API key (network secret on `api.heygen.com`, header `X-Api-Key`); else MusicGen locally, or the user's own track. Ask once; if none, deliver without and say so.
- Output name for the footage/final file.

## 1. Get the footage
- Drive connector downloads only files under 10 MB. For bigger files (DJI .MOV are 40-800 MB) download directly:
  `curl -sL -o out.MOV "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`
  Needs hosts `drive.usercontent.google.com`, `drive.google.com` allowed (environment "Tonqie-Claude (video)" has them, plus Hugging Face hosts below).
- List a folder: Drive `search_files` with `parentId = '<folderId>'`.
- Make 540p proxies + 16 kHz mono WAVs for analysis; contact sheets (`fps=1/2,scale=135:-1,drawtext=pts,tile=9x5`) to see what each second shows.

## 2. Transcribe (word timestamps)
- `pip install faster-whisper`; model `medium`, `language="ms"`, `word_timestamps=True`, an `initial_prompt` with product words. Run `scripts/transcribe.py <wav> <out.json> medium` with `HF_HUB_DISABLE_XET=1` (and `python3 -I`).
- Feed it a numpy array from `wave` (installed PyAV rejects `metadata_errors`) - already done in the script.
- Hosts needed: `huggingface.co`, `cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`, `cas-server.xethub.hf.co`, `transfer.xethub.hf.co`, `us.aws.cdn.hf.co`, `us.gcp.cdn.hf.co`, `cdn.hf.co`.
- Whisper mishears BM words (e.g. "kepip" -> KEPIT); fix by hand.

## 3. Script & cut plan (framework must be complete)
Map every beat; report the map to the user as a table:
1. **Audience / Hook (0-3 s)** - call-out line ("Mak-mak, yang mana nak...") with product visible. Frame 0 is the thumbnail: face + product, never black.
2. **Masalah** - situations + pain ("cepat sangat berpeluh").
3. **Awareness** - product as the answer ("kipas terbaru, air cooling").
4. **Consideration** - why this one: specs as a "KENAPA PILIH ...?" panel, rows appearing one per beat (icon + big value + small label). Can sit over muted demo footage.
5. **BOFU** - social proof / promo / urgency chips (e.g. "96.3% REVIEW POSITIF", "1.2K+ CREATOR CADANG", "FLASH SALE · FREE SHIPPING").
6. **CTA** - "grab dekat beg kuning", product card top-left, yellow arrow pointing down-left, closing badge held >= 2 s.

Cutting rules: drop flubbed takes ("sekejap korang"), fillers ("Ya ini kan"), off-topic bits, pauses > ~0.4 s. Cut on RMS dips (check 20 ms RMS around the cut; a half word like "per-" left at a cut is very noticeable). Target 30-40 s. Pre-cut each segment with `scripts/cut_example.sh` pattern: 1080x1920, 30 fps, x264 CRF 18, audio highpass+compressor+gain, 30-40 ms fades; B-roll and muted segments with `-an`. Check per-clip loudness (ebur128) and even out with `data-volume`.
User may ask to *mute + remove captions* for a range instead of cutting: keep the video, cut it silent, drop the caption words in that window, fill it with graphics.

## 4. Build the HyperFrames project
`npx -y hyperframes@<ver> init <name> --skip-skills --skill=hyperframes`. Generate files with a script (see `scripts/gen_example.py`):
- `index.html` (1080x1920): A-roll `<video data-has-audio>` back-to-back on lane 0; B-roll `muted` with `data-media-start` on lane 1 over the voice (J-cuts); each video inside an untimed `.cam` wrapper; camera moves on the wrapper only.
- Camera: zoom-out reveal on the hook (1.25 -> 1.0, expo.out), hard punch-ins (1.12-1.2) on sentence beats, snap zoom 1.28 + 6-step x-shake on the pain word, small snap on the product claim; B-roll 1.12 -> 1.0 push. transformOrigin "50% 30%" for faces, "50% 55%" for product.
- Flashes: full-frame radial gradient divs, `mix-blend-mode: screen`, 0.06 s in / 0.3 s out on cuts and keywords - white, orange, red (pain), icy blue (cooling), yellow (CTA).
- `compositions/captions.html` (track-kind captions): ONE word per screen, uppercase Montserrat 900 62 px, white with dark shadow + light stroke, keywords `#ffd400`; top 1150 px (bottom edge <= 1248); pop scale 0.82 -> 1 in 0.09 s; each word shows until the next word, or end+0.2 s if the gap > 0.45 s; hard `set` hide at the end.
- `compositions/overlays.html` (see `templates/overlays_example.html`): hook title rotated -7 to -8 deg ("KIPAS" white + "GANTUNG!" `#3fd0ff` neon, stroked), icon chips left column at x=120 (dark pill + cyan icon circle), red pain pill, neon arc drawn with stroke-dashoffset, gradient "AIR COOLING" text, spec panel, proof chips, CTA card/arrow/badge. Inline SVG icons, no emoji as icons. Keep text inside x 120-888, y 288-1248, off the face.
- SFX from the HyperFrames bundle (`media-use/audio/assets/sfx`): whoosh / whoosh-short (rotate) on cuts, start = cut - 0.04; pop on chips; impact-bass on hook title and pain word (start = t - 0.01); sparkle on the product claim and proof; riser so its peak (3.47 s in) lands on the CTA cut; whoosh-cinematic with `data-media-start=2.0`; ping on "beg kuning". Volumes 0.3-0.55, `data-fade-out=0.15`, one lane unless overlapping.
- Colour grade via `npx hyperframes media-treatment --selector '#v-<id>' --apply` for EVERY video (never CSS filters). House payload:
  `{"adjust":{"exposure":-0.04,"contrast":0.16,"highlights":-0.35,"shadows":0.04,"blacks":-0.1,"temperature":0.05,"vibrance":0.14,"saturation":-0.04},"wheels":{"shadows":{"hue":195,"amount":0.07,"level":0},"highlights":{"hue":35,"amount":0.06,"level":0}},"details":{"vignette":0.28}}`
  **Regenerating index.html wipes the grading - re-apply after every regen.**

## 5. Check, preview, render
- `npx hyperframes check` -> fix errors; weigh safe-zone, contrast, `line_unread` (hold >= 0.5 s + 0.3 s/word, last line >= 2 s) and text-over-face warnings. Snapshot the moments you changed and look at them.
- The Studio link is not reachable from a cloud container: preview = `render --quality draft` then a 540p H.264 copy sent with SendUserFile. Never render the final until the user says so ("Render").
- Final: `render --quality delivery` (run in background, ~10 min) -> master; plus an upload copy `-crf 19 -maxrate 12M -bufsize 24M -c:a copy` for TikTok. Measure loudness (target about -16 to -14 LUFS, peak <= -1 dB) and say it was measured, not heard.
- Commit the project (gitignore `assets/footage/`, `renders/`, `.hyperframes/`).

## 6. Thumbnail
Separate tiny HyperFrames page (`templates/thumbnail_example.html`, `data-no-timeline`): pick a full-res frame from the source (face smiling + product held up), apply the same grade with media-treatment on the `<img>`, top/bottom dark gradient, yellow call-out pill on top, big rotated two-tone title near the bottom, neon ring round the product, one spec chip. Keep text in the centre 3:4 (y 300-1600). Export with `npx hyperframes snapshot --at 0.5 --no-end -o snap` (gives 1080x1920 PNG).
