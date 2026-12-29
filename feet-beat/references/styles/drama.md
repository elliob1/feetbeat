# /feet-drama: Story Drive (comedy dialogue)

Source: drama-we-need-to-talk (56.3 s). Measured on 576x1024, 30 fps sources. Positions below are fractions of height.

## Look first
- `assets/frames/drama-we-need-to-talk_keyframes.jpg`, `_motion.jpg` (every 2nd frame), `_timeline*.jpg` (1 per second); video `assets/reference_videos/drama-we-need-to-talk.mp4`

## Art
Flat vector cartoon with thick dark outlines, not pixel art. First-person car: rear-view mirror with driver and girlfriend, windscreen with seasonal road, dashboard and wheel, two bare feet on red and green pedals. The faces are on the backs of the feet and on the two people.

## Layout
- 0.00-0.10 hook: SHE SAID 'WE NEED TO TALK' plus orange instruction "TAP YOUR TOES TO DROWN HER OUT", first ~5 s only
- after that, a volume bar at the top and speech bubbles that type out letter by letter
- 0.12-0.22 mirror; 0.22-0.38 road
- 0.60-0.95 pedals and feet; tap count in the wheel hub

## Colour and sections
Scenery tells the time and mood: autumn day (#cf7335) > rain at ~7 s > purple dusk ~20 s > car wash ~32-44 s (blue #487f9e, foam) > golden hour ~45 s > smoke ~52 s. Lanes stay red #d8403c (left) and teal #2fb98a (right). Changes are diegetic (wipers, leaves, car wash), with no white flash at the section level.

## Sound and timing
127 taps, ~101 bpm (estimate), -12.9 LUFS (quietest set). Detected pad flashes: 127, matching the on-screen counter; 80% fall within 40 ms of an audio onset (25% by chance).
Density builds from ~1.5/s to ~3.3/s. Loudness dips about 5 dB at 33 s (car wash) and falls 15 dB at 52 s so the punchline lands.

## Effects and ending
Script shape: hook > "so..." > "i've been thinking" > "please don't be mad" > "are you ignoring me" > "turn it down" > "FINE" > "can you smell burning" > "WHY IS IT SMOKING" > "PULL OVER" > twist: "you left the handbrake on" / "so you're not dumping me?" / "i am now".
End card: "127 TAPS. HOW MANY DID YOU GET? / YOU PICK DRIVE 3. FOLLOW FOR IT." HOLD! tiles appear near 41 s.

## Render
```
python scripts/render.py SONG.mp3 --style drama --title "NAME" --brand "CHANNEL" -o out.mp4 --lines lines.json
```
