# Previz

Rough blockouts made of boxes in Blender. They show camera movement, staging and light timing before anything is generated.

| File | Shots | What it shows |
|------|-------|---------------|
| `opening-blockout.mp4` | A1, A3, A4 | One continuous 12-second take: floor-level view of the operator in a pool of light, rise to eye level, rise to the top-down office reveal as the room light fades in |

To re-render: `blender -b --python opening-blockout.py -- <output-dir>` writes PNG frames, which are then encoded with ffmpeg at 24 fps.
