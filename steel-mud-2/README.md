# Plastic Steel Mud, version 2 (long how-to with voice-over)

The user's own cut (27.6 s) with a 41.2 s how-to put in after "cara guna pun memang senang sangat". 1080x1920, 30 fps, 2066 frames (68.9 s).

- The how-to (0:20.5 to 1:01.8) carries the user's voice-over, with long pauses shortened and its closing lines left out (the user says the same on camera right after). Each picture and text line follows the sentence.
- The user's outdoor footage keeps its colour. Only the kitchen clips are graded.
- Text shows only words that are said, and stays inside TikTok's safe area.

| Time | Picture | Voice-over |
|---|---|---|
| 0:20.5 | bead round the sink, basin | waterproof, mold proof, tahan air dan kulat |
| 0:27.0 | scraper, tube | kuat selepas mengeras, 125ml |
| 0:32.9 | nozzle, dry gap | tak perlu bancuh, wajib kering |
| 0:40.6 | basin, squeeze, scraper | cuci, picit, ratakan |
| 0:49.6 | corner, tile seam, sink edge | comot boleh cuci, mozek, kaca, logam, kayu, plastik |
| 1:01.8 | user on camera | grab, beli combo |

Steps, in this order: `tools/cut.py` (picture, then `voice`), `tools/music.sh`, `tools/compose.sh`, `tools/build.py` (adds the music only if `track.wav` already exists), `tools/overlays.py`, `tools/mix.py`, `tools/render1080.sh`.
Footage, voice, music and renders are not in git. The first version, with the how-to left empty, is in the git history.
