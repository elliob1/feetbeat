#!/usr/bin/env python3
"""Render a feet rhythm-game short: render.py song.mp3 --style neon --title NAME -o out.mp4
Drawn on a 288x512 canvas, upscaled nearest-neighbour to 1080x1920 (crisp pixels)."""
import argparse, json, math, random, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beatmap

W, H, PAD = 288, 512, 360
WHITE, INK = (255, 255, 255), (20, 8, 20)
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, k): return tuple(int(x + (y - x) * k) for x, y in zip(a, b))

# name, sky_top sky_low ground road left right deco (sampled from the references)
def th(name, s): return (name, [rgb(c) for c in s.split()])
THEMES = {
 "neon": [th("NIGHT", "2c0d17 5f2732 3a141c 5f2732 f6b0c3 d73c6b fdebf0"),
          th("BOUNCE", "1c1124 3e3446 171020 3e3446 ffd23f 55b8e8 efc069"),
          th("RED ROOM", "22050b 511019 2a0a10 4a1620 f84548 f5ebf0 ff4a4a"),
          th("FULL BLOOM", "57263d be637f 4a2236 935161 fdeeed c2458c ffffff")],
 "drama": [th("", "8fb3bf c9b79a 7a6038 3a3a42 d8403c 2fb98a cf7335"),
           th("", "56707c 8a7a68 5a482c 33353d d8403c 2fb98a c25a2a"),
           th("", "3a2c4c 6a4a5c 2c2030 262430 d8403c 2fb98a 8a4a3a"),
           th("", "14304a 29404f 16283a 1c2c40 d8403c 2fb98a e0b040"),
           th("", "e8a850 f0d090 9b7030 4a4440 d8403c 2fb98a d9822b")],
 "columns": [th("", "201718 513d35 5a3820 8e5d3e e0566a 4ea8e0 e3965f"),
             th("", "0d0918 281d3d 171230 4b4662 e0566a 4ea8e0 7ae0a0"),
             th("", "1e0b0d 5c2a2d 3a1210 a23d31 e0566a 4ea8e0 ff8a30"),
             th("", "0c0813 494555 6d707c ada1a4 e0566a 4ea8e0 a6d6ec"),
             th("", "564169 866994 8a6a90 d78893 e0566a 4ea8e0 e8e0ef")],
 "world": [th("MEADOW", "37485d e4d2b4 75945d cba17e e0508c 40b8e0 5c9c4c"),
           th("HARBOUR", "204d71 cee7ec 2f86b8 cb9a78 e0508c 40b8e0 d84a40"),
           th("AUTUMN", "672d35 e88e6c a16559 ab9896 e0508c 40b8e0 f08a28"),
           th("LAUNCH", "120b20 564b77 2a2448 362d51 e0508c 40b8e0 e8e8f0"),
           th("CLOUDS", "3c3f68 f8e7ea e2c5c8 d8b0b8 e0508c 40b8e0 ffffff"),
           th("REEF", "12192e 5dc0c9 246f86 d8af8f e0508c 40b8e0 ff9a40"),
           th("SNOW", "0e0c1f 94afd3 e0ebf6 647fa1 e0508c 40b8e0 2f6058"),
           th("ALIEN", "170c27 8d69b8 2c6d8b 5e458a e0508c 40b8e0 6ff0e0")],
 "drive": [th("", "110c1e 372a4f 1a1430 221c34 ff4f9a 45e0f0 e2858b"),
           th("", "150d10 47342f 2a1c18 2c2426 ff4f9a 45e0f0 ffae50"),
           th("", "0e0c20 594185 151535 272653 ff4f9a 45e0f0 8fd0ff")],
 "quest": [th("THE FOREST", "1d211d 7fb973 467447 947453 f06090 48c8f0 2f6a34"),
           th("MUSHROOM HOLLOW", "1a0c20 876391 4f3660 8a6a8c f06090 48c8f0 e05050"),
           th("FIREFLY POND", "0c0e1a 536a7a 243f4b 44566a f06090 48c8f0 ffe080"),
           th("TREETOP TRAIL", "25506a f6eacb 689a59 996c46 f06090 48c8f0 ffffff"),
           th("BLOSSOM GROVE", "1f172a d9abb2 6a9a6a a58c95 f06090 48c8f0 f9c9e0"),
           th("CRYSTAL GLADE", "0f0b1f 5167a1 293968 405088 f06090 48c8f0 80f0e0"),
           th("THE OLD TREE", "271017 e9ab77 77473a a96e53 f06090 48c8f0 ffc860")],
}

class Game:
    def __init__(s, bm, style, title, subtitle, brand, difficulty, cta, lines):
        s.bm, s.style, s.title, s.sub = bm, style, title, subtitle
        s.brand, s.diff, s.cta, s.lines = brand, difficulty, cta, lines
        s.themes = THEMES[style]
        s.L = bm["duration"]
        s.notes = sorted(bm["notes"], key=lambda n: n["t"])
        beats = bm["beats"] or [0]
        every = {"neon": 15, "columns": 8 * 60 / bm["bpm"], "quest": s.L / 7,
                 "drama": s.L / 5, "drive": 18, "world": 8}[style]
        s.cuts = [0] + [min(beats, key=lambda b: abs(b - every * k))
                        for k in range(1, int(s.L / every) + 1) if every * k < s.L - 4]
        fp = next((f for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                               "C:/Windows/Fonts/consolab.ttf", "/System/Library/Fonts/Menlo.ttc"] if os.path.exists(f)), None)
        cache = {}
        def font(n):
            if n not in cache: cache[n] = ImageFont.truetype(fp, n) if fp else ImageFont.load_default(n)
            return cache[n]
        s.font = font

    def text(s, d, xy, t, size, fill, maxw=W - 12):
        while d.textlength(t, font=s.font(size)) > maxw and size > 7: size -= 1
        d.text(xy, t, font=s.font(size), fill=fill, anchor="mm", stroke_width=1 if size < 20 else 2, stroke_fill=INK)

    def horizon(s): return {"drama": 170, "drive": 120}.get(s.style, 140)

    def proj(s, lane, p):
        """p=0 horizon, p=1 hit line -> x, y, scale"""
        hy = s.horizon()
        z = p / (1 + 1.8 * (1 - p)) if p <= 1 else 1 + (p - 1) * 2.8
        k = 0.08 + 0.92 * z
        return W / 2 + (-64 if lane == 0 else 64) * k, hy + (PAD - hy) * z, k

    def background(s, d, c, t, idx):
        top, low, ground, road, lc, rc, deco = c
        hy, rnd = s.horizon(), random.Random(idx)
        for y in range(0, hy, 4):
            d.rectangle([0, y, W, y + 3], fill=mix(top, low, y / hy))
        d.rectangle([0, hy, W, H], fill=ground)
        if s.style in ("neon", "drive"):
            d.ellipse([W / 2 - 34, hy - 40, W / 2 + 34, hy + 28], fill=mix(deco, WHITE, .4))
            x = 0
            while x < W:
                bw, bh = rnd.randint(10, 26), rnd.randint(14, 55 if s.style == "neon" else 90)
                d.rectangle([x, hy - bh, x + bw, hy], fill=mix(top, (0, 0, 0), .35))
                for wy in range(hy - bh + 4, hy - 3, 6):
                    for wx in range(x + 2, x + bw - 2, 5):
                        if rnd.random() < .3: d.point((wx, wy), fill=deco)
                x += bw + 1
        else:
            for i in range(9):
                x, r = i * 40 - 20, rnd.randint(22, 44)
                d.polygon([(x - r * 1.6, hy), (x, hy - r), (x + r * 1.6, hy)], fill=mix(low, ground, .55))
            for i in range(30):   # clouds, stars, leaves, snow
                x, y = (rnd.random() * W + t * rnd.uniform(3, 12)) % W, rnd.random() * hy * .8
                d.rectangle([x, y, x + 2, y + 1], fill=mix(deco, WHITE, .5))
        if s.style == "columns": return
        d.polygon([(W / 2 - 12, hy), (W / 2 + 12, hy), (W + 30, H), (-30, H)], fill=road)
        for side in (-1, 1):
            d.line([(W / 2 + side * 12, hy), (W / 2 + side * (W / 2 + 30), H)], fill=lc if side < 0 else rc, width=3)
        for i in range(10):   # road stripes move toward the camera
            p = (i / 10 + t / s.bm["travel"]) % 1.0
            _, y, k = s.proj(0, p)
            half = 12 + (W / 2 + 18) * (y - hy) / (H - hy)
            d.line([(W / 2 - half, y), (W / 2 + half, y)], fill=mix(road, (0, 0, 0), .18), width=1 + int(2 * k))
        for i in sorted(range(14), key=lambda i: ((i // 2) / 7 + t / (s.bm["travel"] * 1.3)) % 1.0):
            p = ((i // 2) / 7 + t / (s.bm["travel"] * 1.3)) % 1.0
            _, y, k = s.proj(0, p * 1.15)
            side = -1 if i % 2 else 1
            x, r = W / 2 + side * (24 + 165 * k), 4 + 24 * k
            if s.style in ("neon", "drive"):
                d.rectangle([x - 1, y - r * 1.6, x + 1, y], fill=deco)
                d.rectangle([x - r / 2, y - r * 2, x + r / 2, y - r * 1.3], outline=lc if side < 0 else rc, width=2)
            elif s.style == "drama" or idx % 7 in (0, 2, 4):
                d.rectangle([x - r / 6, y - r, x + r / 6, y], fill=mix(ground, (0, 0, 0), .4))
                d.ellipse([x - r, y - r * 2.2, x + r, y - r * .6], fill=deco, outline=mix(deco, (0, 0, 0), .5))
            else:
                d.polygon([(x - r * .7, y), (x, y - r * 2.4), (x + r * .7, y)], fill=deco, outline=mix(deco, (0, 0, 0), .5))

    def car(s, d, x, y, tilt):
        d.ellipse([x - 40, y + 4, x + 40, y + 20], fill=(20, 10, 30))
        d.polygon([(x - 36, y + 8), (x - 30, y - 14 + tilt), (x + 30, y - 14 - tilt), (x + 36, y + 8)], fill=(110, 60, 210), outline=INK)
        d.polygon([(x - 20, y - 14), (x - 13, y - 29), (x + 13, y - 29), (x + 20, y - 14)], fill=(60, 40, 120), outline=INK)
        d.rectangle([x - 32, y - 20, x + 32, y - 16], fill=(255, 80, 150))
        for dx in (-24, 12):
            d.rectangle([x + dx, y - 7, x + dx + 12, y - 3], fill=(255, 60, 60))

    def foot(s, d, x, y, col, hit, side):
        skin, ink = (232, 170, 124), (40, 18, 22)
        if hit: y += 6
        d.ellipse([x - 20, 450, x + 20, 458], fill=(30, 14, 30, 200))
        sizes = [8, 8, 8, 9, 12] if side == 0 else [12, 9, 8, 8, 8]   # big toes inward
        tx = x - sum(sizes) / 2
        for w in sizes:
            d.ellipse([tx, y - 20 - w, tx + w, y - 8], fill=skin, outline=ink)
            d.ellipse([tx + 2, y - 18 - w, tx + w - 2, y - 13 - w], fill=col)
            tx += w
        d.rounded_rectangle([x - 22, y - 14, x + 22, y + 28], 16, fill=skin, outline=ink, width=2)
        for ex in (x - 9, x + 9):
            if hit: d.arc([ex - 4, y + 1, ex + 4, y + 9], 180, 360, fill=ink, width=2)
            else: d.ellipse([ex - 3, y, ex + 3, y + 6], fill=ink); d.point((ex - 1, y + 1), fill=WHITE)
        if hit: d.ellipse([x - 4, y + 11, x + 4, y + 18], fill=ink)
        else: d.arc([x - 5, y + 7, x + 5, y + 15], 20, 160, fill=ink, width=2)

    def tile(s, d, col, k, x, y):
        w, h = (29, 9) if s.style == "columns" else (25 * k + 2, 11 * k + 1)
        d.polygon([(x - w * .85, y - h), (x + w * .85, y - h), (x + w, y + h), (x - w, y + h)], fill=col, outline=mix(col, (0, 0, 0), .55))
        d.polygon([(x - w, y + h), (x + w, y + h), (x + w, y + h + 5 * k), (x - w, y + h + 5 * k)], fill=mix(col, (0, 0, 0), .4))
        d.polygon([(x, y - h * .6), (x + w * .22, y), (x, y + h * .6), (x - w * .22, y)], fill=mix(col, WHITE, .75))

    def cabin(s, d, t):
        dark, line = (26, 28, 34), (10, 10, 14)
        d.rectangle([0, 0, W, 62], fill=dark)
        d.polygon([(0, 62), (16, 62), (6, 330), (0, 330)], fill=dark)
        d.polygon([(W, 62), (W - 16, 62), (W - 6, 330), (W, 330)], fill=dark)
        d.rounded_rectangle([44, 70, 244, 122], 12, fill=(110, 140, 160), outline=line, width=4)
        for i, x in enumerate((95, 195)):
            d.ellipse([x - 19, 76, x + 19, 118], fill=(214, 160, 130), outline=line, width=2)
            d.chord([x - 21, 72, x + 21, 104], 180, 360, fill=(25, 20, 26) if i == 0 else (110, 50, 40))
            for e in (-8, 8):
                if i == 0: d.rectangle([x + e - 7, 92, x + e + 7, 99], fill=line)
                else:
                    d.ellipse([x + e - 3, 93, x + e + 3, 99], fill=line)
                    d.line([(x + e - 5, 87 if e < 0 else 91), (x + e + 5, 91 if e < 0 else 87)], fill=line, width=2)
            d.line([(x - 6, 109), (x + 6, 108)], fill=line, width=2)
        for x0, x1 in ((0, 70), (218, W)):
            d.rectangle([x0, 300, x1, 330], fill=(70, 74, 86), outline=line)
        said = next((l for l in reversed(s.lines) if l[0] <= t < l[0] + 3.0), None)
        if said:
            txt = said[1][:max(1, int((t - said[0]) * 18))]   # types out
            tw = min(W - 30, d.textlength(txt, font=s.font(12)) + 14); bx = min(W - 8 - tw / 2, 195)
            d.rounded_rectangle([bx - tw / 2, 130, bx + tw / 2, 150], 8, fill=(245, 236, 215), outline=line, width=2)
            d.text((bx, 140), txt, font=s.font(12), fill=(20, 14, 18), anchor="mm")

    def frame(s, t):
        bm, travel = s.bm, s.bm["travel"]
        idx = sum(1 for c in s.cuts if t >= c) - 1
        name, c = s.themes[idx % len(s.themes)]
        lc, rc = c[4], c[5]
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img, "RGBA"); d.fontmode = "1"
        s.background(d, c, t, idx)
        age, count = [9.0, 9.0], 0
        for n in s.notes:
            if n["t"] <= t:
                count += 1
                age[n["lane"]] = min(age[n["lane"]], max(0, t - n["t"] - n["hold"]))
        colx = lambda i: 80 + 128 * i
        def pos(i, q):
            if s.style == "columns": return colx(i), 96 + (PAD - 96) * q, 1
            return s.proj(i, q)
        if s.style == "columns":
            for i, col in enumerate((lc, rc)):
                d.rectangle([colx(i) - 33, 90, colx(i) + 33, PAD], fill=col + (45,), outline=col + (100,))
            # centre prop flips once per section
            u = min(1, (t - s.cuts[idx]) / .7) if idx else 1
            prop = Image.new("RGBA", (24, 70)); q = ImageDraw.Draw(prop)
            q.rounded_rectangle([3, 12, 21, 69], 6, fill=(190, 225, 245), outline=INK)
            q.rectangle([8, 3, 16, 12], fill=(220, 60, 60))
            prop = prop.rotate(360 * u, expand=True)
            img.paste(prop, (W // 2 - prop.width // 2, int(232 - prop.height / 2 - 60 * math.sin(math.pi * u))), prop)
        for i, col in enumerate((lc, rc)):
            fill = (255, 255, 255, 235) if age[i] < .12 else (0, 0, 0, 90)
            x = colx(i) if s.style == "columns" else s.proj(i, 1)[0]
            if s.style == "columns":
                d.ellipse([x - 36, PAD - 14, x + 36, PAD + 14], fill=fill, outline=col, width=4)
            else:
                d.polygon([(x - 31, PAD - 18), (x + 31, PAD - 18), (x + 38, PAD + 18), (x - 38, PAD + 18)], fill=fill, outline=col, width=3)
            if age[i] < .3:
                r = 30 + age[i] * 90
                d.ellipse([x - r, PAD - r * .4, x + r, PAD + r * .4], outline=(255, 255, 255, int(220 * (1 - age[i] / .3))), width=2)
                for j in range(8):
                    a = j * math.pi / 4
                    px, py = x + math.cos(a) * r, PAD + math.sin(a) * r * .5
                    d.rectangle([px, py, px + 2, py + 2], fill=col)
        for n in reversed(s.notes):   # far first
            dt = n["t"] - t
            if dt > travel or dt + n["hold"] < 0: continue
            i = n["lane"]; col = (lc, rc)[i]; p = 1 - max(dt, 0) / travel
            if n["hold"]:
                a, b = pos(i, 1 - min(travel, dt + n["hold"]) / travel), pos(i, p)
                d.polygon([(a[0] - 7 * a[2], a[1]), (a[0] + 7 * a[2], a[1]), (b[0] + 9 * b[2], b[1]), (b[0] - 9 * b[2], b[1])], fill=col + (210,))
            x, y, k = pos(i, p)
            if s.style == "drive":   # neon gate
                w, hh = 36 * k + 3, 50 * k + 4
                d.rectangle([x - w, y - hh, x + w, y], outline=col, width=max(1, int(5 * k)))
                d.rectangle([x - w * .6, y - hh - 12 * k, x + w * .6, y - hh], fill=(15, 8, 25), outline=col)
                s.text(d, (x, y - hh - 6 * k), "<<<" if i == 0 else ">>>", max(7, int(13 * k)), WHITE)
            else:
                s.tile(d, col, k, x, y)
        if s.style == "drive":
            past = [n for n in s.notes if n["t"] <= t]
            side = lambda n: W / 2 + (-30 if n["lane"] == 0 else 30)
            x, tilt = W / 2, 0
            if past:
                a = side(past[-2]) if len(past) > 1 else W / 2
                b, u = side(past[-1]), min(1, (t - past[-1]["t"]) / .18)
                x = a + (b - a) * u
                tilt = int((1 - u) * 6 * ((b > a) - (b < a)))
            s.car(d, x, 330, tilt)
        if s.style == "drama": s.cabin(d, t)

        # HUD
        if s.style in ("neon", "quest"):
            s.text(d, (W / 2, 22), s.title, 30, WHITE)
            s.text(d, (W / 2, 45), name if t - s.cuts[idx] < 2.5 else s.sub, 13, (255, 225, 130))
            d.rectangle([30, 59, W - 30, 63], fill=(30, 20, 45))
            d.rectangle([30, 59, 30 + (W - 60) * t / s.L, 63], fill=lc)
        elif s.style == "drama":
            s.text(d, (W / 2, 22), s.title, 18, WHITE)
            if t < 5: s.text(d, (W / 2, 45), s.sub, 11, (255, 190, 80))
        else:
            s.text(d, (W / 2, 16), s.brand, 13, WHITE)
            d.rounded_rectangle([28, 27, W - 28, 63], 4, fill=(12, 8, 24, 220), outline=lc if s.style == "drive" else rc, width=2)
            s.text(d, (W / 2, 37), s.title, 11, WHITE)
            wv = bm["wave"]
            for j in range(100):
                a = wv[int(j / 100 * (len(wv) - 1))]
                d.line([(44 + j * 2, 52 - a * 7), (44 + j * 2, 52 + a * 7)], fill=(90, 210, 255) if j / 100 < t / s.L else (100, 80, 110))
        if s.style != "drama":
            s.text(d, (W / 2 - (30 if s.style == "quest" else 0), 74), s.diff, 9, (255, 170, 80))
        if s.style == "quest":
            lost = max(0, int(100 * (1 - idx / max(1, len(s.cuts) - 1))))
            s.text(d, (W - 50, 74), "LOST %d%%" % lost, 9, (190, 255, 160), 80)
        for i, col in enumerate((lc, rc)):
            x = 70 + 148 * i
            s.foot(d, x, 420, col, age[i] < .14, i)
            s.text(d, (x, 472), ("LEFT", "RIGHT")[i], 13, col); s.text(d, (x, 487), "FOOT", 13, col)
        s.text(d, (W / 2, 408), str(count), 20, (255, 224, 110)); s.text(d, (W / 2, 426), "STEPS", 9, WHITE)
        if s.style in ("neon", "quest") and min(age) < .25:
            word = ("PERFECT!", "NICE!", "FIRE!")[count % 3]
            s.text(d, (80 if age[0] < age[1] else 208, 328), word, 11, (255, 230, 120))
            s.text(d, (W / 2, 328), "x%d COMBO" % count, 9, lc)
        if idx > 0:   # section transition
            u = t - s.cuts[idx]
            if s.style in ("neon", "drive") and u < .22:
                d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(190 * (1 - u / .22))))
            elif s.style == "world" and u < .4:
                rnd = random.Random(idx)
                for bx in range(0, W, 16):
                    for by in range(0, H, 16):
                        if rnd.random() > u / .4 + .25:
                            d.rectangle([bx, by, bx + 15, by + 15], fill=mix(c[1], WHITE, rnd.random() * .6))
            elif s.style in ("quest", "columns") and u < .6:
                r = u / .6 * 420
                d.ellipse([W / 2 - r, 230 - r, W / 2 + r, 230 + r], outline=(255, 255, 255, 200), width=5)
        if bm["drop"] and 0 <= t - bm["drop"] < .25:
            d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(170 * (1 - (t - bm["drop"]) / .25))))
        if t > s.L - 2.3:   # end card
            d.rounded_rectangle([30, 190, W - 30, 280], 6, fill=(18, 10, 32, 245), outline=lc, width=3)
            s.text(d, (W / 2, 212), "DID YOU GET", 15, WHITE, 215)
            s.text(d, (W / 2, 232), "ALL %d STEPS?" % len(s.notes), 15, WHITE, 215)
            s.text(d, (W / 2, 260), s.cta, 12, (255, 224, 110), 215)
        return img

def upscale(im):
    return im.resize((1152, 2048), Image.NEAREST).resize((1080, 1920), Image.BILINEAR)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("song"); p.add_argument("--style", required=True, choices=beatmap.STYLE)
    p.add_argument("--title", default="SONG NAME"); p.add_argument("--subtitle", default="USE YOUR FEET!")
    p.add_argument("--brand", default="YOUR CHANNEL"); p.add_argument("--difficulty", default="HARD")
    p.add_argument("--cta", default="FOLLOW FOR MORE")
    p.add_argument("--lines", help='drama only: json file [[seconds,"text"],...]')
    p.add_argument("--beatmap", help="use an edited beatmap.json")
    p.add_argument("--start", type=float, default=0); p.add_argument("--duration", type=float, default=60)
    p.add_argument("--preview", type=float, help="write one PNG at this second and stop")
    p.add_argument("-o", "--out", default="out.mp4")
    a = p.parse_args()
    bm = json.load(open(a.beatmap)) if a.beatmap else beatmap.build(a.song, a.style, a.start, a.duration)
    lines = json.load(open(a.lines)) if a.lines else []
    g = Game(bm, a.style, a.title, a.subtitle, a.brand, a.difficulty, a.cta, lines)
    if a.preview is not None:
        upscale(g.frame(a.preview)).save(a.out); return
    json.dump(bm, open(os.path.splitext(a.out)[0] + ".beatmap.json", "w"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
        "-r", "30", "-i", "-", "-ss", str(bm["start"]), "-t", str(bm["duration"]), "-i", a.song,
        "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-11:TP=-1", "-ar", "44100", "-c:v", "libx264",
        "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-shortest", a.out], stdin=subprocess.PIPE)
    for n in range(int(bm["duration"] * 30)):
        ff.stdin.write(upscale(g.frame(n / 30)).tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit("ffmpeg failed")
    print("wrote", a.out, "steps:", len(bm["notes"]))

if __name__ == "__main__":
    main()
