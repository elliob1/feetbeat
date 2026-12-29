#!/usr/bin/env python3
"""song -> beatmap.json (notes on real audio onsets, beats, drop). Needs librosa, ffmpeg."""
import argparse, json, subprocess, tempfile, os
import numpy as np, librosa

# measured from the reference videos: steps/s, tile travel seconds
STYLE = {"neon": (3.0, 1.55), "drama": (2.4, 1.6), "columns": (3.4, 1.0),
         "world": (5.7, 1.5), "drive": (1.9, 1.2), "quest": (2.9, 1.4)}

def build(song, style, start=0.0, dur=None, rate=None):
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "a.wav")
        cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", song]
        if dur: cmd += ["-t", str(dur)]
        subprocess.run(cmd + ["-ac", "1", "-ar", "22050", w], check=True)
        y, sr = librosa.load(w, sr=22050)
    hop = 256
    length = len(y) / sr
    env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    tempo, beats = librosa.beat.beat_track(onset_envelope=env, sr=sr, hop_length=hop, units="time")
    fr = librosa.onset.onset_detect(onset_envelope=env, sr=sr, hop_length=hop, delta=0.05)
    t = librosa.frames_to_time(fr, sr=sr, hop_length=hop)
    strength = env[fr]
    cent = librosa.feature.spectral_centroid(y=y, sr=sr, hop_length=hop)[0][fr]
    rate = rate or STYLE[style][0]
    # strongest onsets first, inside 2 s windows so quiet parts still get steps
    keep = []
    for a in np.arange(0, length, 2.0):
        idx = [i for i in range(len(t)) if a <= t[i] < a + 2]
        got = 0
        for i in sorted(idx, key=lambda i: -strength[i]):
            if got >= round(rate * 2): break
            if t[i] > 0.4 and t[i] < length - 2.5 and all(abs(t[i] - t[j]) >= 0.1 for j in keep):
                keep.append(i); got += 1
    keep.sort(key=lambda i: t[i])
    med = float(np.median(cent)) if len(cent) else 0
    big = float(np.percentile(strength, 93)) if len(strength) else 0
    notes, lane, run = [], 1, 0
    for k, i in enumerate(keep):
        want = int(cent[i] > med)          # low sound = left, bright = right
        run = run + 1 if want == lane else 0
        if run >= 3: want, run = 1 - want, 0
        lane = want
        gap = (t[keep[k + 1]] - t[i]) if k + 1 < len(keep) else 0
        hold = round(float(min(gap - 0.2, 1.2)), 3) if gap > 0.7 and style in ("quest", "drama") else 0
        notes.append({"t": round(float(t[i]), 3), "lane": lane, "hold": hold})
        if strength[i] >= big and gap > 0.25:
            notes.append({"t": round(float(t[i]), 3), "lane": 1 - lane, "hold": 0})
    # drop = biggest jump in loudness (2 s after vs 2 s before)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rt = librosa.times_like(rms, sr=sr, hop_length=hop)
    best, drop = 0, None
    for b in t:
        a, c = rms[(rt >= b - 2) & (rt < b)], rms[(rt >= b) & (rt < b + 2)]
        if len(a) and len(c):
            r = 20 * np.log10((c.mean() + 1e-5) / (a.mean() + 1e-5))
            if r > best and r > 3: best, drop = r, float(b)
    step = int(sr / 30)
    wave = [float(np.abs(y[i:i + step]).mean()) for i in range(0, len(y), step)]
    m = max(wave) or 1
    return {"style": style, "duration": round(length, 3), "bpm": round(float(np.atleast_1d(tempo)[0]), 1),
            "beats": [round(float(b), 3) for b in beats], "drop": drop, "travel": STYLE[style][1],
            "notes": notes, "wave": [round(v / m, 3) for v in wave], "start": start}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("song"); p.add_argument("--style", required=True, choices=STYLE)
    p.add_argument("--start", type=float, default=0); p.add_argument("--duration", type=float)
    p.add_argument("--rate", type=float); p.add_argument("-o", "--out", default="beatmap.json")
    a = p.parse_args()
    b = build(a.song, a.style, a.start, a.duration, a.rate)
    json.dump(b, open(a.out, "w"))
    print(f"bpm={b['bpm']} steps={len(b['notes'])} drop={b['drop']} length={b['duration']}s")
