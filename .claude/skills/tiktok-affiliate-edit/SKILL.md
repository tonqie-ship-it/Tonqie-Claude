---
name: tiktok-affiliate-edit
description: Edit raw talking-head or product footage into a 9:16 TikTok affiliate video (Malay/BM) with HyperFrames, in one of two house styles - "TARIK JE!" kinetic (one-word captions, neon motion graphics, punch-ins, flashes) or the soft aesthetic style (script title + spec pills, called by the user "style tali pinggang / perfume / telekung") - plus colour grade, SFX, music, a matching thumbnail and hashtags. Use when the user shares footage (often a Google Drive folder) and asks to edit it "ikut gaya video contoh", make a TikTok/affiliate video, add captions/overlays/SFX, or make a thumbnail for it.
---

# TikTok affiliate edit (HyperFrames, Bahasa Melayu)

Talk to the user in Bahasa Melayu (casual, "korang/awak"). All on-screen copy, captions and script in BM unless told otherwise. Read `/hyperframes` (contract, captions, motion, sound) before writing compositions; this skill only adds the house style and the workflow that worked.

## User preferences (learned, keep applying)
- **No text in the middle of the frame.** Spec/claim text lives in a small band (top under the title, or lower third y ~990-1250 when a face sits under the title). Never over the face.
- **No "beg kuning" text on screen** (it may stay in the voice). CTA pill = promo + "pilih warna" etc.
- **Keep every word inside x 130-950, y 260 and below (1080x1920).** After posting, TikTok crops up to ~108 px off each side on tall phones and covers the top ~240 px with its tabs; the user got text cut off ("text banyak terkeluar dari frame bila aku post") from a column at x 640-1060, y 140. Never wave away the check's `outside_safe_zone` warnings on the sides. If the head leaves no room above it, `plastik-replus/tools/headroom.py` moves the picture down and stretches only the wall above the head. Check with a snapshot whose outer 108 px and top 240 px are darkened. Same for thumbnails. Text low in the frame must end by y 1245 and, there, stay left of x ~785 (caption, product link and icons cover the rest): one line at a time, title then pill (`steel-mud/tools/overlays.py`). Run `hyperframes check` and get to zero TikTok `outside_safe_zone` warnings before sending any preview.
- **Outdoor talking footage that already looks right keeps its original colour** ("pastikan color footage ikut original file"): no grade, no local contrast, no saturation, only mild sharpening; grade just the b-roll. Compare with the source in numbers before sending.
- **CTA must be complete** ("cta tak cukup ayat"): use the full closing take (buat pilihan, grab, combo, why), end on a second of smile, do not trim it to one line.
- Preview first, always; final only on "Render" / "Render final". Usual follow-ups: "Buat thumbnail", "hashtag" - offer both after the final.
- Style names the user uses: "style tali pinggang" = "style perfume" = "style telekung" = the aesthetic style (section 4b). "Ikut gaya video contoh" / kipas gantung = TARIK JE style (section 4).
- "Buat 2 video utk footage ni" = two different edits from one file (e.g. aesthetic unboxing + "1 kipas, 3 cara guna" how-to), different hooks/thumbnails.
- When the user sends product-page screenshots, put those real specs into the pills/thumbnail chip (keep conditions, e.g. "sampai 10 jam (gear rendah)"). Leave promos ("Beli 2 percuma hadiah", warranty) out unless asked - they expire - and say so. Promos the creator *says* on camera may be used, but remind the user to check they are still active.
- Do not put brand names Whisper is unsure of on screen (e.g. "sailor" = seller?); ask or leave generic ("Tuala Mandi").

## 0. Ask / confirm only what is missing
- Product name + real specs, price/promo, social proof (rating, % positive review, terjual, creators). Never invent claims; use only what the user gives (screenshots of the TikTok Shop page are fine). When two sources disagree (e.g. "10H" vs "sehingga 9 jam") use the safer one and say so.
- Music: HeyGen catalog needs a HeyGen API key (network secret on `api.heygen.com`, header `X-Api-Key`); else MusicGen locally, or the user's own track. Ask once; if none, deliver without and say so.
- Output name for the footage/final file.

## 1. Get the footage
- 4K footage: `perfume-solacity-notes/tools/compose.py` (needs `pip install opencv-python-headless`) composes at 2160x3840 with b-roll. Four parts at once nearly fill 15 GB of memory, so run nothing heavy beside it and check the frame count.
- User said a 4K edit still looked blurry ("nampak kabur"): the grade had lifted bright skin until the face went flat, and zooms up to 1.16 softened it. Hold highlights down, keep zooms on 4K under about 1.05, and use `crisp()` in `perfume-solacity-notes/tools/compose.py` (local contrast + fine detail, gentle on lips). Compare source and result at 100% before sending. Send previews at 1080p.
- Thumbnails at 4K too: `perfume-solacity-notes/tools/thumb.py`, then snapshot with `--zoom 0,0,1080,1920 --zoom-scale 2`.
- Look for private details at 100% size (a child's name, class, school, address, phone): at 4K they become readable. `pembalut-buku/tools/compose.py` (`wipe()`) blanks handwriting that was tracked frame by frame; tell the user.
- User said indoor footage with beige clothes was too yellow ("kuning sangat") although the grade was only slightly cool: measure a wall and the clothes, bring them to neutral, and keep skin separate so it does not go lilac. `pembalut-buku/tools/grade.py` makes such a LUT; `render4k.sh` applies it.
- When the product fills the lower half (blender on a table), do not put the text in a column at the right edge (it was cropped in TikTok); make headroom instead (`blender-simmo/tools/overlays.py`, `R`/`L`/`Z` places). Look at what demo shots really show before labelling them (chilli, not juice), and read the brand off the product, not the transcript.
- User asked to remove the lines under the eyes ("kedut bawah mata"): `blender-simmo/tools/landmarks.py` + `undereye.py` do a light concealer-style touch-up on the finished 4K picture (one pass; a second pass looks like plastic). Only when asked, and tell the user. Leave out frames where a product covers the face.
- Check the size with ffprobe first. Videos attached in chat arrive shrunk to 720x1280 at about 2.5 Mbps, while the same clip from a Drive link is 2160x3840 at 26 Mbps. If it is 720p, say so before editing and ask for a Drive link; upscaling does not bring detail back (user: "Kenapa video tak sharp").
- Drive connector downloads only files under 10 MB. For bigger files (DJI .MOV are 40-800 MB) download directly:
  `curl -sL -o out.MOV "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`
  Needs hosts `drive.usercontent.google.com`, `drive.google.com` allowed (environment "Tonqie-Claude (video)" has them, plus Hugging Face hosts below).
- List a folder: Drive `search_files` with `parentId = '<folderId>'`.
- Phone footage is often 2160x3840 H.264 (~130 MB / 40 s): scale to 1080x1920 when cutting; 720x1280 sources get `unsharp=5:5:0.4`.
- In shell loops that read a heredoc, always `ffmpeg -nostdin` (otherwise ffmpeg eats the list and prints "Enter command").
- Make 540p proxies + 16 kHz mono WAVs for analysis; contact sheets (`fps=1/2,scale=135:-1,drawtext=pts,tile=9x5`) to see what each second shows.

## 2. Transcribe (word timestamps)
- `pip install faster-whisper`; model `medium`, `language="ms"`, `word_timestamps=True`, an `initial_prompt` with product words. Run `scripts/transcribe.py <wav> <out.json> medium` with `HF_HUB_DISABLE_XET=1` (and `python3 -I`).
- Feed it a numpy array from `wave` (installed PyAV rejects `metadata_errors`) - already done in the script.
- Hosts needed: `huggingface.co`, `cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`, `cas-server.xethub.hf.co`, `transfer.xethub.hf.co`, `us.aws.cdn.hf.co`, `us.gcp.cdn.hf.co`, `cdn.hf.co`.
- Whisper mishears BM words (e.g. "kepip" -> KEPIT, "luso" -> lusuh, "bertaik lalat" -> bertahi lalat, "pedesail"/"payday sail" -> payday sale); fix by hand. JSON words are `{"w","s","e"}`. Word end times stretch over pauses - trust RMS, not `e`.
- "Terima kasih kerana menonton" with nothing else = no speech (music-only footage): edit from visuals + audio transients (e.g. magnet "klik" peaks for snap zooms).
- `scripts/silences.py a.wav` lists pauses; `silences.py a.wav t0 t1` prints the 20 ms dB profile to place a cut on a dip (mid-sentence joins like "turunkan harga | sehingga 50%" work when cut on a dip).

## 3. Script & cut plan (framework must be complete)
Map every beat; report the map to the user as a table:
1. **Audience / Hook (0-3 s)** - call-out line ("Mak-mak, yang mana nak...") with product visible. Frame 0 is the thumbnail: face + product, never black.
2. **Masalah** - situations + pain ("cepat sangat berpeluh").
3. **Awareness** - product as the answer ("kipas terbaru, air cooling").
4. **Consideration** - why this one: specs as a "KENAPA PILIH ...?" panel, rows appearing one per beat (icon + big value + small label). Can sit over muted demo footage.
5. **BOFU** - social proof / promo / urgency chips (e.g. "96.3% REVIEW POSITIF", "1.2K+ CREATOR CADANG", "FLASH SALE · FREE SHIPPING").
6. **CTA** - "grab dekat beg kuning", product card top-left, yellow arrow pointing down-left, closing badge held >= 2 s.

Cutting rules: drop flubbed takes ("sekejap korang"), fillers ("Ya ini kan"), off-topic bits, pauses > ~0.4 s. Cut on RMS dips (check 20 ms RMS around the cut; a half word like "per-" left at a cut is very noticeable). Target 30-40 s. Pre-cut each segment with `scripts/cut_example.sh` pattern: 1080x1920, 30 fps, x264 CRF 18, audio highpass+compressor+gain, 30-40 ms fades; B-roll and muted segments with `-an`. Check per-clip loudness (ebur128) and even out with `data-volume`.
Talking clips: chain `highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=5.5dB,alimiter=limit=0.89` + fades -> about -13/-14 LUFS per clip. Cover unwanted things in frame (a phone on a stick, a flub) with a muted B-roll close-up from the same file on lane 1.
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

## 4b. Aesthetic style ("style tali pinggang / perfume / telekung")
Soft, premium look; works music-only (product hands) or with the creator's voice. Templates: `templates/overlays_aesthetic.html`, generator `scripts/gen_aesthetic_example.py <project>` (CLIPS, BROLL, SFX, FLASH; bgm lane 9).
- Hook 0-3 s (or to the end of the hook sentence): small caps line (Montserrat 800 44 px, letter-spacing .32em) + Great Vibes script line (116-128 px) that blurs in; scale pulse 1.08-1.1 on the key beat (snap, "percuma dua").
- Persistent title after the hook: Great Vibes 92-104 px product name + small subtitle with a 4-point star SVG (`#ffe7a8`).
- One spec pill at a time under the title (`.sp`: 32-34 px, dark translucent pill, cream border, keywords `<b>` in `#ffe7a8`), blur-in 0.3 s, blur-out 0.16 s ending before its clip ends; last pill has no out tween and holds >= 2 s (+0.3 s/word).
- Placement: product-only footage -> title top 300, pills top 470-480. Talking head -> the face sits right under a top title, so put hook/title/pills in the lower band (hook top ~990, title ~1010, pills ~1168, left 40 width 800 to clear TikTok's right icons) with a soft radial scrim behind (`rgba(10,8,6,.5)` centre) for contrast.
- Camera: every clip a slow push (1.0 -> 1.06/1.07); for talking jump cuts alternate 1.0->1.06 and 1.14->1.08 (origin "50% 28%"); snap 1.16-1.22 (0.14 s) on the key word. Kinetic variant ("1 kipas 3 cara"): same text style but snap zooms + x-shake on magnet clicks, whoosh + pop on each step.
- SFX soft: sparkle on the hook beat and promo, whoosh-short 0.13-0.2 on section cuts, riser 0.1 into the CTA, ping on "beg kuning" in the voice, click-soft on visible clicks. Warm-white flashes (0.22-0.4) on key beats only.
- Music: MusicGen (`scripts/musicgen.py out.wav "prompt" seed seconds`, ~5-12 min on CPU, run in background) -> `loudnorm=I=-15:TP=-1.5` + fade-out -> `assets/bgm/track.wav`; data-volume 1.0 for music-only, 0.2 under a voice.
- Grades: product/soft light `{"adjust":{"exposure":0.02,"contrast":0.08,"highlights":-0.3,"shadows":0.06,"blacks":-0.03,"temperature":0.08,"tint":0.03,"vibrance":0.04,"saturation":-0.06},"wheels":{"highlights":{"hue":35,"amount":0.05,"level":0}},"details":{"vignette":0.12,"grain":0.04}}`; outdoor talking `{"adjust":{"exposure":0.05,"contrast":0.08,"highlights":-0.3,"shadows":0.06,"blacks":-0.04,"temperature":0.12,"tint":0.03,"vibrance":0.05,"saturation":-0.05},"wheels":{"shadows":{"hue":220,"amount":0.03,"level":0},"highlights":{"hue":40,"amount":0.08,"level":0}},"details":{"vignette":0.12,"grain":0.04}}`. Black fabric (telekung) or 3 light tones (lamp): no warm shift, colours must stay true.

## 5. Check, preview, render
- `npx hyperframes check` -> fix errors; weigh safe-zone, contrast, `line_unread` (hold >= 0.5 s + 0.3 s/word, last line >= 2 s) and text-over-face warnings. Snapshot the moments you changed and look at them.
- The Studio link is not reachable from a cloud container: preview = `render --quality draft` then a 540p H.264 copy sent with SendUserFile. Never render the final until the user says so ("Render").
- Final: `render --quality delivery` (run in background, ~10 min) -> master; plus an upload copy `-crf 19 -maxrate 12M -bufsize 24M -c:a copy` for TikTok. Measure loudness (target about -16 to -14 LUFS, peak <= -1 dB) and say it was measured, not heard.
- Commit the project (gitignore `assets/footage/`, `renders/`, `.hyperframes/`).

## 6. Thumbnail
Separate tiny HyperFrames page (`templates/thumbnail_example.html`, `data-no-timeline`): pick a full-res frame from the source (face smiling + product held up), apply the same grade with media-treatment on the `<img>`, top/bottom dark gradient, yellow call-out pill on top, big rotated two-tone title near the bottom, neon ring round the product, one spec chip. Keep text in the centre 3:4 (y 300-1600). Export with `npx hyperframes snapshot --at 0.5 --no-end -o snap` (gives 1080x1920 PNG).
- Aesthetic thumbnail: `templates/thumbnail_aesthetic.html` (caps line + big script line + one chip with star; copy it, swap `assets/frame.png`, strip old `data-color-grading` with a regex, edit texts by regex - spans carry `data-hf-id`). Text in the lower band when a face is in frame. Two videos of the same product get different frames + script lines.
- Pick a frame with the mouth closed or a gentle smile and the eyes open, never mid-word with an open mouth (user: "jangan ternganga"). Scan a face-crop contact sheet at 5 fps to find one.
- Pick frames not in direct sun: clipped highlights cannot be graded back (user said "terlalu terang"). Recover with ffmpeg before the page instead: `curves=all='0/0 0.25/0.2 0.5/0.42 0.75/0.64 1/0.84',colortemperature=temperature=6000`, and then no extra grade.

## 7. Hashtags / caption
Give one ready-to-copy block per video: 1-2 line BM caption (hook, 2-3 real specs, promo, "grab dekat beg kuning"), then ~14 hashtags: product terms (#kipasmini, #tualamandi...), audience (#makmak), promo, #tiktokshopmalaysia #racuntiktok #barangviral #fyp #fypmalaysia. Hashtags have no spaces.
