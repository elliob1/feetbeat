# /feet-quest: Story Quest (Lost Woods)

Source: quest-lost-woods (57.0 s). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/quest-lost-woods_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/quest-lost-woods.mp4`

## Art
Voxel-pixel road like Voxel World, plus a mission: a "LOST %" meter counts down as the forest changes, ending at a glowing tree. Tap tiles and long hold ribbons.

## Layout
- 0.00-0.03 huge title, 0.06 composer
- 0.09 gold "USE YOUR FEET!" replaced by the area name on each change
- 0.13 multicolour progress bar; 0.16 difficulty and LOST %
- 0.60-0.70 pads; 0.72-0.95 feet, counter, labels

## Colour and sections
Forest (100%) > Mushroom Hollow ~8 s (85%) > Firefly Pond ~15 s (70%) > Treetop Trail ~22 s (50%, feet grow wings) > Blossom Grove ~32 s (35%) > Crystal Glade ~39 s (20%) > The Old Tree ~46 s (5%) > YOU FOUND THE WAY ~55 s. Circular wipe ~0.6 s. Lanes stay pink #f06090 and cyan #48c8f0.

## Sound and timing
159 steps, ~140 bpm, -11.1 LUFS, -0.8 dBFS peak. Changes about every 7 s (16 beats). 80% of counter changes within 40 ms of an onset (42% by chance). ~2.9 steps/s, busiest at 30-40 s.

## Effects and ending
Ending is a payoff: reach the tree, "FOUND!", feet grow leaves, then "DID YOU GET ALL 159 STEPS?".

## Render
```
python scripts/render.py SONG.mp3 --style quest --title "NAME" --brand "CHANNEL" -o out.mp4
```
