# Perfume Solacity Dusk Anchor, in the car (65.8 s, style telekung)

The user cut the talking video (720x1280, 30 fps) and sent five product clips (60 fps) for b-roll. Her cuts, length and words are unchanged; her voice keeps
running under the b-roll, the clips' own sound is not used.

| Time | She says | B-roll |
|---|---|---|
| 8.87-10.83 | "mari sini korang tengok perfume ni" | b1: camera moves in on the bottle |
| 15.10-16.80 | "mewah" | b4: gold logo, slow motion |
| 16.80-18.50 | "matang" | b3: bottle, box and sachets, slow motion |
| 24.07-26.93 | "untuk Solacity Dusk Anchor ni" | b1: box and bottle, slow motion |
| 40.50-42.27 | "jenis EDP" | b5: EAU DE PARFUM 100ml comes into focus, moved up clear of the title |
| 48.50-50.77 | "beli yang 100ml" | b5: from the sachets to the bottle |
| 52.33-54.00 | "2 botol lagi" | b2: the two 3 ml vials |

From 55.47 the video closes with the user's call-to-action clip (own voice, 0.65-10.95 s of it, brought in 14-19 % to match the main framing).

```
tools/compose.sh <main clip> <folder with b1..b5.mp4 and cta.mp4>     # picture: b-roll, transitions, slow push, light cool grade
tools/music.sh <raw MusicGen wav>
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/render.sh                                           # text over the picture -> renders/video.mp4
python3 -I tools/mix.py index.html mix.wav                # then mux with renders/video.mp4
```
On-screen text says "CEO" only; the character and company she names in the voice are left off the screen.
