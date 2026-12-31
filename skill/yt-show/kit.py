"""Drawing primitives for scene decks. Everything is SVG on a 1600x900 stage.

Two kinds of motion, both driven by the beat number (0 = on arrival, each arrow press adds one):
  fx(kind, svg, b=1)          svg appears at beat 1 (and leaves at `out`)
  mv(svg, {0:(x,y), 2:(x,y)}) svg travels between positions as beats pass
A CSS transform replaces an SVG transform attribute, so fx/mv wrap a plain <g> and at() goes inside.
"""
import html
import json
import random

W, H = 1600, 900
WIDTH = {"serif": .47, "sans": .52, "mono": .6}  # average glyph width in em, for fitting


def esc(s):
    return html.escape(str(s), quote=True)


def plain(s):
    return str(s).replace("*", "")


def rich(s, curly=True):
    """'Still copying *January*' puts January in the accent colour."""
    parts = (str(s).replace("'", "’") if curly else str(s)).split("*")
    if len(parts) % 2 == 0:
        raise SystemExit(f"unbalanced * in: {s}")
    return "".join(f'<tspan class="hot">{esc(p)}</tspan>' if i % 2 else esc(p) for i, p in enumerate(parts))


def fit(s, width, size, font="sans"):
    """Largest size up to `size` at which s should fit in width."""
    return round(min(size, width / max(1, len(plain(s)) * WIDTH[font])), 1)


def wrap(s, width, size, font="sans"):
    """Greedy wrap that keeps *accents* balanced on every line."""
    room, lines, cur = width / (size * WIDTH[font]), [], ""
    for w in str(s).split():
        if cur and len(plain(cur + " " + w)) > room:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    out, is_open = [], False
    for ln in lines:
        ln = ("*" if is_open else "") + ln
        is_open = ln.count("*") % 2 == 1
        out.append(ln + ("*" if is_open else ""))
    return out


# ---------- motion ----------
def fx(kind, svg, b=0, d=0, out=None, t=None):
    o = f' data-out="{out}"' if out is not None else ""
    dur = f";--t:{t}s" if t else ""
    return f'<g class="fx {kind}" data-b="{b}"{o} style="--d:{round(d, 2)}s{dur}">{svg}</g>'


def mv(svg, stops, t=.9, d=0, clock=False):
    """clock=True: travel on a counter's curve, for a drawing that must keep step with a number."""
    css = {}
    for b, p in stops.items():
        x, y, rot, sc = (tuple(p) + (0, 1)[len(p) - 2:]) if len(p) < 4 else p
        css[b] = f"translate({x}px,{y}px) rotate({rot}deg) scale({sc})"
    return (f'<g class="mv{" clock" if clock else ""}" data-mv="{esc(json.dumps(css))}" '
            f'style="transform:{css[min(css)]};--t:{t}s;--d:{d}s">{svg}</g>')


def loop(name, svg, dur, delay=0):
    """Endless idle motion (bob, flicker, spin, rain...). Runs only while the scene is on screen."""
    return f'<g class="loop {name}" style="--l:{dur}s;--ld:{delay}s">{svg}</g>'


def at(x, y, svg, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{svg}</g>'


# ---------- marks ----------
def rect(x, y, w, h, fill, r=10, stroke=None, sw=3, extra=""):
    st = f' stroke="var(--{stroke})" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col(fill)}"{st} {extra}/>'


def col(c):
    return c if c == "none" or c.startswith("#") else f"var(--{c})"


def circle(x, y, r, fill, stroke=None, sw=4):
    st = f' stroke="var(--{stroke})" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col(fill)}"{st}/>'


def path(d, stroke="ink", sw=5, fill="none", draw=False):
    pl = ' pathLength="1"' if draw else ""
    return (f'<path d="{d}" fill="{col(fill)}" stroke="{col(stroke)}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"{pl}/>')


def text(x, y, s, size=38, font="sans", fill="ink", anchor="start"):
    return (f'<text x="{x}" y="{y}" class="{font}" font-size="{size}" fill="var(--{fill})" '
            f'text-anchor="{anchor}">{rich(s, font != "mono")}</text>')


def block(x, y, s, width, size, font="serif", fill="ink", anchor="start", lead=1.12, wf=None):
    """Wrapped text; returns (svg, height)."""
    lines = wrap(s, width, size, font)
    svg = "".join(text(x, round(y + i * size * lead, 1), ln, size, font, fill, anchor) for i, ln in enumerate(lines))
    return svg, len(lines) * size * lead


def count(x, y, values, size, font="serif", fill="ink", anchor="start", pre="", suf="", dec=0, dur=1.6, d=.3):
    """A number that counts. values: {beat: value}. The printed text is the final value."""
    last = values[max(values)]
    return (f'<text x="{x}" y="{y}" class="{font}" font-size="{size}" fill="var(--{fill})" text-anchor="{anchor}" '
            f'data-count="{esc(json.dumps(values))}" data-pre="{esc(pre)}" data-suf="{esc(suf)}" data-dec="{dec}" '
            f'data-dur="{dur}" data-delay="{d}">{esc(pre)}{last:,.{dec}f}{esc(suf)}</text>')


def ease_time(p):
    """When does the counter's ease-in-out reach fraction p? Keeps charts in step with their number."""
    return (p / 4) ** (1 / 3) if p < .5 else 1 - ((1 - p) / 4) ** (1 / 3)


# ---------- furniture ----------
def head(s, b=0, out=None, y=135, size=84):
    size = fit(s, 1420, size, "serif")
    return fx("rise head", text(W / 2, y, s, size, "serif", anchor="middle"), b, .12 if b else 0, out, t=.55)


def heads(stages):
    """[(beat, text), ...]: each headline replaces the previous one."""
    if isinstance(stages, str):
        stages = [(0, stages)]
    return "".join(head(s, b, stages[i + 1][0] if i + 1 < len(stages) else None) for i, (b, s) in enumerate(stages))


def foot(s, fill="soft"):
    return fx("fade", text(W / 2, 872, s, 28, "sans", fill, "middle"), 0, .7) if s else ""


def floor(y=760, fill="sand"):
    return f'<rect x="-3000" y="{y}" width="7600" height="3000" fill="var(--{fill})"/>'


def lines(x, y, w, n, seed=1, gap=26, h=9, fills=("stone",), b=0, d=0, step=.05):
    """Placeholder text lines, written one after another."""
    r = random.Random(seed)
    return "".join(
        fx("growx", rect(x, y + i * gap, round(w * r.uniform(.45, 1)), h, fills[r.randrange(len(fills))], h / 2),
           b, d + i * step, t=.5) for i in range(n))


def window(x, y, w, h, title="", fill="night", bar="night2", on="onnight", size=28, font="sans"):
    return (rect(x, y, w, h, fill, 12) + f'<path d="M{x} {y+52}v-40a12 12 0 0 1 12-12h{w-24}a12 12 0 0 1 12 12v40z" fill="var(--{bar})"/>'
            + (text(x + 22, y + 36, title, fit(title, w - 40, size, font), font, on) if title else ""))


def card(x, y, w, h, stroke="line"):
    return rect(x, y, w, h, "card", 12, stroke, 2)


def ghost(x, y, w, h):
    """The empty outline that waits for its content."""
    return rect(x, y, w, h, "none", 12, "line", 3)


def pill(x, y, s, fill="a", on=None, size=32, font="sans", w=None, h=None):
    """Label centred on x,y."""
    h = h or size * 1.9
    w = w or len(plain(s)) * size * WIDTH[font] + size * 1.7
    return rect(x - w / 2, y - h / 2, w, h, fill, 9) + text(x, y + size * .35, s, size, font, on or "on" + fill, "middle")


def tick(x, y, r=26, ok=True):
    mark = f"M{x-r*.42} {y+r*.02}l{r*.3} {r*.32}l{r*.56} {-r*.62}" if ok else \
        f"M{x-r*.34} {y-r*.34}l{r*.68} {r*.68}m0 {-r*.68}l{-r*.68} {r*.68}"
    c = "ok" if ok else "a"
    return circle(x, y, r, c) + path(mark, "on" + c, r * .17)


def arrow(x1, y, x2, stroke="ink", sw=6):
    return path(f"M{x1} {y}H{x2}m-18 -16l18 16l-18 16", stroke, sw)


# ---------- cast and props ----------
def pip(x, y, s=1, fill="a", glasses=False, arm=None, mood=0, still=False):
    """The house character: a domed little robot with an antenna. x,y is where its feet stand."""
    legs = rect(-38, -20, 18, 20, fill, 6) + rect(20, -20, 18, 20, fill, 6)
    body = f'<path d="M-68 -30V-92A68 68 0 0 1 68 -92V-30Q68 -16 54 -16H-54Q-68 -16 -68 -30Z" fill="{col(fill)}"/>'
    ant = path("M0 -158V-186", fill, 8) + circle(0, -194, 12, "c" if fill != "c" else "b")
    eyes = "".join(f'<g transform="translate({ex} -98)"><g class="loop blink" style="--l:4.6s;--ld:{-mood}s">'
                   f'<ellipse rx="15" ry="19" fill="#FFFDF6"/><circle cx="{3 if mood >= 0 else -3}" cy="3" r="8" fill="#14171A"/></g></g>'
                   for ex in (-26, 26))
    specs = (circle(-26, -98, 27, "none", "ink", 7) + circle(26, -98, 27, "none", "ink", 7)
             + path("M0 -98h1", "ink", 7)) if glasses else ""
    arms = {None: path("M-68 -62l-16 14M68 -62l16 14", fill, 15),
            "up": path("M-68 -62l-18 -34M68 -62l18 -34", fill, 15),
            "right": path("M-68 -62l-16 14M68 -66h34", fill, 15),
            "wave": path("M-68 -62l-16 14", fill, 15) + loop("wave", path("M68 -66l30 -34", fill, 15), 1.1)}[arm]
    inner = arms + body + ant + eyes + specs
    return at(x, y, legs + (inner if still else loop("bob", inner, 2.4, -mood)), s=s)


def person(x, y, s=1, fill="stone"):
    """Head and shoulders, standing on y."""
    return at(x, y, circle(0, -214, 62, fill)
              + f'<path d="M-118 0V-32A118 108 0 0 1 118 -32V0Z" fill="{col(fill)}"/>', s=s)


def laptop(x, y, s=1, screen="", fill="night"):
    """Base centred on x, standing on y. Screen area is 440x270 from (-220,-300)."""
    return at(x, y, rect(-240, -320, 480, 306, "night2", 18) + rect(-222, -302, 444, 270, fill, 6)
              + screen + rect(-290, -18, 580, 20, "stone", 10), s=s)


def cloud(x, y, s=1, fill="card", stroke="line"):
    return at(x, y, f'<path d="M-170 90a85 85 0 0 1 -12 -169a120 120 0 0 1 226 -46a92 92 0 0 1 122 88a65 65 0 0 1 4 127z" '
              f'fill="{col(fill)}" stroke="{col(stroke)}" stroke-width="3"/>', s=s)


def padlock(x, y, s=1, fill="a"):
    return at(x, y, path("M-26 -38V-66a26 26 0 0 1 52 0V-38", fill, 13) + rect(-46, -42, 92, 76, fill, 12)
              + circle(0, -8, 9, "on" + fill) + path("M0 -6V12", "on" + fill, 8), s=s)


ICONS = {  # 64x64, centred on 0,0, stroke only
    "server": "M-28 -24h56v20h-56zM-28 4h56v20h-56zM-16 -14h1M-16 14h1",
    "key": "M-4 0a14 14 0 1 1 -28 0a14 14 0 1 1 28 0zM-4 0H30V12M18 0V10",
    "bin": "M-26 -20H26M-10 -20V-28H10V-20M-20 -20L-16 28H16L20 -20M-6 -8V16M6 -8V16",
    "file": "M-20 -30H8L22 -16V30H-20zM8 -30V-16H22M-10 0H12M-10 14H12",
    "eye": "M-32 0Q0 -36 32 0Q0 36 -32 0zM10 0a10 10 0 1 1 -20 0a10 10 0 1 1 20 0z",
    "box": "M0 -30L28 -15V15L0 30L-28 15V-15zM-28 -15L0 0L28 -15M0 0V30",
    "clock": "M30 0a30 30 0 1 1 -60 0a30 30 0 1 1 60 0zM0 -16V0L12 8",
    "chat": "M-30 -24H30V14H-4L-16 28V14H-30z",
    "money": "M30 0a30 30 0 1 1 -60 0a30 30 0 1 1 60 0zM10 -10Q0 -20 -8 -10T0 0T8 10T-10 10M0 -20V20",
    "people": "M4 -14a12 12 0 1 1 -24 0a12 12 0 1 1 24 0zM-30 26V20a22 18 0 0 1 44 0V26M12 -25a12 12 0 0 1 0 22M22 6a20 18 0 0 1 9 14V26",
    "flag": "M-20 30V-30H24L14 -14L24 2H-20",
    "bolt": "M6 -32L-20 6H0L-6 32L20 -6H0z",
    "check": "M-24 2L-8 18L24 -18",
}


def icon(name, x, y, s=1, stroke="ink", sw=5):
    if name not in ICONS:
        raise SystemExit(f"unknown icon '{name}'. Available: {', '.join(ICONS)}")
    return at(x, y, path(ICONS[name], stroke, sw), s=s)
