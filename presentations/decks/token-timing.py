"""From the lesson token-economics and its four notes: prompt-caching, cache-loss-recovery,
rewind-not-forward, advisor-mode. Prices are newer than the lesson: it used Claude Fable 5 (20x between a cache
read and a 1-hour write); these are Claude Fable 5.2 from Anthropic's pricing page on 26 Dec 2026:
$8 input, $10 five-minute write, $16 one-hour write, $0.20 cache read. 16 / 0.20 = 80; 500k tokens = $0.10 or $8."""


def history():
    """Message two is the old message plus the new one: token squares pile up beside their count."""
    def squares(n, start, fill, b):
        # each square lands as the counter passes it
        return "".join(fx("drop", rect(90 + (start + i) % 5 * 130, 250 + (start + i) // 5 * 130, 112, 112, fill, 12), b, .4 + .9 * ease_time((i + 1) / n)) for i in range(n))
    svg = heads([(0, "Primul schimb, *9 tokeni*"), (1, "Următorul *retrimite tot*")])
    svg += "".join(ghost(90 + i % 5 * 130, 250 + i // 5 * 130, 112, 112) for i in range(15))
    svg += squares(9, 0, "stone", 0) + squares(6, 9, "a", 1)
    svg += count(880, 480, {0: 9, 1: 15}, 300, fill="b", d=.4, dur=.9) + text(888, 560, "tokeni în conversație", 44)
    svg += rect(888, 640, 36, 36, "stone", 6) + text(944, 670, "9 din istoric", 38)
    svg += fx("fade", rect(888, 700, 36, 36, "a", 6) + text(944, 730, "6 noi, scriși de tine", 38), 1, .6)
    return S.scene(svg, "Claude primește de fiecare dată toată conversația, nu doar ce ai scris acum. Într-un chat lung asta înseamnă sute de mii de tokeni la fiecare mesaj.",
                   "Următorul mesaj retrimite tot")


def advisor():
    """The plan walks over once; the question walks back only when work stalls."""
    svg = heads([(0, "Unul puternic *planifică*"), (1, "Unul ieftin *execută*"), (2, "Întreabă doar *la nevoie*")]) + floor(760)
    svg += fx("pop", pip(300, 764, 1.7, "b", glasses=True), 0, .2) + fx("fade", text(300, 822, "Modelul puternic", 38, anchor="middle"), 0, .6)
    svg += fx("pop", pip(1300, 764, 1.2, "c"), 0, .4) + fx("fade", text(1300, 822, "Modelul ieftin", 38, anchor="middle"), 0, .8)
    plan = rect(-95, -120, 190, 230, "card", 10, "line", 3) + text(0, -65, "Plan", 48, "serif", "b", "middle") + "".join(
        rect(-62, -35 + i * 38, w, 12, "stone", 6) for i, w in enumerate((124, 90, 110, 70)))
    svg += fx("pop", mv(plan, {0: (560, 520), 1: (1090, 520)}, 1), 0, .9)
    for i in range(12):
        x, y = 1195 + i % 6 * 56, 270 + i // 6 * 56
        svg += rect(x, y, 44, 44, "sand", 8) + fx("pop", rect(x, y, 44, 44, "ok", 8) + icon("check", x + 22, y + 24, .5, "onok", 9), 1, 1 + i * .16)
    svg += fx("fade", text(1360, 430, "pași făcuți ieftin", 34, anchor="middle"), 1, 1.2)
    ask = circle(0, 0, 50, "a") + text(0, 24, "?", 76, "serif", "ona", "middle")
    svg += fx("pop", mv(ask, {0: (1090, 330), 2: (480, 330)}, 1, .6), 2, 0)
    svg += fx("draw", path("M1020 330H560", "a", 5, draw=True), 2, .6, t=1)
    return S.scene(svg + foot(""), "Modelul puternic scrie planul, cel ieftin îl execută și întreabă doar când se blochează. Fiecare își păstrează propriul cache, iar cei mai mulți pași se fac la prețul mic.",
                   "Unul planifică, altul execută")


DECK = {
    "title": "Nota de plată ține de moment",
    "summary": "De ce același mesaj poate costa de 80 de ori mai mult după o pauză de o oră, și ce faci ca să eviți asta.",
    "kind": "Dintr-o lecție, în română",
    "theme": "moss",
    "lang": "ro",
    "sources": ["Lesson token-economics (token-economics.html)",
                "https://platform.claude.com/docs/en/about-claude/pricing (26 Dec 2026)", "https://www.youtube.com/watch?v=V0XbuApxlhg (Chase AI)", "https://youtu.be/RDeofKimDxo (Simon Scrapes)"],
    "scenes": [
        S.cover("Nota de plată ține de *moment*", "De ce același mesaj poate costa de 80 de ori mai mult după o pauză.",
                "Ai cerut răspunsuri scurte și nota tot a crescut? Răspunsurile sunt partea mică. Contează mai mult dacă mesajul tău prinde sau pierde o fereastră de o oră.",
                art=fx("pop", circle(1230, 360, 215, "card", "ink", 14), 0, .2)
                + "".join(fx("fade", at(1230, 360, rect(-6, -190, 12, 34, "ink", 6), rot=k * 30), 0, .4 + k * .05) for k in range(12))
                + mv(rect(-8, -150, 16, 165, "a", 8), {0: (1230, 360, 300)}) + rect(1222, 260, 16, 110, "ink", 8) + circle(1230, 360, 18, "ink")
                + fx("drop", pip(1010, 772, 1.1, arm="wave"), 0, .9)
                + fx("drop", circle(1440, 715, 58, "c") + icon("money", 1440, 715, 1.1, "onc", 5), 0, 1.1) + fx("drop", circle(1330, 715, 58, "c") + icon("money", 1330, 715, 1.1, "onc", 5), 0, 1.3)),
        history(),
        S.candle([("Primul mesaj", "Istoricul intră în cache", 1), ("După 40 de minute", "Încă se citește ieftin", .33),
                  ("Scrii din nou", "Ora începe de la capăt", 1), ("O oră fără mesaje", "Cache-ul s-a stins", 0)],
                 "Cache-ul păstrează istoricul gata procesat și ține o oră. Fiecare mesaj nou repornește ora. Dacă nu scrii nimic timp de o oră, se pierde.", note="Durata în Claude Code, cu abonament"),
        S.bars("Aceiași tokeni, *patru prețuri*", [("Citire din cache", .2), ("Preț de bază", 8), ("Scriere, 5 minute", 10), ("Scriere, o oră", 16)],
               "Citirea din cache costă 20 de cenți pe milion de tokeni. Scrierea pentru o oră costă 16 dolari, dublul prețului de bază. Între ele e o diferență de 80 de ori.",
               suf=" $", dec=2, hot=3, note="Pe milion de tokeni de intrare. Claude Fable 5.2, decembrie 2026"),
        S.receipts("Același mesaj, *altă oră*",
                   ("În aceeași oră", [("Istoric, tokeni", "500.000", 0), ("Cache-ul este", "cald", 0), ("Pe milion", "0,20 $", 1)], "0,10 $", "b"),
                   ("După o oră", [("Istoric, tokeni", "500.000", 0), ("Cache-ul este", "pierdut", 0), ("Pe milion", "16 $", 1)], "8 $", "a"),
                   "Aceeași conversație de 500.000 de tokeni. În interiorul orei, următorul mesaj costă cam 10 cenți. După o oră, cam 8 dolari.", note="Doar istoricul, fără răspuns. Prețuri API, Claude Fable 5.2"),
        S.sorter([(0, "Ce ține cache-ul *cald?*"), (3, "Ce îl *stinge pe loc*")], [("mesaj nou", True), ("„răspunde scurt”", True), ("alt model", False), ("/compact", False)],
                 "Poți cere un răspuns rapid fără să pierzi nimic. Îl pierzi când schimbi modelul sau efortul, comuți modul rapid, conectezi un MCP, activezi un plugin, refuzi un apel de tool, compactezi sau actualizezi CLI-ul.",
                 yes="Rămâne cald", no="Se pierde", judge="Cache-ul", person_waits=False),
        S.fanout("S-a pierdut? *Trei ieșiri*", "Un chat lung", ["/clear: rămâne proiectul", "/compact: rezumat în chat", "handoff: rezumat în fișier"],
                 "Cu clear pornești de la zero și fișierele proiectului duc contextul. Compact pune un rezumat în chatul nou. Handoff scrie același rezumat într-un fișier. Fă-o înainte de limita de auto-compact.",
                 kicker="Fără cache", progress=False),
        S.rewrite("Un handoff *care lucrează*",
                  ("Exemplu: raport pentru om", "[rezumă progresul] de până acum.", "Spune ce s-a întâmplat"),
                  ("Exemplu: prompt pentru sesiunea următoare", "scrie [un prompt pentru sesiunea următoare]. indică [fișierele exacte], spune [ce nu a mers] și începe cu o instrucțiune.", "Spune ce e de făcut"),
                  "Un rezumat pentru oameni e bun de citit o dată. Cere în schimb un prompt pentru sesiunea următoare: cu fișiere exacte, cu ce ai încercat deja și cu o instrucțiune la început."),
        S.pick("Nu repara, *dă înapoi*", ("Înapoi", ["Revii la ultimul punct bun", "Greșeala iese din context", "Generezi din nou"]),
               ("Repară", ["Greșeala rămâne în context", "Corectura pornește de la ea"]),
               "Când un răspuns iese prost, nu cere corecturi peste el. Întoarce-te înainte de greșeală și generează din nou, ca modelul să nu mai pornească de la ea."),
        S.matrix(["Conversația", "Contextul șters cu /clear", "Un fișier șters din bash"], ["Rewind", "Git"], [("Undo", "nu ajunge peste tot", [[1, None], [1, None], [0, 1]])],
                 "Rewind aduce înapoi conversația, chiar și după clear. Nu aduce înapoi un fișier șters din bash. Pentru asta ai nevoie de git, deci fă commit înainte de comenzi care șterg."),
        advisor(),
        S.steps([("Rămâi în oră", "Trimite următorul mesaj în mai puțin de o oră.", ("icon", "clock")),
                 ("Nu schimba modelul", "Vrei ceva rapid? Cere un răspuns scurt, cu același model.", ("ask", "dă-mi un răspuns rapid")),
                 ("Pleci? Închide înainte", "Alege clear, compact sau handoff înainte de pauză, nu după.", ("ask", "/compact"))],
                "Trei obiceiuri: rămâi în fereastra de o oră, nu schimba modelul la mijlocul lucrului și pregătește pauza înainte să pleci."),
        S.closing("Cât durează *pauza ta?*", "Înainte să te ridici de la birou, întreabă-te dacă te întorci într-o oră. Dacă nu, închide conversația cu cap.",
                  sub="Dacă trece de o oră, pregătește conversația înainte să pleci."),
    ],
}
