# Plastic Steel Mud, version 2 (long how-to)

The user's own cut (27.6 s) with a 45.8 s kitchen how-to put in after "cara guna pun memang senang sangat". 1080x1920, 30 fps, 2203 frames (73.4 s).

- **0:20.5 to 1:06.3 is left without voice and text**: the user adds their own script there. Only quiet music and soft swishes play.
- The user's cut keeps its colour, length and voice. Only the kitchen clips are graded.

| Time | How-to picture |
|---|---|
| 0:20.5 | squeeze the sealant (4 shots, to 0:43.5) |
| 0:43.5 | spread it on the older sink |
| 0:45.9 | smooth it with the scraper (3 shots) |
| 1:04.3 | the finished corner |

Steps, in this order: `tools/cut.py` (picture, then `voice`), `tools/music.sh`, `tools/compose.sh`, `tools/build.py` (adds the music only if `track.wav` already exists), `tools/overlays.py`, `tools/mix.py`, `tools/render1080.sh`.
Footage, voice, music and renders are not in git.
