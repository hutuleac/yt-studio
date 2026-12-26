"""The scene catalogue. Every function returns one finished scene; references/scenes.md says when to use which.

Shared arguments: say = the narration (always required: it is the notes view and the text on phones),
note = small line under the drawing (source, or "Illustration" when the data is made up).
Headlines mark their accent with *stars*. `head` may be a string or [(beat, text), ...].
"""
import functools
import inspect
import math
import random

from kit import *  # noqa: F403  the primitives are this module's vocabulary


def scene(svg, say, title):
    if not str(say).strip():
        raise SystemExit(f"scene '{plain(title)}' has no say: phones and the notes view would be blank")
    return {"svg": svg, "say": say, "title": plain(title)}


def _title(h):
    return h if isinstance(h, str) else h[0][1]


# ---------- openings and words ----------
def cover(title, sub, say, art=None):
    size = 118
    while len(wrap(title, 800, size, "serif")) > 4:
        size -= 6
    ls = wrap(title, 800, size, "serif")
    top = 420 - (len(ls) - 1) * size * .5
    svg = floor(770)
    svg += "".join(fx("rise", text(90, top + n * size * 1.04, ln, size, "serif"), 0, .15 + n * .14, t=.9) for n, ln in enumerate(ls))
    b, _ = block(94, top + len(ls) * size * 1.04, sub, 720, 36, "sans", "soft")
    svg += fx("fade", b, 0, .8)
    svg += art or (fx("rise", window(980, 300, 500, 350, "", "night"), 0, .2)
                   + lines(1020, 400, 330, 7, 4, 32, 11, ("onnight", "c"), 0, .7, .13)
                   + fx("drop", pip(1330, 772, 1.35, arm="wave"), 0, .9))
    return scene(svg, say, title)


def quote(words, who, say, role="", mark=None):
    """mark: the exact phrase inside `words` to set in the accent colour."""
    if mark and mark not in words:
        raise SystemExit(f"quote mark not found in the quote: {mark}")
    size = 74 if len(words) < 130 else 60 if len(words) < 210 else 50
    ls = wrap("“" + (words.replace(mark, f"*{mark}*") if mark else words) + "”", 1330, size, "serif")
    y = 430 - (len(ls) - 1) * size * .6
    svg = "".join(fx("rise", text(130, y + n * size * 1.22, ln, size, "serif"), 0, .15 + n * .12) for n, ln in enumerate(ls))
    yy = y + len(ls) * size * 1.22 + 50
    svg += fx("growx", rect(130, yy - 34, 90, 8, "a", 4), 0, .6)
    svg += fx("fade", text(250, yy - 18, who, 38) + text(250, yy + 28, role, 30, fill="soft"), 0, .8)
    return scene(svg, say, who + ": " + words[:70])


def number(value, label, say, head="", pre="", suf="", dec=0, note=""):
    """One number, as big as the stage."""
    w = len(f"{pre}{value:,.{dec}f}{suf}")
    size = round(min(400, 1400 / (w * .5)))
    svg = (heads(head) if head else "") + count(800, 560, {0: value}, size, fill="a", anchor="middle", pre=pre, suf=suf, dec=dec, dur=1.8)
    lb, _ = block(800, 690, label, 1200, 46, "sans", "ink", "middle", 1.3)
    return scene(svg + fx("rise", lb, 0, 1.2) + foot(note), say, head or f"{pre}{value}{suf} {label}")


def closing(title, say, sub="", cta=""):
    ls = wrap(title, 900, 124, "serif")
    top = 360 - (len(ls) - 1) * 40
    svg = f'<rect x="1040" y="770" width="4000" height="3000" fill="var(--sand)"/>'
    svg += "".join(fx("rise", text(90, top + n * 130, ln, 124, "serif"), 0, .15 + n * .14) for n, ln in enumerate(ls))
    yy = top + len(ls) * 130
    if sub:
        b, h = block(94, yy, sub, 820, 36, "sans", "soft", lead=1.35)
        svg += fx("fade", b, 0, .7)
        yy += h
    if cta:
        w = len(cta) * 34 * .55 + 60
        svg += fx("pop", pill(94 + w / 2, yy + 40, cta, size=34, w=w), 0, 1)
    svg += fx("right", pip(1290, 772, 1.7, arm="wave"), 0, .5)
    for n, (x, y, c) in enumerate(((1190, 330, "ink"), (1330, 240, "a"), (1460, 350, "b"))):
        svg += fx("pop", loop("bob", icon("chat", x, y, .9, c), 3 + n * .4), 0, 1.1 + n * .2)
    return scene(svg, say, title)


# ---------- quantities ----------
def waffle(value, label, say, rest="", head="", note=""):
    """A share of 100. The number and the squares count together."""
    svg = heads(head) if head else ""
    y0 = 235 if head else 150
    s = 60 if head else 66
    svg += count(90, y0 + 240, {0: value}, 260, fill="b", suf="%", dur=1.8, d=.6)
    lb, h = block(98, y0 + 340, label, 640, 56)
    svg += fx("rise", lb, 0, .8)
    for n in range(100):
        x, y = 830 + n % 10 * s, y0 + n // 10 * s
        svg += rect(x, y, s - 7, s - 7, "sand", 7)
        if n < value:
            svg += fx("fade quick", rect(x, y, s - 7, s - 7, "b", 7), 0, .6 + 1.8 * ease_time((n + 1) / value))
        elif rest:
            svg += fx("pop", rect(x, y, s - 7, s - 7, "a", 7), 1, (n - value) * .09)
    if rest:
        svg += fx("fade", rect(98, y0 + 340 + h, 34, 34, "a", 6) + text(150, y0 + 369 + h, rest, 36), 1, .3)
    return scene(svg + foot(note), say, head or f"{value}% {label}")


def bars(head, items, say, suf="", dec=0, note="", hot=0):
    """items: [(label, value)]. One shared scale from zero. hot: index of the bar that matters."""
    top, n = max(v for _, v in items), len(items)
    step = min(150, 560 / n)
    h = step * .52
    y0 = 250 + (560 - step * n) / 2
    svg = heads(head)
    for i, (lb, v) in enumerate(items):
        y, w = y0 + i * step, max(6, 860 * v / top)
        svg += text(430, y + h * .5 + 13, lb, fit(lb, 330, 38), anchor="end") + rect(460, y, 860, h, "sand", 8)
        svg += fx("growx", rect(460, y, w, h, "a" if i == hot else "b", 8), 0, .4 + i * .18, t=1.4)
        size = min(50, round(165 / (len(f"{v:,.{dec}f}{suf}") * .54)))
        svg += count(1345, y + h * .5 + 17, {0: v}, size, fill="a" if i == hot else "ink", suf=suf, dec=dec, dur=1.4, d=.4 + i * .18)
    return scene(svg + foot(note), say, _title(head))


def gauges(head, items, say, note=""):
    """items: [(label, percent, 'bad'|'ok')]. A machine under load beside its meters."""
    spin = "".join(f'<rect x="-6" y="-66" width="12" height="32" rx="6" fill="var(--onnight)" opacity="{.15+.85*i/11:.2f}" transform="rotate({i*30})"/>' for i in range(12))
    svg = heads(head) + fx("rise", laptop(440, 700, 1.15, at(0, -168, f'<g class="loop orbit" style="--l:1.1s;animation-timing-function:steps(12)">{spin}</g>')), 0, .1)
    for i, (lb, v, tone) in enumerate(items):
        y, c = 300 + i * (420 / len(items)), "ok" if tone == "ok" else "a"
        svg += text(890, y, lb, 40) + count(1510, y, {0: v}, 44, "sans", c, "end", suf="%", d=.4 + i * .2, dur=1.4)
        svg += rect(890, y + 24, 620, 48, "sand", 8) + fx("growx", rect(890, y + 24, max(6, 6.2 * v), 48, c, 8), 0, .4 + i * .2, t=1.4)
    return scene(svg + foot(note), say, _title(head))


def line(head, series, xs, say, ymax=None, note="", unit="", step=False):
    """series: [(name, [y...], colour)] over the shared numeric xs. step=True for values that jump."""
    top = ymax or max(max(ys) for _, ys, _ in series)
    x0, x1, y0, y1 = 170, 1300, 740, 250

    def px(x):
        return round(x0 + (x - xs[0]) / (xs[-1] - xs[0]) * (x1 - x0), 1)

    def py(v):
        return round(y0 - v / top * (y0 - y1), 1)

    svg = heads(head)
    grid = top / 5 if top % 5 == 0 else top / 4
    for i in range(int(round(top / grid)) + 1):
        v = i * grid
        svg += rect(x0, py(v) - 1, x1 - x0, 2, "line", 0) + text(x0 - 24, py(v) + 11, f"{v:g}", 30, fill="soft", anchor="end")
    marks = [xs[round(i * (len(xs) - 1) / 5)] for i in range(6)] if len(xs) > 6 else xs
    if len(xs) > 6 and xs[-1] - xs[0] > 12:
        gap = next(g for g in (5, 10, 20, 50, 100, 1000, 10 ** 9) if (xs[-1] - xs[0]) / g <= 7)
        marks = [x for x in range(int(xs[0]), int(xs[-1]) + 1) if x % gap == 0]
    svg += "".join(text(px(x), y0 + 50, f"{x:g}", 30, fill="soft", anchor="middle") for x in marks)
    if unit:
        svg += text(x0, y1 - 32, unit, 30, fill="soft")
    ends = []
    for i, (name, ys, c) in enumerate(series):
        d = f"M{px(xs[0])} {py(ys[0])}"
        for j in range(1, len(xs)):
            d += f"H{px(xs[j])}V{py(ys[j])}" if step else f"L{px(xs[j])} {py(ys[j])}"
        svg += fx("draw", path(d, c, 9, draw=True), i, .4, t=2.2)
        ly = py(ys[-1])
        while ends and min(abs(ly - e) for e in ends) < 116:
            ly += -6 if py(ys[-1]) <= min(ends) else 6
        ends.append(ly)
        svg += fx("pop", circle(px(xs[-1]), py(ys[-1]), 15, c), i, 2.3)
        svg += count(x1 + 36, ly + 20, {i: ys[-1]}, 72, fill=c, d=2, dur=.6) if i == 0 else fx("fade", text(x1 + 36, ly + 20, f"{ys[-1]:g}", 72, "serif", c), i, 2.2)
        svg += fx("fade", text(x1 + 36, ly + 56, name, fit(name, 240, 30), fill="ink"), i, 2.2)
    return scene(svg + foot(note), say, _title(head))


def shrink(start, end, unit, files, say, keep=2, note=""):
    """Long documents drop their lines until only `keep` are left. end: text such as '1 or 2'."""
    svg, r = "", random.Random(3)
    for f, name in enumerate(files[:3]):
        x = 90 + f * 310
        gone = 1 if f else None
        body = card(x, 130, 285, 650) + f'<path d="M{x} 190v-48a12 12 0 0 1 12-12h261a12 12 0 0 1 12 12v48z" fill="var(--sand)"/>' + text(x + 20, 171, name, fit(name, 245, 28, "mono"), "mono")
        svg += body if gone is None else fx("fade", body, 0, 0, gone)
        for i in range(24):
            c = "a" if i in (6, 15) and f == 0 else "ink" if i % 6 == 0 else "stone"
            bar = rect(x + 22, 218 + i * 23, round(240 * (r.uniform(.4, .75) if i % 6 == 0 else r.uniform(.5, 1))), 9, c, 4)
            if f == 0 and c == "a" and (i == 6 or keep > 1):
                svg += fx("growx", rect(x + 22, 212 + i * 23, 240, 24, "a", 5), 1, .5) + fx("growx", bar, 0, .2 + i * .02, 1)
            else:
                svg += fx("fall", fx("growx", bar, 0, .2 + i * .02 + f * .1, t=.4), 0, r.uniform(0, .5), 1)
    svg += fx("fade", count(1080, 440, {0: start}, 210, d=.5, dur=1.6), 0, 0, 1)
    svg += fx("pop", text(1080, 440, end, fit(end, 440, 210, "serif"), "serif", "a"), 1, .7)
    svg += text(1088, 530, unit, 46)
    return scene(svg + foot(note), say, f"{start} to {end} {unit}")


def matrix(rows, cols, stages, say, head="", note=""):
    """Checks per row and column. stages: [(big, unit, [[1|0|None...]...])], one beat each."""
    svg = heads(head) if head else ""
    top = 215 if head else 120
    rh = min(112, (790 - top - 70) / len(rows))
    cw = min(175, 400 / len(cols))
    left, x0 = 600, 1510 - 40 - cw / 2 - (len(cols) - 1) * cw
    svg += card(left - 40, top, 1510 - left + 40, rh * len(rows) + 84)
    svg += "".join(text(x0 + c * cw, top + 50, n, fit(n, cw - 8, 28), fill="soft", anchor="middle") for c, n in enumerate(cols))
    r = min(30, rh * .34)
    for i, name in enumerate(rows):
        y = top + 84 + (i + .5) * rh
        svg += (rect(left, y - rh / 2 - 1, 1470 - left, 2, "line", 0) if i else "") + text(left, y + 12, name, fit(name, x0 - left - 60, 36))
        svg += "".join(circle(x0 + c * cw, y, r, "none", "line", 3) for c in range(len(cols)))
    for b, (big, unit, marks) in enumerate(stages):
        out = b + 1 if b + 1 < len(stages) else None
        size = fit(big, 400 if big[:1].isdigit() else 330, 330, "serif")
        svg += fx("rise", text(90, 480, big, size, "serif", "a") + block(98, 566, unit, 420, 46 if len(unit) < 16 else 38, "sans", lead=1.25)[0], b, .1, out, t=.9)
        for i, row in enumerate(marks):
            for c, m in enumerate(row):
                if m is not None:
                    svg += fx("pop", tick(x0 + c * cw, top + 84 + (i + .5) * rh, r, bool(m)), b, .5 + (i * len(cols) + c) * .1, out)
    return scene(svg + foot(note), say, head or f"{stages[0][0]} {stages[0][1]}")


# ---------- comparisons ----------
def versus(left, right, rows, say, note=""):
    """Then and now. Each beat strikes one old habit out and brings in its replacement."""
    svg = fx("rise", text(90, 170, left, 92, "serif"), 0, .1) + fx("rise", text(850, 170, right, 92, "serif", "a"), 0, .3)
    h = min(195, 590 / len(rows))
    for i, (old, new) in enumerate(rows):
        y = 230 + i * h
        mid = y + (h - 20) / 2
        so, sn = fit(old, 500, 50, "serif"), fit(new, 600, 50, "serif")
        svg += fx("rise", card(90, y, 1420, h - 20) + text(130, mid + 16, old, so, "serif"), 0, .3 + i * .12)
        w = len(plain(old)) * so * WIDTH["serif"]
        svg += fx("growx", rect(118, mid - 3, min(w + 24, 560), 7, "a", 3), i + 1, 0, t=.5)
        svg += fx("wipe", arrow(720, mid, 800, "soft"), i + 1, .35, t=.3) + fx("left", text(850, mid + 16, new, sn, "serif", "b"), i + 1, .5)
    return scene(svg + foot(note), say, f"{left} / {right}")


def pick(head, yes, no, say, note="", flag="flag"):
    """Two approaches, one crossed out. yes/no: (title, [points])."""
    svg = heads(head) + fx("left", rect(90, 220, 690, 570, "b", 12) + text(140, 320, yes[0], 84, "serif", "onb"), 0, .2)
    svg += fx("right", rect(820, 220, 690, 570, "sand", 12) + text(870, 320, no[0], 84, "serif"), 0, .4)
    for i, p in enumerate(yes[1]):
        svg += fx("left", icon("check", 164, 407 + i * 78, .6, "onb", 8) + text(204, 420 + i * 78, p, fit(p, 520, 40), fill="onb"), 0, .7 + i * .15)
    for i, p in enumerate(no[1]):
        svg += fx("left", rect(870, 385 + i * 78, 46, 46, "card", 8) + text(893, 420 + i * 78, str(i + 1), 28, anchor="middle") + text(940, 420 + i * 78, p, fit(p, 530, 40)), 0, .8 + i * .15)
    svg += fx("draw", path("M856 760L1474 250", "a", 22, draw=True), 1, 0, t=.6)
    svg += fx("drop", pip(620, 790, 1.05, "onb", arm="up"), 1, .5)
    return scene(svg + foot(note), say, _title(head))


def rewrite(head, before, after, say, note=""):
    """Two texts with their telling phrases lit up. before/after: (label, text with [phrases], verdict)."""
    svg, size, cw, lh = heads(head), 34, 34 * .6, 56

    def panel(y, label, body, verdict, tone, b, out=None):
        flat = body.replace("[", "").replace("]", "")
        ls = wrap(flat, 1330, size, "mono")
        spots, cursor = [], 0
        for part in body.split("[")[1:]:
            p = part.split("]")[0]
            cursor = flat.index(p, cursor)
            spots.append((cursor, cursor + len(p)))
            cursor += len(p)
        h = 110 + len(ls) * lh
        s = rect(90, y, 1420, h, "night", 12) + text(130, y + 54, label, 28, "mono", "onnight2")
        delay, pos = .5, 0
        for i, ln in enumerate(ls):
            for a, z in spots:
                lo, hi = max(a, pos), min(z, pos + len(ln))
                if lo < hi:
                    s += fx("growx", rect(130 + (lo - pos) * cw - 5, y + 72 + i * lh, (hi - lo) * cw + 10, 46, tone, 5), b, delay, t=.4)
                    delay += .22
            pos += len(ln) + 1
        # lit phrases need the text colour that belongs to their highlight
        pos = 0
        for i, ln in enumerate(ls):
            s += f'<text x="130" y="{y+106+i*lh}" class="mono" font-size="{size}" fill="var(--onnight)">{esc(ln)}</text>'
            for a, z in spots:
                lo, hi = max(a, pos), min(z, pos + len(ln))
                if lo < hi:
                    s += fx("wipe", f'<text x="{130+(lo-pos)*cw:.1f}" y="{y+106+i*lh}" class="mono" font-size="{size}" fill="var(--on{tone})">{esc(ln[lo-pos:hi-pos])}</text>', b, .5, t=.5)
            pos += len(ln) + 1
        s += fx("rise", text(130, y + h + 58, verdict, 40, "serif", tone), b, .9)
        return fx("rise", s, b, .1, out), h

    one, h1 = panel(210, *before, "a", 0)
    two, h2 = panel(210 + h1 + 100, *after, "b", 1)
    if 210 + h1 + 100 + h2 + 70 > 880:
        raise SystemExit(f"rewrite '{plain(_title(head))}': the two texts are too long for one scene, shorten them")
    return scene(svg + one + two, say, _title(head))


def receipts(head, left, right, say, note=""):
    """Two sums side by side. left/right: (title, [(label, amount, hot)], total, colour)."""
    svg = heads(head)
    for k, (title, items, total, c) in enumerate((left, right)):
        x, h = 230 + k * 610, 330 + 56 * max(len(left[1]), len(right[1]))
        t = 200 + (610 - h) / 2
        svg += fx("rise", card(x, t, 530, h) + text(x + 44, t + 80, title, 54, "serif"), 0, .1 + k * .2)
        for i, (lb, amt, hot) in enumerate(items):
            y, f = t + 145 + i * 56, c if hot else "ink"
            svg += fx("fade", text(x + 44, y, lb, 34, fill=f) + text(x + 486, y, amt, 34, fill=f, anchor="end"), 0 if not hot else 1, .4 + i * .14)
        yy = t + 145 + len(items) * 56
        svg += path(f"M{x+44} {yy-18}H{x+486}", "stone", 3)
        svg += fx("pop", text(x + 486, yy + 130, total, 150, "serif", c, "end"), 2, k * .5)
    return scene(svg + foot(note), say, _title(head))


def seesaw(head, heavy, light, say, note=""):
    """Weight against weight. heavy/light: (number, label). The beam gives a little when the light side lands, no more."""
    def stack(n, x):
        n, r = min(n, 60), random.Random(5)
        th = min(9, 330 / max(n, 1))
        return "".join(fx("drop", rect(x - 105, -22 - (i + 1) * th, round(210 * r.uniform(.8, 1)), th * .62, "ink" if i % 6 == 0 else "stone", 2), 0, .3 + i * .03) for i in range(n))
    beam = rect(-560, -14, 1120, 28, "c", 14)
    left = stack(heavy[0], -430)
    right = fx("drop", rect(325, -52, 210, 30, "a", 6), 1, 0)
    svg = heads(head) + floor(790, "night") + '<path d="M730 790L800 610L870 790Z" fill="var(--stone)"/>'
    svg += at(800, 598, mv(beam + left + right, {0: (0, 0, -9), 1: (0, 0, -7.5)}, .8, .35))
    svg += fx("rise", count(560, 440, {0: heavy[0]}, 190, d=.3, dur=1.5) + text(566, 500, heavy[1], 38), 0, .3)
    svg += fx("pop", text(1240, 370, light[0], 190, "serif", "a", "middle") + text(1240, 428, light[1], 38, anchor="middle"), 1, .4)
    return scene(svg + (fx("fade", text(800, 852, note, 28, fill="onnight", anchor="middle"), 0, .7) if note else ""), say, _title(head))


def race(head, left, right, say, note=""):
    """The same job done twice. left/right: (title, has_file, passed)."""
    svg = heads(head)
    for k, (title, has, ok) in enumerate((left, right)):
        x = 90 + k * 725
        svg += fx("rise", card(x, 200, 695, 610), 0, .1 + k * .15) + fx("fade", text(x + 347, 285, title, 56, "serif", "a" if k else "ink", "middle"), 0, .3)
        doc = card(x + 60, 350, 190, 220) + lines(x + 82, 400, 150, 5, k + 2, 30, 10, d=.5) if has else \
            f'<rect x="{x+60}" y="350" width="190" height="220" rx="12" fill="none" stroke="var(--stone)" stroke-width="4" stroke-dasharray="14 12"/>'
        svg += fx("fade", doc, 0, .4) + fx("pop", pip(x + 460, 575, 1.15, mood=k), 0, .5)
        c = "ok" if ok else "a"
        svg += rect(x + 60, 625, 575, 40, "sand", 8) + fx("growx", rect(x + 60, 625, 575, 40, "b", 8), 1, 0, t=1.2 + k * .5)
        svg += fx("fade", rect(x + 60, 625, 575, 40, c, 8), 1, 1.2 + k * .5) + fx("pop", tick(x + 347, 735, 36, ok), 1, 1.3 + k * .5)
    return scene(svg + foot(note), say, _title(head))


# ---------- processes ----------
def juggle(head, tabs, say, badge="Waiting", ends=("Switching", "Work"), note=""):
    """One person, many windows: a badge hops around while a bar fills with overhead."""
    n = len(tabs)
    if not 3 <= n <= 6:
        raise SystemExit("juggle takes 3 to 6 tabs")
    w, svg = (1420 - (n - 1) * 24) / n, heads(head)
    for i, t in enumerate(tabs):
        x = 90 + i * (w + 24)
        svg += fx("rise", window(x, 220, w, 330, t) + "".join(rect(x + 24, 310 + j * 24, w * q, 8, "night3", 4) for j, q in enumerate((.5, .66, .4, .6)))
                  + pip(x + w / 2, 542, .62, "night3", still=True), 0, .1 + i * .1)
    order = ([0, 3, 1, 4, 2, 5] if n > 4 else [0, 2, 1, 3])
    order = [o for o in order if o < n]
    uid = f"hop{n}{len(plain(_title(head)))}"
    keys = "".join(f"{100*k/n:.1f}%{{transform:translateX({o*(w+24):.0f}px)}}" for k, o in enumerate(order)) + f"100%{{transform:translateX({order[0]*(w+24):.0f}px)}}"
    hot = rect(98, 284, w - 16, 116, "a", 8) + text(90 + w / 2, 354, badge, fit(badge, w - 40, 36), fill="ona", anchor="middle") + pip(90 + w / 2, 542, .62)
    cur = at(90 + w * .72, 505, '<path d="M0 0V44L11 34L19 52L28 48L20 31H35Z" fill="var(--card)" stroke="#14171A" stroke-width="3"/>')
    svg += (f"<style>@keyframes {uid}{{{keys}}}</style>" + fx("fade", loop(uid, hot, n * .9) + loop(uid + " glide", cur, n * .9, .25), 0, .8))
    svg += f"<style>.{uid}{{animation-name:{uid};animation-timing-function:step-end}}.glide{{animation-timing-function:cubic-bezier(.7,0,.2,1)!important}}</style>"
    svg += rect(90, 610, 1420, 74, "sand", 8)
    fill = rect(90, 610, 1180, 74, "a", 8) + "".join(rect(90 + 160 * (j + 1), 610, 13, 74, "b", 0) for j in range(7))
    svg += fx("wipe steady", fill, 0, 1, t=8)
    svg += text(90, 736, ends[0], 36, fill="a") + text(1510, 736, ends[1], 36, fill="b", anchor="end")
    return scene(svg + foot(note), say, _title(head))


def fanout(head, task, parts, say, ask=None, kicker="Project", note="", progress=True):
    """One thing splits into parallel parts. ask: (index, question) comes back to a person on the last beat.
    progress=False drops the bars, for parts that are choices and not work under way."""
    n = len(parts)
    h = min(130, 560 / n - 22)
    ys = [230 + i * (h + 22) for i in range(n)]
    mid = (ys[0] + ys[-1] + h) / 2
    svg = heads(head) + "".join(ghost(900, y, 610, h) for y in ys)
    ls = wrap(task, 380, 56, "serif")
    svg += fx("left", rect(90, mid - 165, 430, 330, "night", 12) + text(130, mid - 100, kicker, 32, fill="c2")
              + "".join(text(130, mid - 36 + i * 60, ln, 56, "serif", "onnight") for i, ln in enumerate(ls)) + pip(410, mid + 158, .62), 0, .3)
    svg += fx("draw", path(f"M520 {mid}H700", "a", 5, draw=True), 1, 0, t=.35)
    for i, (y, p) in enumerate(zip(ys, parts)):
        svg += fx("draw", path(f"M700 {mid}V{y+h/2}H900", "a", 5, draw=True), 1, .3, t=.55)
        svg += fx("left", card(900, y, 610, h) + pip(970, y + h / 2 + 42, .42, mood=i * .7) + text(1040, y + h / 2 - (4 if progress else -13), p, fit(p, 440, 38))
                  + (rect(1040, y + h / 2 + 18, 430, 14, "sand", 7) if progress else ""), 1, .8 + i * .2)
        full = (.9, .62, .4, .55, .7, .8)[i % 6]
        if progress:
            svg += fx("growx", rect(1040, y + h / 2 + 18, 430 * full, 14, "b", 7), 1, 1.3 + i * .2, t=3)
    if ask:
        i, q = ask
        y = ys[i]
        svg += fx("fade", rect(900, y, 610, h, "none", 12, "a", 6), 2, 0)
        svg += fx("pop", pill(710, y + h / 2, q, size=fit(q, 290, 34), w=330, h=78), 2, .3)
        svg += fx("rise", person(270, mid + 360, .6, "ink") + fx("pop", circle(345, mid + 215, 36, "a") + text(345, mid + 231, "1", 44, "serif", "ona", "middle"), 2, .8), 2, .4)
    return scene(svg + foot(note), say, _title(head))


def months(head, names, switch, say, before="laptop", after="cloud", note=""):
    """A grid of periods that flips from one state to another at index `switch`."""
    def art(kind, c):
        if kind == "laptop":
            return laptop(105, 200, .25) + pip(105, 188, .3, still=True)
        if kind == "cloud":
            return cloud(93, 158, .42) + pip(103, 188, .42, still=True)
        return icon(kind, 105, 140, 1.4, c)
    svg, n = heads(head), len(names)
    left, top = 800 - (min(n, 6) * 240 - 25) / 2, 230 if n > 6 else 350
    for i, nm in enumerate(names):
        x, y = left + i % 6 * 240, top + i // 6 * 270
        new = i >= switch
        t = rect(0, 0, 215, 240, "b" if new else "sand", 12) + text(20, 46, nm, 32, fill="onb" if new else "ink") + art(after if new else before, "onb" if new else "ink")
        svg += ghost(x, y, 215, 240) + fx("drop" if new else "rise", at(x, y, t), 1 if new else 0, .2 + (i - switch if new else i) * .12)
    return scene(svg + foot(note), say, _title(head))


def sorter(head, items, say, yes="Runs", no="Asks you", judge="The checker", note="", person_waits=True):
    """A checker sends each item one way or the other. items: [(name, True|False)], one beat each.
    person_waits=False when the right side is a loss and not somebody who gets asked."""
    svg = heads(head)
    svg += fx("rise", rect(90, 215, 440, 580, "card", 12, "ok", 5) + text(310, 285, yes, fit(yes, 380, 50, "serif"), "serif", "ok", "middle"), 0, .1)
    svg += fx("rise", rect(1070, 215, 440, 580, "card", 12, "a", 5) + text(1290, 285, no, fit(no, 380, 50, "serif"), "serif", "a", "middle") + (person(1290, 792, .9) if person_waits else ""), 0, .25)
    svg += fx("pop", pip(800, 740, 1.35, "b", glasses=True), 0, .4) + fx("fade", text(800, 795, judge, 34, anchor="middle"), 0, .7)
    ny = nn = 0
    for i, (nm, ok) in enumerate(items):
        b, x = i + 1, 310 if ok else 1290
        y = 350 + (ny if ok else nn) * 84
        ny, nn = ny + ok, nn + (not ok)
        size = fit(nm, 350, 32, "mono")
        neutral = pill(0, 0, nm, "night", "onnight", size, "mono", 390, 66)
        tone = fx("fade", pill(0, 0, nm, "ok" if ok else "a", None, size, "mono", 390, 66), b, .55)
        svg += fx("drop", at(0, 0, mv(neutral + tone, {0: (800, 400), b: (x, y)}, .6, .75)), b, 0)
        if not ok and person_waits:
            svg += fx("pop", text(1440, 620, "?", 130, "serif", "a", "middle"), b, 1.4)
    if nn > 2 or ny > 5:
        raise SystemExit("sorter fits at most 5 items on the left and 2 on the right")
    return scene(svg + foot(note), say, _title(head))


def candle(stages, say, note=""):
    """Something running out. stages: [(label, words, level 0..1)]; the same candle burns through all of them."""
    base, full = 730, 470
    svg = floor(760)
    levels = {b: (0, round(full * (1 - lv))) for b, (_, _, lv) in enumerate(stages)}
    wax = mv(rect(1165, base - full, 170, full + 40, "onnight", 8, "stone", 3), levels, 1.6)
    svg += f'<clipPath id="cut"><rect x="1000" y="-400" width="500" height="{base+400}"/></clipPath><g clip-path="url(#cut)">{wax}</g>'
    flame = loop("glow", circle(1250, base - full - 78, 128, "glow"), 2.6) + path(f"M1250 {base-full}v-30", "ink", 7) + loop(
        "flicker", f'<path d="M1250 {base-full-172}C1300 {base-full-105} 1290 {base-full-26} 1250 {base-full-26}S1200 {base-full-105} 1250 {base-full-172}Z" fill="var(--c)"/>'
        f'<path d="M1250 {base-full-104}C1272 {base-full-74} 1268 {base-full-34} 1250 {base-full-34}S1228 {base-full-74} 1250 {base-full-104}Z" fill="var(--onnight)"/>', .9)
    lit = [b for b, s in enumerate(stages) if s[2] <= 0]
    svg += mv(fx("fade", flame, 0, .2, lit[0] if lit else None), levels, 1.6) + rect(1090, base, 320, 32, "stone", 16)
    if lit:
        svg += "".join(fx("rise", loop("bob", path(f"M{1240+q*14} {base-20-q*40}q-14 -20 0 -40t0 -40", "stone", 6), 3 + q), lit[0], 1.2 + q * .2) for q in range(2))
    for b, (lb, words, _) in enumerate(stages):
        out = b + 1 if b + 1 < len(stages) else None
        size = 104 if len(words) < 26 else 78 if len(words) < 60 else 62
        t, _ = block(90, 330, words, 880, size)
        svg += fx("rise", (text(94, 190, lb, 54, "serif", "a") if lb else "") + t, b, .25 if b else .1, out)
    return scene(svg + (fx("fade", text(94, 830, note, 28, fill="ink"), 0, .7) if note else ""), say, stages[0][1])


def umbrella(first, then, label, fixes, say, note=""):
    """A fix that outlives its problem: the rain stops, the umbrella stays up."""
    r = random.Random(9)
    drops = "".join(loop("rain", f'<path d="M{x} {y}l-14 44" stroke="var(--b)" stroke-width="6" stroke-linecap="round"/>', r.uniform(.5, .8), -r.random())
                    for x, y in ((r.randrange(-200, 1800), r.randrange(150, 720)) for _ in range(70)))
    svg = f'<clipPath id="dry"><path d="M-3000 -500H4600V760H1200V430H640V760H-3000Z"/></clipPath>'
    svg += fx("fade", f'<g clip-path="url(#dry)">{drops}</g>', 0, .1, 1)
    clouds = "".join(cloud(x, y, s, "stone", "stone") for x, y, s in ((60, 40, 1.2), (560, 70, .95), (1010, 40, 1.15), (1490, 75, 1)))
    svg += mv(clouds, {0: (0, 0), 1: (0, -520)}, 1.4) + fx("rise", loop("glow", circle(1330, 230, 100, "a"), 5), 1, .6) + floor(760)
    svg += rect(913, 440, 14, 290, "ink", 7)
    svg += '<path d="M640 460Q670 215 920 215T1200 460Q1165 425 1130 460Q1095 425 1060 460Q1025 425 990 460Q955 425 920 460Q885 425 850 460Q815 425 780 460Q745 425 710 460Q675 425 640 460Z" fill="var(--b)"/>'
    svg += text(920, 370, label, fit(label, 300, 54, "serif"), "serif", "onb", "middle")
    svg += pip(805, 764, 1.2)
    for i, f in enumerate(fixes[:3]):
        svg += fx("drop", pill(600, 730 - i * 62, f, ("a", "night", "c")[i], ("ona", "onnight", "onc")[i], fit(f, 180, 30), w=200, h=56), 0, .3 + i * .2)
    svg += fx("rise", text(90, 850, first, 64, "serif"), 0, .1, 1) + fx("rise", text(90, 850, then, 64, "serif"), 1, .5)
    return scene(svg + (fx("fade", text(1510, 846, note, 28, anchor="end"), 0, .7) if note else ""), say, first)


def steps(items, say, note=""):
    """Numbered steps, one at a time. items: [(title, detail, art)], art = ('cmd'|'ask', text) | ('add', bad, line, file) | ('icon', name)."""
    svg = ""
    for b, (title, detail, art) in enumerate(items):
        out = b + 1 if b + 1 < len(items) else None
        s = text(90, 270, str(b + 1), 250, "serif", "a") + text(275, 260, title, fit(title, 1230, 124, "serif"), "serif")
        s += block(94, 372, detail, 1380, 42, "sans", "soft", lead=1.3)[0]
        if art[0] in ("cmd", "ask"):
            size = fit(art[1], 1320, 46, "mono")
            s += rect(90, 500, 1420, 130, "night", 12) + text(130, 582, "$" if art[0] == "cmd" else ">", size, "mono", "c2")
            s += fx("wipe steady", text(130 + size * 1.2, 582, art[1], size, "mono", "onnight"), b, .7, t=1.3)
        elif art[0] == "add":
            for i in range(2):
                s += fx("left", card(90, 470 + i * 150, 560, 126) + text(130, 470 + i * 150 + 80, art[1], fit(art[1], 380, 46, "mono"), "mono"), b, .5 + i * .35)
                s += fx("pop", tick(590, 533 + i * 150, 36, False), b, .8 + i * .35)
            s += fx("wipe", arrow(690, 610, 800), b, 1.5, t=.3) + fx("right", card(840, 470, 670, 276) + rect(840, 470, 670, 64, "sand", 12) + text(866, 513, art[3], 30, "mono"), b, 1.6)
            s += fx("growx", rect(880, 575, 590, 90, "a", 8), b, 2.1, t=.5) + fx("fade", text(910, 633, art[2], fit(art[2], 530, 38, "mono"), "mono", "ona"), b, 2.4)
        else:
            s += fx("pop", rect(90, 480, 260, 260, "b", 26) + icon(art[1], 220, 610, 2.6, "onb", 4), b, .5)
        s = fx("fade", s, b, .1, out)
        svg += s
    dots = "".join(circle(98 + i * 46, 830, 11, "sand") + fx("pop", circle(98 + i * 46, 830, 11, "a"), i, .1) for i in range(len(items)))
    return scene(svg + dots + (fx("fade", text(1510, 842, note, 28, fill="soft", anchor="end"), 0, .7) if note else ""), say, items[0][0])


def locks(head, items, say, note=""):
    """Things that stay protected. items: [(label, icon)]."""
    n = len(items)
    w, svg = (1420 - (n - 1) * 30) / n, heads(head)
    for i, (lb, ic) in enumerate(items):
        x = 90 + i * (w + 30)
        svg += fx("rise", card(x, 215, w, 590) + icon(ic, x + w / 2, 440, min(3.6, w / 110), "ink", 4) + text(x + w / 2, 735, lb, fit(lb, w - 50, 56, "serif"), "serif", anchor="middle"), 0, .1 + i * .15)
        svg += fx("drop", padlock(x + w / 2 + 92, 590, 1.35), 1, i * .3)
    return scene(svg + foot(note), say, _title(head))


def cycle(head, center, stops, say, note=""):
    """A habit that comes round again. stops: 3 or 4 short labels, one beat each."""
    n, cx, cy, r = len(stops), 800, 525, 220
    svg = heads(head) + circle(cx, cy, r, "none", "sand", 34)
    ls = wrap(center, 330, 74, "serif")
    svg += fx("rise", "".join(text(cx, cy + 25 + (i - (len(ls) - 1) / 2) * 78, ln, 74, "serif", anchor="middle") for i, ln in enumerate(ls)), 0, .2)
    for i, s in enumerate(stops):
        a0, a1 = (2 * math.pi * k / n - math.pi / 2 for k in (i, i + 1))
        p = [round(v, 1) for v in (cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1))]
        svg += fx("draw", path(f"M{p[0]} {p[1]}A{r} {r} 0 0 1 {p[2]} {p[3]}", "a", 34, draw=True), i + 1, 0, t=.8)
        am = (a0 + a1) / 2
        side = 1 if math.cos(am) > .1 else -1 if math.cos(am) < -.1 else 0
        w = max(200, len(s) * 40 * .55 + 60)
        x, y = cx + (r + 70) * math.cos(am) + side * w / 2, cy + (r + (70 if side else 85)) * math.sin(am)
        svg += pill(x, y, s, "sand", "ink", 40, w=w) + fx("pop", pill(x, y, s, "b", None, 40, w=w), i + 1, .5)
    spin = {b: (cx, cy, round(360 * b / n)) for b in range(n + 1)}
    svg += mv(at(0, -r - 8, pip(0, 0, .5, "c")), spin, .8)
    return scene(svg + foot(note), say, _title(head))


def timeline(head, events, say, note=""):
    """events: [(when, what)], in order; each beat walks to the next one. Up to 7."""
    n = len(events)
    if not 2 <= n <= 7:
        raise SystemExit("timeline takes 2 to 7 events")
    gap = 1300 / (n - 1)
    xs, svg = [150 + i * gap for i in range(n)], heads(head)
    svg += rect(150, 556, 1300, 10, "sand", 5)
    for i, (when, what) in enumerate(events):
        up = i % 2 == 0
        w = min(gap * 1.75, 430)
        svg += circle(xs[i], 561, 17, "sand")
        if i:
            svg += fx("growx", rect(xs[i - 1], 556, gap, 10, "a", 5), i, 0, t=.8)
        anchor = "start" if i == 0 else "end" if i == n - 1 else "middle"
        x = xs[i] + (-60 if i == 0 else 60 if i == n - 1 else 0)
        ls = wrap(what, w, 32)
        y = 415 - 40 * len(ls) if up else 715
        lab = text(x, y, when, 64, "serif", "a", anchor) + "".join(text(x, y + 46 + j * 40, ln, 32, anchor=anchor) for j, ln in enumerate(ls))
        svg += fx("rise", lab, i, .5 if i else .3) + fx("pop", circle(xs[i], 561, 21, "a"), i, .6 if i else .2)
        if not up:
            svg += fx("growy", rect(xs[i] - 2, 590, 4, 62, "stone", 2), i, .5)
    svg += mv(pip(0, 0, .5), {i: (xs[i], 548) for i in range(n)}, .8)
    return scene(svg + foot(note), say, _title(head))


def photo(head, src, say, mark=None, label="", credit="", size=(1, 1)):
    """A real picture, given room. mark: (x, y) as fractions of the picture, ringed on the second beat.
    size: the picture's (width, height), so the mark lands where it should."""
    h = 740
    w = min(960, h * size[0] / size[1])
    h = w * size[1] / size[0]
    x, y = 1510 - w, 430 - h / 2
    svg = f'<clipPath id="ph"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
    svg += fx("right", f'<image href="{esc(src)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#ph)"/>', 0, .1, t=1)
    room = x - 90 - 70
    fs = 96
    while (len(wrap(head, room, fs, "serif")) > 5 or max(len(plain(q)) for q in head.split()) * fs * .47 > room) and fs > 40:
        fs -= 4
    ls = wrap(head, room, fs, "serif")
    top = 400 - (len(ls) - 1) * fs * .53
    svg += "".join(fx("rise", text(90, top + i * fs * 1.06, ln, fs, "serif"), 0, .3 + i * .12) for i, ln in enumerate(ls))
    if mark:
        mx, my = x + mark[0] * w, y + mark[1] * h
        svg += fx("pop", loop("pulse", circle(mx, my, 34, "none", "c2", 5), 1.8), 1, 0) + fx("pop", circle(mx, my, 34, "none", "c2", 6), 1, 0)
        svg += fx("draw", path(f"M{mx-36} {my}H{x+50}V{y+h-90}", "c2", 5, draw=True), 1, .3)
        svg += fx("fade", pill(x + 40 + (len(label) * 34 * .55 + 60) / 2, y + h - 70, label, "night", "onnight", 34, w=len(label) * 34 * .55 + 60), 1, .9)
    svg += fx("fade", text(1510, y + h + 46, credit, 28, fill="soft", anchor="end"), 0, .8) if credit else ""
    return scene(svg, say, head)


def daynight(first, then, badges, say, note=""):
    """A machine that has to stay on while days go by, until the work leaves it on the last beat.
    badges: one per beat, alternating day and night."""
    n = len(badges)
    svg = f'<clipPath id="sky"><rect x="90" y="60" width="1420" height="590" rx="12"/></clipPath><g clip-path="url(#sky)">' + rect(90, 60, 1420, 590, "dusk", 0)
    r = random.Random(2)
    stars = rect(90, 60, 1420, 590, "night", 0) + "".join(loop("twinkle", circle(r.randrange(110, 1500), r.randrange(80, 600), r.choice((2, 3, 4)), "onnight"), 2 + r.random() * 2, -r.random() * 3) for _ in range(46))
    for b in range(1, n, 2):
        svg += fx("fade", stars, b, 0, b + 1 if b + 1 < n else None)
    svg += mv(circle(0, 0, 72, "a"), {b: ((1250, 210) if b % 2 == 0 else (1500, 760)) for b in range(n)}, 1.2)
    svg += mv(f'<path d="M20 -62A64 64 0 1 0 62 26A52 52 0 0 1 20 -62Z" fill="var(--onnight)"/>', {b: ((330, 250) if b % 2 else (60, 820)) for b in range(n)}, 1.2) + "</g>"
    svg += floor(690) + fx("fall", laptop(800, 720, 1.2, lines(-195, -262, 250, 7, 8, 30, 10, ("onnight", "c2"), 0, .4, .1) + pip(130, -36, .72)), 0, 0, n - 1)
    svg += fx("drop", loop("bob", cloud(770, 400, 1.7) + pip(800, 535, 1.3, arm="wave"), 5), n - 1, .5)
    svg += fx("rise", text(90, 842, first, fit(first, 900, 72, "serif"), "serif"), 0, .1, n - 1) + fx("rise", text(90, 842, then, fit(then, 900, 72, "serif"), "serif"), n - 1, .2)
    for b, s in enumerate(badges):
        svg += fx("pop", pill(1320, 820, s, size=fit(s, 320, 36), w=380, h=76), b, .2, b + 1 if b + 1 < n else None)
    return scene(svg, say, first)


def _with_note(f):
    """Drawn labels are too small to read on a phone, so the note also travels as text under the narration."""
    @functools.wraps(f)
    def g(*a, **k):
        args = inspect.signature(f).bind(*a, **k).arguments
        return {**f(*a, **k), "note": args.get("note") or args.get("credit") or ""}
    return g


for _n, _f in list(globals().items()):
    if inspect.isfunction(_f) and _f.__module__ == __name__ and _n != "scene" and not _n.startswith("_"):
        globals()[_n] = _with_note(_f)
