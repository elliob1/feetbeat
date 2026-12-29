# /feet-drive: Night Drive Gates

Source: drive-six-days (58.6 s). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/drive-six-days_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/drive-six-days.mp4`

## Art
Low-poly 3D-looking night highway in a neon Japanese city with traffic. A purple sports car replaces the tiles as the player: neon gates rush toward it and it swerves and drifts into them. Depth blur, speed lines.

## Layout
- 0.02-0.05 brand; 0.06-0.15 player box (title, artist, REMIX, equaliser) whose border colour changes on hits
- 0.17 difficulty and a live km/h readout (164-222)
- 0.25-0.65 road; car at ~0.62-0.68
- 0.72-0.93 feet and counter; no pads under the feet, the label turns white on a hit

## Colour and sections
Pink #ff4f9a = left (<<< arrow), cyan #45e0f0 = right (>>>), yellow NITRO gate = both, with a white flash. Districts: neon street > orange tunnel (~28 s) > rainbow bridge (~37 s) > neon street (~47 s).

## Sound and timing
111 steps, -10.6 LUFS, ~172 bpm detector reading (feels like 86). Calmest chart at 1.9 steps/s, median gap 0.37 s. 73% of counter changes fall within 40 ms of an onset (21% by chance). Gate approach about 1.2 s (estimate).

## Effects and ending
Camera shakes and zooms slightly on hits. End card "DID YOU GET ALL 111 STEPS?" at ~58 s.

## Render
```
python scripts/render.py SONG.mp3 --style drive --title "NAME" --brand "CHANNEL" -o out.mp4
```
