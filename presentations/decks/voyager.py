"""From two NASA web pages and one NASA picture, read on 26 Dec 2026. Instrument dates: NASA's status table
of 17 April 2026. Counts per year are added up from that table (10 instruments listed per spacecraft)."""

YEARS = [1977, 1980, 1989, 1990, 1991, 1998, 2007, 2008, 2016, 2024, 2025, 2026]
V1 = [10, 9, 9, 8, 8, 7, 6, 5, 4, 4, 3, 2]
V2 = [10, 10, 9, 9, 8, 7, 6, 5, 5, 4, 3, 3]

DECK = {
    "title": "One light-day away",
    "summary": "Voyager 1 is now so far out that light needs a full day to reach it. How it got there, and what is keeping it alive.",
    "kind": "From web pages and a picture",
    "theme": "harbor",
    "mode": "dark",
    "sources": ["https://science.nasa.gov/mission/voyager/", "https://science.nasa.gov/mission/voyager/where-are-voyager-1-and-voyager-2-now/",
                "https://science.nasa.gov/mission/voyager/frequently-asked-questions/", "https://science.nasa.gov/mission/voyager/fact-sheet/",
                "Picture PIA23645, NASA/JPL-Caltech"],
    "scenes": [
        S.cover("One *light-day* away", "Voyager 1, still reporting after more than 49 years.",
                "On 18 November 2026, Voyager 1 became the first human-made object to be one light-day from Earth. A signal sent today arrives tomorrow.",
                art=fx("fade", "".join(loop("twinkle", circle(x, y, r, "ink"), 2 + r * .6, -x % 3) for x, y, r in
                                       ((960, 130, 4), (1080, 330, 3), (1190, 90, 5), (1310, 420, 3), (1500, 180, 4), (1540, 520, 3), (1010, 560, 3), (1420, 90, 3))), 0, .2)
                + fx("draw", path("M1010 700Q1130 420 1370 300", "stone", 5, draw=True), 0, .6, t=1.6)
                + fx("pop", loop("bob", at(1390, 285, rect(-10, 0, 20, 110, "stone", 4) + path("M0 60L-150 120M0 60L130 -10", "stone", 9)
                     + '<path d="M-95 -10A95 95 0 0 0 95 -10Z" fill="var(--card)" stroke="var(--stone)" stroke-width="5"/>' + path("M0 -10V-70", "stone", 7) + circle(0, -76, 12, "a")
                     + rect(-34, 40, 68, 46, "c", 8), rot=38), 5), 0, 1.4)
                + fx("rise", circle(1010, 770, 90, "b") + '<path d="M950 740q40 -34 70 -8t60 -12M935 790q50 -20 80 6t70 -4" stroke="var(--ok)" stroke-width="16" stroke-linecap="round" fill="none"/>', 0, .3)),
        S.number(16.094, "billion miles from Earth on 18 November 2026. Light covers it in 24 hours.",
                 "16.094 billion miles, or 25.902 billion kilometres. At about 3.5 times the Earth-Sun distance every year, it keeps going.",
                 head="How far is a *light-day?*", dec=3, note="NASA, Where Are Voyager 1 and Voyager 2 Now?"),
        S.timeline("Forty-nine years, *one direction*", [("1977", "Both Voyagers launch"), ("1986", "Voyager 2 passes Uranus"), ("1990", "Voyager 1 takes its last picture"),
                   ("2012", "Voyager 1 enters interstellar space"), ("2018", "Voyager 2 follows"), ("2026", "Voyager 1 is one light-day out")],
                   "The two spacecraft launched in 1977 to visit planets. They are the only ones ever to operate outside the heliosphere, the bubble around our Sun.", note="NASA. Spacing is even, not to scale."),
        S.photo("Its last pictures *looked back*", "voyager/pale-blue-dot.jpg",
                "In February 1990 Voyager 1 turned its camera around one last time. The speck in the sunbeam is Earth. After that the cameras were switched off to save power.",
                mark=(.594, .52), label="Earth", credit="Pale Blue Dot Revisited, NASA/JPL-Caltech", size=(1280, 1266)),
        S.candle([("Power", "A supply that only shrinks", 1), ("Every year", "4 watts less on each spacecraft", .68), ("So", "Something has to be switched off", .4), ("Until about 2036", "They could still be in radio range", .16)],
                 "Each Voyager runs on a generator that puts out 4 watts less every year. The team keeps choosing what to turn off. With enough power they could stay in range until about 2036.",
                 note="NASA, Voyager FAQ. Candle height is illustrative."),
        S.line([(0, "Instruments *still on*")], [("Voyager 1", V1, "a"), ("Voyager 2", V2, "b")], YEARS,
               "Ten instruments each at launch. Voyager 1 is down to two, Voyager 2 to three. Most were turned off to save power, a few because they wore out.",
               ymax=10, step=True, note="Counted from NASA's instrument table, updated 17 April 2026"),
        S.matrix(["Magnetometer", "Plasma waves", "Cosmic rays", "Charged particles", "Plasma science"], ["Voyager 1", "Voyager 2"],
                 [("5", "instruments still on, both craft together", [[1, 1], [1, 1], [0, 1], [0, 0], [0, 0]])],
                 "What is left is what matters most out there: instruments that measure fields and particles in interstellar space. The cameras are long gone.",
                 head="What they *kept*", note="Five fields and particles instruments per spacecraft. NASA, 17 April 2026"),
        S.bars("Two speeds, *same way out*", [("Voyager 1", 3.5), ("Voyager 2", 3.1)],
               "Voyager 1 moves away at about 3.5 AU a year, Voyager 2 at about 3.1. One AU is the distance from the Earth to the Sun, about 93 million miles.", dec=1, suf=" AU",
               note="AU per year. NASA, Voyager FAQ"),
        S.closing("Say hello. *Wait two days.*", "A message takes a day to arrive, and the answer takes a day to come back.",
                  sub="One day for the message to arrive, one day for the answer."),
    ],
}
