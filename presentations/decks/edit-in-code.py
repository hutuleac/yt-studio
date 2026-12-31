"""From Jack Roberts' video of 30 Dec 2026 (bpJUsJ5tkkU). Timings are his, read from the on-screen charts.
Platforms and the version warning come from the Bloodshot README, read on 31 Dec 2026.
The video promotes a paid generator; it is not named here."""


def one_number():
    """The same grain ten times wider, on the clock of the number that sets it."""
    s = rect(90, 330, 760, 270, "night", 12)
    s += text(130, 430, "let salt = grain(s,", 46, "mono", "onnight") + text(130, 530, "size:", 46, "mono", "c2")
    s += count(310, 530, {0: 30, 1: 300}, 64, "mono", "onnight", dur=1.4, d=0)
    s += text(480, 530, ")", 46, "mono", "onnight")
    grain = rect(-200, -200, 400, 400, "b", 40) + path("M-200 -110L-60 -200M-200 40L90 -200", "onb", 6)
    s += floor(760) + circle(940, 722, 38, "c") + rect(1440, 650, 70, 110, "stone", 8)
    # the counter's ease-in-out, so the grain and its number grow together
    s += mv(at(0, -200, grain), {0: (1210, 760, 0, .1), 1: (1210, 760, 0, 1)}, 1.4).replace(
        'style="', 'style="transition-timing-function:cubic-bezier(.65,0,.35,1);')
    s += foot("From Bloodshot's launch clip, as shown in the video. The code is simplified.")
    return S.scene(heads([(0, "A detail is *one number*"), (1, "Change it, *nothing else* moves")]) + s,
                   "In a film written as code, a detail is a value you can edit. Here a grain of salt goes from size 30 to 300, and the rest of the shot stays as it was.",
                   "A detail is one number")


DECK = {
    "title": "Change one number",
    "summary": "Having an AI write a video as code lets you fix details without generating again. What one tester's timings show, and where it stops.",
    "kind": "From a video",
    "theme": "harbor",
    "sources": ["https://www.youtube.com/watch?v=bpJUsJ5tkkU (Jack Roberts, 30 Dec 2026)",
                "https://github.com/anomalyco/bloodshot (README, read 31 Dec 2026)",
                "https://github.com/anomalyco/blood (README, read 31 Dec 2026)"],
    "scenes": [
        S.cover("Change *one number*", "Have an AI write your video as code, and a small fix stops costing a whole new generation.",
                "AI video usually means describing what you want and hoping. There is another route: the AI writes the film as code, and your computer draws it."),
        S.cycle("The guessing *loop*", "One detail wrong", ["Prompt", "Pay", "Spot it", "Redo all"],
                "With a video generator, one wrong detail can mean running the whole clip again, and paying again.", note="Illustration"),
        one_number(),
        S.versus("Generate", "Write code",
                 [("Redo the whole clip", "Edit one value"), ("Credits on every try", "No generation credits"), ("A new roll each time", "Same code, same frames")],
                 "Code changes still use your AI assistant and your computer's time, but no video generation credits. And the same code always draws the same frames."),
        S.steps([("Ask", "Tell the story to Claude, shot by shot.", ("ask", "A quiet planet. A giant rock hits it.")),
                 ("Refine", "Change one thing at a time until the film is right.", ("ask", "Make the planet out of candy.")),
                 ("Cinema", "Only now give the film its final look, with a paid video generator.", ("icon", "eye"))],
                "Roberts calls his method ARC: ask, refine, cinema. The paid step comes last, after the story, colours and motion are settled."),
        S.fanout([(0, "One film, *four looks*")], "The same film", ["Real film", "Anime", "Clay", "Comic book"],
                 "He makes four still pictures of the same moment in different styles, picks one, and has a paid model turn the coded film into video in that style.",
                 kicker="From code", progress=False),
        S.sorter([(0, "What costs *credits?*")], [("bike colour", True), ("day to night", True), ("planet to candy", True), ("new style", False), ("final video", False)],
                 "Edits to the code cost no generation credits. The restyle is generative again, so a late change can mean paying for another pass.",
                 yes="Edit in code", no="Paid generator", judge="Each change", person_waits=False),
        S.bars("Time to *draw* a bike race", [("Blood, 4:56", 296), ("C++, 6:47", 407), ("Blender, 7:13", 433)],
               "Same prompt, one try each, on his Mac. Blood, the language Bloodshot is written in, drew fastest, and he saw little difference in quality.",
               suf=" s", note="Jack Roberts' test, one try each, on his Mac. Drawing time only, not build time."),
        S.number(30, "longer in Bloodshot than in Remotion: about 7 minutes against 13 seconds, for one scene of 3D cubes.",
                 "It does not always win. Remotion drew that scene far faster, and he says Blender can be faster on an NVIDIA PC. On moving text it was the other way round: 0.8 seconds in Bloodshot, 4.5 in Remotion.",
                 head="In one 3D scene, *it lost*", pre="~", suf="×", note="Jack Roberts' test"),
        S.quote("Bloodshot is early (0.1.0) and will change a lot, with no backward compatibility before 1.0.",
                "The Bloodshot team", "The project's own page says this first. It runs on Apple Silicon Macs and on Linux, with Windows experimental.",
                role="README, 31 December 2026", mark="no backward compatibility before 1.0"),
        S.pick("Play now, *depend later*", ("Try it for", ["Experiments", "A short film", "Learning the idea"]),
               ("Rely on it for", ["Real products", "Client deadlines", "Films you must keep"]),
               "Roberts says it is not ready for real products. It is a good thing to experiment with, and a risky thing to depend on."),
        S.closing("What would you *stop redoing?*", "Make a ten second film. Change one number. Then decide whether a paid restyle is worth it.",
                  sub="Pick one clip you keep regenerating, and ask for it as code."),
    ],
}
