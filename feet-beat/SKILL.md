---
name: feet-beat
description: Make vertical "use your feet" rhythm-game shorts (TikTok, Reels, Shorts) where tiles hit on a song's beats and two foot characters step on them. Use for /feet-neon, /feet-drama, /feet-columns, /feet-world, /feet-drive, /feet-quest, or any request for a feet tapping game, toe tap video, beat tile video, FeetToBeat-style video, or a video "like my reference videos", even if no style is named.
---

# Feet Beat

A fake rhythm game the viewer plays with their feet. 9:16, 30 fps, 35-75 s. Two lanes (left, right), a step counter, and a "how many did you get?" ending.

## Commands
| Command | Look | Example in assets/reference_videos | Steps/s | Tile travel |
|---|---|---|---|---|
| /feet-neon | pixel neon stage, theme every 15 s | neon-magnolia, neon-rip | 3.0 | 1.55 s |
| /feet-drama | cartoon car, typed comedy dialogue | drama-we-need-to-talk | 2.4 | 1.6 s |
| /feet-columns | vertical lanes, bottle flip, scene every 8 beats | columns-ultimate | 3.4 | 1.0 s |
| /feet-world | voxel road through many worlds | world-rush-e | 5.7 | 1.5 s |
| /feet-drive | night car, neon gates | drive-six-days | 1.9 | 1.2 s |
| /feet-quest | forest mission with LOST % meter | quest-lost-woods | 2.9 | 1.4 s |

If no style is named, ask which one. Then read only `references/styles/<style>.md` and view its frames.

## Rules shared by all seven references
- Gameplay is readable from the first second: lanes, two feet and the counter are on screen at 0 s.
- A hit lands on an audio note attack, within about a frame (33 ms). Never place tiles on a plain metronome grid.
- Left and right keep one colour each on tile, pad, toenails and label.
- Every hit gives at least three reactions at once: pad flash, foot squash with face change, counter +1.
- Something big changes every 4-15 s (scene, palette, story beat), on a beat.
- The loud section starts with a flash or scene change, and a tile lands on it.
- Counter and end card show the real note count.
- Master around -10 to -12 LUFS.

## Workflow
1. Needs: a song file the person has the right to use, a title, a channel name. Drama also needs a script.
2. Install if missing: `pip install librosa soundfile pillow numpy`, plus ffmpeg.
3. Analyse: `python scripts/beatmap.py song.mp3 --style neon --duration 60 -o bm.json`. Use `--start` to open just before the drop (references give 0-5 s of lead-in). `--rate` changes difficulty.
4. Preview single frames (hook, a busy moment, a section change, end): add `--preview 12.5 -o f.png`. Compare with the reference keyframes.
5. Render: `python scripts/render.py song.mp3 --style neon --beatmap bm.json --title "NAME" --brand "CHANNEL" -o out.mp4`. Pass the same --start if it was used.
6. Check a few hits against the audio and report the step count.

Drama lines file: `[[5.0,"so..."],[8.0,"i've been thinking"]]`, each shown 3 s, timed to leave the punchline for the last 4 s.

## What the renderer does and does not do
`scripts/render.py` reproduces the structure: layout, lanes, timing, hit reactions, palettes, section changes, end card. Its artwork is much simpler than the references (flat shapes, no voxel or painted scenery, no traffic, basic mirror faces, no glitch or wind effects, no tap sound effects). For a release-quality video, improve `background()`, `foot()`, `tile()` and the style's own block for the chosen look, using the reference frames as the target, and preview after each change.

## Keep it original
The references are other creators' videos, kept for study only. Use your own channel name, characters, backgrounds and text. Do not put the reference footage, their brand name or their mascots into an output. Songs must be licensed or your own.

## Limits of the analysis
BPM values are detector estimates (may be half or double). Travel times other than columns are estimated by eye. Voices and sound effects inside the reference audio were not identified; audio was measured (loudness, onsets, jumps), not listened to.

## Slash commands in Claude Code
Copy `commands/*.md` into `.claude/commands/`. In the Claude app, just type the command name in your message.
