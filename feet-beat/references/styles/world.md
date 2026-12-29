# /feet-world: Voxel World Runner

Source: world-rush-e (72.6 s). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/world-rush-e_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/world-rush-e.mp4`

## Art
Voxel-pixel 3D look: a plank road running to the horizon through full landscapes, white wind streaks, chunky diamond tiles, rounded-square glass pads.

## Layout
- 0.02-0.05 brand; 0.09-0.16 player box with waveform; 0.18 "INSANE" pips
- 0.27 horizon
- 0.60-0.70 pads
- 0.70-0.95 feet, counter, labels

## Colour and sections
Meadow > harbour (~9 s, pixel-block dissolve ~0.4 s) > autumn city (~13 s) > rocket launch site (~26 s) > clouds (~34 s) > reef (~38 s) > green hills (~41 s) > snow (~45 s) > alien (~48 s) > then fast revisits ~59-71 s, ending back in the meadow for a loop. Tiles stay pink #e0508c and cyan #40b8e0.

## Sound and timing
402 steps, -12.1 LUFS, ~103 bpm (estimate; the piece speeds up, so trust onsets over tempo). Soft intro building to 5 s. Average 5.7 steps/s, peaks around 8/s. Travel about 1.5 s (estimate).

## Effects and ending
No PERFECT text: pads flash, counter ticks, faces squint. End card "DID YOU GET ALL 402 STEPS?" for the last ~2 s.

## Render
```
python scripts/render.py SONG.mp3 --style world --title "NAME" --brand "CHANNEL" -o out.mp4
```
