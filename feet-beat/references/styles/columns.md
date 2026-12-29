# /feet-columns: Falling Columns + bottle flip

Source: columns-ultimate (34.5 s). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/columns-ultimate_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/columns-ultimate.mp4`

## Art
Straight vertical lanes (no perspective): two translucent glass tubes with bubbles, ridged bottle-cap tiles, water-splash pads, painted pixel backdrops. A water bottle in the middle flips at each scene change.

## Layout
- 0.02-0.05 brand name
- 0.09-0.16 music-player box with record icon and waveform
- 0.18 difficulty
- 0.20-0.66 lanes; pads at ~0.65-0.70
- 0.75-0.95 feet, counter, labels

## Colour and sections
A new backdrop every 4.2 s, which is 8 beats at ~115 bpm (cuts seen at 4.7, 8.9, 13.1, 17.3, 21.5, 25.8 s): classroom > concert > lava > moon > pink ocean > gold hoard > concert > classroom. Tiles stay red-pink #e0566a and blue #4ea8e0.

## Sound and timing
107 steps, -9.9 LUFS (loudest). Quiet intro, +14 dB jump at about 4-5 s (low end x12) with the first scene change. Tile speed about 570 px/s, so ~1.0 s of travel (fastest approach). ~3.4 steps/s; linked pairs (wavy connector) mean both feet.

## Effects and ending
End card: "DID YOU GET ALL 107 STEPS? / FOLLOW FOR MORE" from ~32.5 s. It loops back to the opening classroom.

## Render
```
python scripts/render.py SONG.mp3 --style columns --title "NAME" --brand "CHANNEL" -o out.mp4
```
