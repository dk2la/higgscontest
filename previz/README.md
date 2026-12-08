# Previz

Rough blockout of the whole trailer, made of boxes in Blender. It shows camera movement, staging, light timing and the rhythm of the edit before anything is generated.

- `full-blockout.mp4` — the 58-second animatic of the 14-clip version: 1280×720, 24 fps, with clip labels, a timecode and dialogue burned in.
- `full-blockout.py` — builds every set and shot and renders PNG frames.
- `add-captions.py` — burns labels, dialogue, the white flash and the title card into the frames.

## Clips

| Time | Clip |
|------|------|
| 0–4 s | 01 Opening: operator from the floor, in a pool of light |
| 4–7 s | 02 Caller on the evening street |
| 7–14 s | 01 Opening continues: camera rises, the office is revealed |
| 14–17 s | 03 Key press |
| 17–19.5 s | 04 Headlight flash, phone on the asphalt |
| 19.5–22.5 s | 05 Mia's life: bicycle |
| 22.5–25 s | 06 Mia's life: rooftop |
| 25–28 s | 07 Mia's life: voice message |
| 28–31 s | 08 Mia enters the office |
| 31–36 s | 09 Walk with the boss |
| 36–41 s | 10 At the desk: texting, phone into the briefcase, headset on |
| 41–43 s | 11 CALL key |
| 43–45.5 s | 12 Briefcase vibrates |
| 45.5–50.5 s | 13 Unknown caller |
| 50.5–54 s | 14 Final close-up: the color drains |
| 54–58 s | Title card (made in the editor) |

## Re-rendering

```
blender -b --python full-blockout.py -- <frames-dir>            # all frames
blender -b --python full-blockout.py -- <frames-dir> 169-336    # one or more frame ranges
blender -b --python full-blockout.py -- <stills-dir> 40 300     # single stills
python add-captions.py <frames-dir> <captioned-dir>             # needs Pillow
ffmpeg -framerate 24 -start_number 1 -i <captioned-dir>/f_%04d.png -c:v libx264 -pix_fmt yuv420p full-blockout.mp4
```
