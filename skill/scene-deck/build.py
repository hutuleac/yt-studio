#!/usr/bin/env python3
"""Build scene decks.   build.py presentations/decks/<id>.py ...   or   build.py --all [presentations/]

A deck file defines DECK = {title, summary, kind, theme, scenes, sources}. Each build writes one self-contained
presentations/<id>.html (fonts and pictures inside) and refreshes presentations/index.html.
"""
import base64
import mimetypes
import pathlib
import re
import sys

sys.dont_write_bytecode = True  # deck files are data loaded by path; a stale .pyc would serve the old version
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import esc, plain  # noqa: E402
import scenes as S  # noqa: E402

# paper card line sand stone | ink soft | night night2 night3 | a ona | b onb | c onc c2 | ok | dusk glow
KEYS = "paper card line sand stone ink soft night night2 night3 onnight onnight2 a ona b onb c onc c2 ok onok dusk glow".split()
THEMES = {
    "clay": ("#F1EEE3 #FAF9F2 #DDD8C8 #E2DCCB #BDB59F #14171A #5C5A50 #14171A #2A2F33 #596067 #F7F4EA #A9A89F #B8391B #FFFFFF #2F45D8 #FFFFFF #D68A4E #1D0F05 #E39A5F #3F7547 #FFFFFF #E2AF7C #EBD3BD",
             "#17191B #212427 #373B3F #2B2F32 #6A6D6B #F3F0E6 #ADABA1 #0B0C0D #32373B #6B7278 #F7F4EA #A9A89F #F0714D #1F0A03 #8C9BFF #0A0F33 #DC9558 #1D0F05 #E39A5F #7DBB86 #06190A #A8683A #3D2E24"),
    "harbor": ("#EAF0F1 #F8FBFB #CFDADC #D5E0E2 #A3B5B9 #0E1E26 #4A5E66 #0E1E26 #1F3540 #587079 #EEF6F7 #9DB3BA #B43A2F #FFFFFF #0F6673 #FFFFFF #E0A33C #211500 #EBB452 #2F7350 #FFFFFF #EBC07A #F0DDB8",
               "#0C151B #15222A #2A3B45 #1D2D36 #5C737D #EAF3F5 #9FB4BC #050A0D #263944 #617883 #EEF6F7 #9DB3BA #FF8573 #2A0703 #5CC3D1 #03191D #E5AC4B #211500 #EBB452 #76C49A #04190D #8F5F2A #33301F"),
    "moss": ("#EFF1E6 #FAFBF4 #D6DBC6 #DCE1CC #ADB598 #1A2115 #555D49 #1A2115 #303A29 #667059 #F3F6E9 #A8B09B #A33B52 #FFFFFF #35603A #FFFFFF #DDB23E #201800 #E8C056 #2F6E6A #FFFFFF #E9C987 #EFE3BB",
             "#141912 #1E251B #353F2F #283123 #6B7660 #F1F4E8 #AAB39D #090C08 #313B2B #6F7A64 #F3F6E9 #A8B09B #F28AA0 #2B0710 #8FCB92 #07190A #DDB23E #201800 #E8C056 #74C2BC #041917 #8C6A2A #343320"),
    "plum": ("#F3EEF2 #FCFAFC #DFD5DD #E5DCE3 #BBAAB7 #21131F #675764 #21131F #3B2738 #756172 #F8F1F7 #B7A5B3 #A62F6B #FFFFFF #4B3FB5 #FFFFFF #E3994A #221200 #EDAA62 #35704F #FFFFFF #EDB98B #F2DCCB",
             "#19121A #241B25 #40323F #312532 #7B687A #F6EFF5 #B8A8B6 #0C070C #3C2C3B #7E6B7C #F8F1F7 #B7A5B3 #F580B4 #2E0519 #A79EFF #100A3A #E3994A #221200 #EDAA62 #7CC79B #04190D #965A3C #3B2A2C"),
}


def tokens(theme, dark):
    return dict(zip(KEYS, THEMES[theme][dark].split()))


def css_vars(theme):
    def block(d):
        return ";".join(f"--{k}:{v}" for k, v in tokens(theme, d).items())
    return f":root{{color-scheme:light;{block(0)}}}\n:root[data-theme=dark]{{color-scheme:dark;{block(1)}}}\n"


def data_uri(p):
    return f"data:{mimetypes.guess_type(p.name)[0] or 'font/woff2'};base64,{base64.b64encode(p.read_bytes()).decode()}"


def fonts():
    latin = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"
    ext = "U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB,U+20AD-20C0"
    return "".join(
        f"@font-face{{font-family:'{fam}';font-weight:{w};src:url({data_uri(HERE / 'fonts' / f'{f}.{sub}.woff2')}) format('woff2');unicode-range:{rng}}}\n"
        for fam, f, w in (("Newsreader", "serif", 500), ("Geist", "sans", 500), ("Geist Mono", "mono", 400))
        for sub, rng in (("latin", latin), ("latin-ext", ext)))


ICON = ('<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 64 64%27%3E%3Cpath d=%27M6 60V32a26 26 0 0 1 52 0v28z%27 fill=%27%23B8391B%27/%3E'
        '%3Ccircle cx=%2722%27 cy=%2734%27 r=%277%27 fill=%27white%27/%3E%3Ccircle cx=%2742%27 cy=%2734%27 r=%277%27 fill=%27white%27/%3E%3C/svg%3E">')

BOOT = ("<script>(function(d){{var t='{mode}';try{{t=localStorage.getItem('deck-theme')||t}}catch(e){{}}"
        "if(!t)t=matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';d.dataset.theme=t}})(document.documentElement)</script>")


def page(title, desc, css, body, mode="", lang="en"):
    return (f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            f"<title>{esc(title)}</title>\n<meta name=\"description\" content=\"{esc(desc)}\">\n{ICON}\n{BOOT.format(mode=mode)}\n<style>\n{css}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n")


def load(path):
    path = pathlib.Path(path).resolve()
    ns = {**{k: v for k, v in vars(S).items() if not k.startswith("_")}, "S": S, "__file__": str(path)}
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), ns)
    D = ns.get("DECK") or sys.exit(f"{path.name}: no DECK")
    for k in ("title", "summary", "kind", "scenes", "sources"):
        if not D.get(k):
            sys.exit(f"{path.name}: '{k}' is missing")
    if D.setdefault("theme", "clay") not in THEMES:
        sys.exit(f"{path.name}: unknown theme '{D['theme']}'. Available: {', '.join(THEMES)}")
    D["id"], D["dir"] = path.stem, path.parent
    return D


def unique(svg, n):
    """ids and keyframe names are per scene; two scenes of one kind would otherwise share them."""
    svg = re.sub(r'(id="|url\(#)(\w+)', rf"\1s{n}-\2", svg)
    return re.sub(r"\bhop(\d+)\b", rf"hop{n}x\1", svg)


def beats(svg):
    return max([0] + [int(b) for b in re.findall(r'data-(?:b|out)="(\d+)"', svg)]
               + [int(b) for m in re.findall(r'data-(?:mv|count)="([^"]*)"', svg) for b in re.findall(r"&quot;(\d+)&quot;:", m)])


def render(s, n, folder):
    def inline(m):
        p = folder / m.group(1)
        if not p.is_file():
            sys.exit(f"picture not found: {p}")
        return f'href="{data_uri(p)}"'
    svg = re.sub(r'(?<=<image )href="(?!data:)([^"]+)"', inline, unique(s["svg"], n))
    note = f'<small>{esc(s["note"])}</small>' if s.get("note") else ""
    return (f'<section class="scene" id="scene-{n}" data-beats="{beats(svg)}" data-title="{esc(s["title"])}">'
            f'<svg viewBox="0 0 {S.W} {S.H}" role="img" aria-label="{esc(s["title"])}">{svg}</svg><p class="say">{esc(s["say"])}{note}</p></section>')


def build(path, out):
    D = load(path)
    css = fonts() + css_vars(D["theme"]) + (HERE / "stage.css").read_text(encoding="utf-8")
    body = "<main>" + "\n".join(render(s, n + 1, D["dir"]) for n, s in enumerate(D["scenes"])) + "</main>\n"
    body += "<!-- Sources: " + "; ".join(D["sources"]).replace("--", "- -") + " -->\n"
    body += "<script>\n" + (HERE / "stage.js").read_text(encoding="utf-8") + "</script>"
    dest = out / f"{D['id']}.html"
    dest.write_text(page(D["title"], D["summary"], css, body, D.get("mode", ""), D.get("lang", "en")), encoding="utf-8")
    print(f"wrote {dest.name}  ({len(D['scenes'])} scenes, {dest.stat().st_size // 1024} KB)")


INDEX_CSS = """
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:500 18px/1.5 Geist,system-ui,sans-serif}
a{color:inherit}
header{padding:clamp(24px,4vw,64px) clamp(16px,3vw,52px) clamp(24px,3vw,44px);display:flex;flex-wrap:wrap;gap:20px 40px;align-items:end;justify-content:space-between}
h1,h2{font-family:Newsreader,Georgia,serif;font-weight:500;letter-spacing:-.022em;line-height:1.04;margin:0;text-wrap:balance}
h1{font-size:clamp(42px,6vw,96px)}
h1 em{font-style:normal;color:var(--a)}
.back{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:10px;background:var(--night);color:var(--onnight);text-decoration:none}
.back:hover{background:var(--b);color:var(--onb)}
ul{list-style:none;margin:0;padding:0 clamp(16px,3vw,52px) 80px;display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}
li{border-radius:14px;overflow:hidden;background:var(--card);color:var(--ink);border:2px solid var(--line);position:relative;display:flex;flex-direction:column;transition:transform .5s cubic-bezier(.16,1,.3,1)}
li:hover{transform:translateY(-6px)}
li svg{display:block;width:100%;height:auto;background:var(--paper);border-bottom:2px solid var(--line)}
li div{padding:24px 26px 28px}
h2{font-size:clamp(30px,2.6vw,44px)}
h2 a{text-decoration:none}
h2 a::after{content:"";position:absolute;inset:0}
li p{margin:12px 0 16px;max-width:40em}
small{color:var(--soft);font-size:16px}
.serif{font-family:Newsreader,Georgia,serif;font-weight:500;letter-spacing:-.022em}
.sans{font-family:Geist,sans-serif}.mono{font-family:"Geist Mono",monospace;white-space:pre}.hot{fill:var(--a)}
:focus-visible{outline:4px solid var(--b);outline-offset:3px}
@media (prefers-reduced-motion:reduce){li{transition:none}}
"""


def build_index(out, home="../index.html"):
    decks = [load(p) for p in sorted((out / "decks").glob("*.py"), key=lambda p: p.stat().st_mtime, reverse=True)]
    cards = ""
    for D in decks:
        light, dark = (";".join(f"--{k}:{v}" for k, v in tokens(D["theme"], d).items()) for d in (0, 1))
        cid = f"d-{D['id']}"
        art = unique(D["scenes"][0]["svg"], cid)
        cards += (f'<style>#{cid}{{{light}}}[data-theme=dark] #{cid}{{{dark}}}</style><li id="{cid}"><svg viewBox="0 0 1600 900" aria-hidden="true">{art}</svg><div>'
                  f'<h2><a href="{esc(D["id"])}.html">{esc(plain(D["title"]))}</a></h2><p>{esc(D["summary"])}</p>'
                  f'<small>{esc(D["kind"])}, {len(D["scenes"])} scenes</small></div></li>')
    back = f'<a class="back" href="{home}">Go to lessons</a>' if (out / home).exists() else ""
    body = f"<header><h1>Ideas you can <em>watch happen</em></h1>{back}</header>\n<main><ul>{cards}</ul></main>"
    (out / "index.html").write_text(page("Presentations", "Animated presentations: one idea per scene, drawn and set in motion.", fonts() + css_vars("clay") + INDEX_CSS, body), encoding="utf-8")
    print(f"wrote index.html  ({len(decks)} presentations)")


def main():
    args = [pathlib.Path(a) for a in sys.argv[1:] if a != "--all"]
    if "--all" in sys.argv:
        out = args[0] if args else pathlib.Path("presentations")
        paths = sorted((out / "decks").glob("*.py"))
    else:
        paths = args
        out = paths[0].resolve().parent.parent if paths else None
    if not paths:
        sys.exit(__doc__)
    for p in paths:
        build(p, out)
    build_index(out)


if __name__ == "__main__":
    main()
