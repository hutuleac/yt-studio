---
name: yt-show
description: Turn any source (documents, PDFs, web links, pictures, YouTube videos, notes, data) into an animated HTML presentation in which every scene acts out one idea - counting charts, before/after comparisons, processes, visual metaphors and a small robot character. One self-contained file with presenter controls, dark mode, notes and autoplay. Use when the user asks for an animated presentation, a visual or explainer deck, "scene deck", "a presentation like the video", "fă o prezentare din", "make a presentation from this doc/link/picture", or wants to add to presentations/. Not for lessons built from short-form video (yt-lesson), research briefs (undertone), rendered video files (hyperframes) or .pptx.
---

# Scene deck

A deck is a Python data file: a list of scenes, each a call into a catalogue. The engine draws, animates and
packs it. You decide what each idea looks like when it happens. That decision is the whole job.

Paths below are relative to this skill's folder. In the yt-studio repo, decks live in `presentations/decks/<id>.py`
and build to `presentations/<id>.html`. Elsewhere, make the same two folders in the project at hand.

## 1. Read the source properly

| Source | How |
|---|---|
| Document, PDF, notes | Read all of it. Pull out figures, dates, names and quotes with their page or section. |
| Web link | Fetch the page itself, and the pages it leans on. Note the date of every figure. |
| Picture | Look at it. Decide what it proves; find its credit and pixel size. Copy it to `decks/<id>/`. |
| YouTube or video | Captions with yt-dlp; if missing or rate-limited, the local-whisper skill. Then look at frames (`ffmpeg -vf "fps=1/3,scale=480:-1,tile=4x6"`): speech recognition garbles names, the screen spells them right. |
| Data | Load it and compute the figures. Do not eyeball them. |

Keep a fact list while reading: claim, figure, where it came from. Every number on screen must be on it.
Sponsor content never goes in. Do not reuse a source's logo, mascot or footage; redraw the idea.

## 2. Write the storyboard before any code

One line per scene: **the point in 2 to 5 words, then what moves.** If nothing moves to make the point, it is
a sentence, not a scene. Put it in the narration of the scene next to it.

- 8 to 12 scenes for a page or article, up to about 22 for a long video or report.
- Open with the tension, close with a question or an action.
- Never use the same scene type twice in a row, and rarely more than twice in a deck.
- Pick the scene by the shape of the idea, from `references/scenes.md`. Read it every time.

Show the storyboard first only if the user asked to shape it, or the angle is unclear. Otherwise build.

## 3. Write the deck

```python
DECK = {
    "title": "One light-day away", "summary": "Two sentences for the index.", "kind": "From a report",
    "theme": "harbor",          # clay, harbor, moss, plum
    "mode": "dark",             # optional; otherwise follows the viewer's system
    "lang": "ro",               # optional, default en
    "sources": ["https://...", "report.pdf, p. 4"],
    "scenes": [
        S.waffle(95, "of his work is in Projects", "What a presenter would say here.", rest="5% in Tag", note="Source"),
    ],
}
```

- **Headlines:** 2 to 5 words, one phrase in `*stars*`. Say the point, not the topic.
- **`say`** is required: 1 to 3 spoken sentences. It is the notes view and the only text on a phone, so it
  must carry the scene by itself, in plain words.
- **`note`:** the source of a real figure. Made-up or schematic data must say "Illustration" or "Example" there.
- The deck is written in the language of the user's request. Romanian letters are in the fonts.

If no scene fits, compose one from `kit.py` inside the deck file and pass it through
`S.scene(svg, say, title)`; every `kit` name is available there. Move it into `scenes.py` once a second deck needs it.

## 4. Motion rules

Measured from the video this style comes from. The catalogue follows them; custom scenes must too.

- Between scenes: a hard cut. Within a scene: only what changes moves.
- Things arrive in 0.8s and settle softly, about 0.1 to 0.2s apart. Empty outlines first, then their content.
- A number and its chart run on the same clock (`ease_time`).
- An object that means something persists and changes: the same candle burns lower, it is not redrawn.
- In a comparison both sides share one layout, so only the difference stands out.
- Idle motion (blink, flicker, rain) stays small. No confetti, glow or spinning for its own sake.

## 5. Build and check

```bash
python3 build.py <project>/presentations/decks/<id>.py    # this deck and the index
python3 build.py --all <project>/presentations            # after any engine change
python3 test_deck.py                                      # after a theme, kit or scene change
```

Then in a real browser, on the built file served over http:

1. Run `check.js` (its first lines show how; outside yt-studio, copy it into the served folder first). `problems` must be empty.
2. **Look at every scene at its first and last beat.** The check measures text only; it cannot see a drawing that
   is lopsided, hides a label or means nothing.
3. Look at one scene mid-motion, one in the other colour mode, and one at 390 px wide.
4. Compare every figure on screen with the fact list.

Controls: arrows or space step (dots bottom left fill once per step, so you see what is left before the scene changes), F full screen, O all scenes, P plays by itself, N notes, D light or dark.
Print gives one scene per page.
