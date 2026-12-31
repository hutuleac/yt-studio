"""python3 skill/yt-show/test_deck.py   Contrast of every theme, and the beat logic scenes depend on."""
import sys

sys.dont_write_bytecode = True
import build  # noqa: E402
import kit  # noqa: E402
import scenes as S  # noqa: E402


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)


assert round(ratio("#000000", "#FFFFFF")) == 21
PAIRS = "ink/paper ink/card ink/sand soft/paper a/paper a/card b/paper b/card ok/card ona/a onb/b onc/c onok/ok onnight/night onnight/night2 onnight2/night c2/night"
bad = []
for name, modes in build.THEMES.items():
    for dark in (0, 1):
        assert len(modes[dark].split()) == len(build.KEYS), name
        t = build.tokens(name, dark)
        for p in PAIRS.split():
            f, b = p.split("/")
            if ratio(t[f], t[b]) < 4.5:
                bad.append(f"{name} {'dark' if dark else 'light'} {p} {ratio(t[f], t[b]):.2f}")
assert not bad, "\n".join(bad)

# an accent that wraps stays an accent on both lines
assert kit.wrap("one *two three* four", 60, 20) == ["one", "*two*", "*three*", "four"]
# the counter's clock: half the value at half the time, all of it at the end
assert kit.ease_time(.5) == .5 and kit.ease_time(1) == 1
# a bar beside a counting number moves on the counter's curve, not the soft landing curve
assert S.bars("x", [("a", 1), ("b", 2)], "s")["svg"].count("growx clock") == 2
assert S.gauges("x", [("a", 50, "ok")], "s")["svg"].count("growx clock") == 1
assert 'class="mv clock"' in kit.mv("", {0: (0, 0)}, clock=True) and 'class="mv"' in kit.mv("", {0: (0, 0)})
# beats: arrival plus one press per row; a travelling object counts too
assert build.beats(S.versus("A", "B", [("a", "b"), ("c", "d")], "x")["svg"]) == 2
assert build.beats(kit.mv("", {0: (0, 0), 3: (1, 1)})) == 3
# "Illustration" must reach phones as text, whatever the scene calls it
assert S.waffle(5, "x", "y", note="Illustration")["note"] == "Illustration"
assert S.photo("x", "y.jpg", "z", credit="NASA")["note"] == "NASA"
# a scene without narration would be blank on a phone
try:
    S.number(1, "x", "  ")
    raise AssertionError("empty say accepted")
except SystemExit:
    pass
# every scene is in the catalogue, and the catalogue names nothing that is gone
doc = (build.HERE / "references" / "scenes.md").read_text()
have = {n for n, f in vars(S).items() if callable(f) and getattr(f, "__module__", "") == "scenes" and n != "scene" and n[0] != "_"}
listed = {ln.split("|")[1].strip() for ln in doc.splitlines() if ln.startswith("| ") and "Call" not in ln}
assert have == listed, have ^ listed
print("ok")
