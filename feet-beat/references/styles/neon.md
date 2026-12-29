# /feet-neon: Neon Stage

Source: neon-magnolia and neon-rip (60.0 s each). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/neon-magnolia_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/neon-magnolia.mp4`
- `assets/frames/neon-rip_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/neon-rip.mp4`

## Art
Pixel art, symmetrical one-point perspective. Sunset disc behind a black city skyline, crowd/flower or ghost sprites, roadside speakers/tombstones, checkered road with a glowing edge line.

## Layout
- 0.00-0.09 song title, huge white pixel caps
- 0.11 "USE YOUR FEET!", swapped for the section name for ~2.5 s after each change
- 0.14 progress bar with a coloured segment per section; 0.17 difficulty pips
- 0.26 horizon; 0.65-0.73 two trapezoid pads
- 0.73-0.88 two foot characters, step counter between them; 0.90 LEFT FOOT / RIGHT FOOT

## Colour and sections
Theme swaps at exactly 0, 15, 30, 45 s. 30 s and 45 s get a white flash (full screen, gone in about 0.2 s).
- Magnolia: night (#2c0d17 bg, #f6b0c3 / #d73c6b tiles) > New York Bounce (#1c1124, #ffd23f / #5dbdea) > Red Room (#511019, #f84548 / #f5ebf0) > Full Bloom (#935161, #fdeeed / #c2458c)
- R.I.P.: Graveyard Mosh (purple #ad67f2 / mint) > Blood Moon (#ee3835 / yellow) > Toxic Fog (#86f578 / #e1f3d0) > Final Boss (#e52a55 / white)

## Sound and timing
Magnolia: 180 steps, ~161 bpm (estimate), -10.9 LUFS, near-silent 3 s intro then the drop at 3.0 s; the first tile lands on it.
R.I.P.: 157 steps, ~140 bpm, -10.2 LUFS, loud from 0 s.
Tiles take about 1.5-1.6 s from horizon to pad. About 3 steps/s, very even over the whole song.

## Effects and ending
Feedback per hit: pad turns white, ring and sparks, character squashes and shuts its eyes, PERFECT!/NICE!/FIRE! + xN COMBO. R.I.P. also has "25 STEPS!!" milestones, flame borders that grow after ~9 s, lightning, and short RGB-split glitches.
End: "YOU MADE IT! / N STEPS / HOW MANY DID YOU?" card in the last ~1.5 s.

## Render
```
python scripts/render.py SONG.mp3 --style neon --title "NAME" --brand "CHANNEL" -o out.mp4
```
