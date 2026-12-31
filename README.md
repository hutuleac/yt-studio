<div align="center">

# 🎬 yt-studio

### Ideas worth more than 60 seconds

Short videos, taken apart and put back together as **lessons you can read**,
**decks you can present** and **animated stories you can watch**.

**[▶ Open the library](https://hutuleac.github.io/yt-studio/)** &nbsp;·&nbsp;
**[✨ Watch the presentations](https://hutuleac.github.io/yt-studio/presentations/)**

<a href="https://hutuleac.github.io/yt-studio/presentations/voyager.html">
  <img src="docs/media/presentation.gif" width="800" alt="An animated presentation about Voyager 1: a counter runs up, a robot walks a timeline, a candle burns down">
</a>

</div>

## Why

A good short gets one idea across in a minute, and you have lost it by the next swipe.
yt-studio keeps the idea: what it claims, why it works, a diagram, the numbers, and what to do on Monday.

<img src="docs/media/pipeline.svg" width="960" alt="A short video becomes a note, notes become a lesson, a lesson becomes a page and a deck">

## 📚 Lessons: read them

Every lesson has its own colours and a geometric cover. Concepts come in the order you need them.

<table>
  <tr>
    <td width="50%"><a href="https://hutuleac.github.io/yt-studio/"><img src="docs/media/library.png" alt="The lesson library"></a></td>
    <td width="50%"><a href="https://hutuleac.github.io/yt-studio/context-engineering.html"><img src="docs/media/lesson.png" alt="A lesson cover"></a></td>
  </tr>
  <tr>
    <td align="center">The library</td>
    <td align="center">A lesson</td>
  </tr>
</table>

Diagrams are inline SVG, drawn for the idea and themed for light and dark:

<div align="center">
  <img src="docs/media/diagram.png" width="640" alt="Diagram: attention is U-shaped across a long history, and the middle gets lost">
</div>

## 🖥️ Decks: present them

The same lesson as full-screen slides, with nothing extra to write.

<div align="center">
  <a href="https://hutuleac.github.io/yt-studio/context-engineering-deck.html">
    <img src="docs/media/deck.gif" width="800" alt="A slide deck stepping through bullets, a diagram and a big number">
  </a>
</div>

| Key | What it does |
| --- | --- |
| <kbd>←</kbd> <kbd>→</kbd> | Step through, one point at a time (a clicker works too) |
| <kbd>F</kbd> | Full screen |
| <kbd>D</kbd> | Light or dark |
| <kbd>O</kbd> | Overview of all slides |

## ✨ Presentations: watch them

Animated decks made from any source: a video, a web page, a document, pictures.
Every scene acts out one idea.

<div align="center">
  <a href="https://hutuleac.github.io/yt-studio/presentations/">
    <img src="docs/media/presentations.png" width="800" alt="The presentations index">
  </a>
</div>

## 🚀 Try it

Static HTML, no dependencies. All you need is Python 3.

```bash
git clone https://github.com/hutuleac/yt-studio.git
cd yt-studio
python3 build.py --all                                        # every lesson, deck and the index
python3 build.py lessons/context-engineering.py               # one lesson
python3 skill/yt-show/build.py presentations/decks/voyager.py # one presentation
```

## 🤖 Make your own

Two Claude Code skills do the work: **`yt-lesson`** turns a video link into notes and a lesson,
**`yt-show`** turns any source into an animated presentation. Link them from the repo root,
so a pull also updates them:

```bash
ln -s "$PWD/skill/yt-lesson" ~/.claude/skills/yt-lesson
ln -s "$PWD/skill/yt-show" ~/.claude/skills/yt-show
```

## 🔧 Under the hood

<details>
<summary><b>Notes and lessons</b></summary>

<br>

**A note** (`notes/<id>.py`) is one short video, one concept. It is the durable thing: it owns its
diagrams, numbers and sources, and it does not change when a lesson changes.

**A lesson** (`lessons/<id>.py`) is a list of notes in teaching order, plus the connective tissue
between them.

A note can appear in any number of lessons. Publish a one-note lesson today, and when more shorts on
the same topic pile up, recompile into a bigger one without touching the original note.

</details>

<details>
<summary><b>One source, two outputs</b></summary>

<br>

The page is the lesson at reading detail, built around the `mechanism` prose: why the thing works.

The deck is the same lesson at presenting detail. Each note becomes a divider, its `skeleton` as
bullets, a slide per diagram, then numbers, analogy and practice where the note has them.
`mechanism` never appears on a slide, so `skeleton` stays short lines with no sub-clauses.

</details>

<details>
<summary><b>The concept graph is enforced</b></summary>

<br>

Notes declare `prerequisites`. A lesson that lists a note before one of them fails the build:

```
context-engineering.py: 'tool-overload' needs 'dumb-zone' first — reorder 'notes' in the lesson
```

The `builds on …` line under each heading comes from the same field, so the dependency the reader
sees is the one the build checked. A prerequisite taught by another lesson becomes a link to it.

</details>

<details>
<summary><b>Design</b></summary>

<br>

Illustrated editorial. Covers live in `art.py`, and chapter slides zoom into parts of them.
Diagrams and reading text stay on calm paper in light and dark. Fonts and the favicon are in
`assets/`, which must be served beside the HTML. Sponsor segments never make it into a note.

</details>

<details>
<summary><b>Presentations engine</b></summary>

<br>

`presentations/` has its own index and its own engine in `skill/yt-show/`, separate from the lesson
renderer. Deck sources are `presentations/decks/<id>.py`.

</details>

<details>
<summary><b>One gotcha</b></summary>

<br>

`build.py` sets `sys.dont_write_bytecode = True`. Notes and lessons are data files loaded by path,
and a stale `.pyc` would silently serve the previous version after a same-size edit made within the
same second. Don't remove that line.

</details>

---

Sibling project: [undertone](https://github.com/hutuleac/undertone) turns long-form video into
research briefs. A brief is for recall, a lesson is for comprehension.
