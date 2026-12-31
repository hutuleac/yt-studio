# Scene catalogue

Choose by the shape of the idea. `head` is a string or `[(beat, text), ...]` when the headline changes on the way.
`say` is always required, `note` always optional. Working examples: `presentations/decks/*.py` in yt-studio.

## Open, speak, close
| Scene | Use when | Call |
|---|---|---|
| cover | First scene | `cover(title, sub, say, art=None)`; `art` is custom SVG for the right half |
| quote | Someone's exact words are the evidence | `quote(words, who, say, role, mark)`; `mark` is the phrase to light up |
| number | One figure is the story | `number(value, label, say, head, pre, suf, dec)` |
| photo | A real picture proves the point | `photo(head, "id/file.jpg", say, mark=(x, y), label, credit, size=(w, h))`; mark in fractions of the picture |
| closing | Last scene: a question or an action | `closing(title, say, sub, cta)` |

## How much
| Scene | Use when | Call |
|---|---|---|
| waffle | A share of a whole | `waffle(95, label, say, rest="5% ...", head)` |
| bars | 2 to 7 things on one scale | `bars(head, [(label, value)], say, suf, dec, hot=0)` |
| line | A change over time | `line(head, [(name, ys, "a")], xs, say, ymax, unit, step)`; step=True for counts that jump |
| gauges | Load or capacity running out | `gauges(head, [(label, percent, "bad"/"ok")], say)` |
| shrink | A lot becomes very little | `shrink(600, "1 or 2", unit, [files], say, keep=2)` |
| matrix | What passes and fails, across attempts | `matrix(rows, cols, [(big, unit, [[1, 0, None]])], say, head)`; one beat per stage |
| seesaw | Two weights that are not equal | `seesaw(head, (40, label), ("1", label), say)`; the left stack is drawn one bar per unit, up to 60 |
| receipts | Two calculations that end differently | `receipts(head, (title, [(label, amount, hot)], total, "b"), (...), say)` |

## This or that
| Scene | Use when | Call |
|---|---|---|
| versus | Then and now, habit by habit | `versus(left, right, [(old, new)], say)`; up to 5 rows |
| pick | Two approaches, one is wrong | `pick(head, (title, [points]), (title, [points]), say)`; the second gets a cross beside its title |
| rewrite | The wording itself is the lesson | `rewrite(head, (label, "text with [phrases]", verdict), (...), say)` |
| race | The same job with and without something | `race(head, (title, has_file, passed), (...), say)` |

## How it works
| Scene | Use when | Call |
|---|---|---|
| fanout | One thing splits into parallel parts | `fanout(head, task, [parts], say, ask=(index, question), kicker, progress=True)`; progress=False when the parts are choices |
| sorter | A check sends things two ways | `sorter(head, [(item, True/False)], say, yes, no, judge, person_waits=True)`; at most 5 and 2; person_waits=False when the right side is a loss |
| juggle | Attention spread over too many things | `juggle(head, [3 to 6 tabs], say, badge, ends)` |
| steps | Do this, then this | `steps([(title, detail, art)], say)`; art: `("cmd", text)` for a shell, `("ask", text)` for a prompt, `("icon", name)`, `("add", mistake, line, file)` |
| cycle | A habit that repeats | `cycle(head, center, [3 or 4 stops], say)` |
| timeline | Dated events | `timeline(head, [(when, what)], say)`; 2 to 7 |
| months | A grid of periods that flips at one point | `months(head, [names], switch, say, before, after)`; up to 12; before/after: laptop, cloud or an icon name |

## Metaphors
| Scene | Use when | Call |
|---|---|---|
| candle | Something runs out or fades, in stages | `candle([(label, words, 1..0)], say)`; 0 puts it out |
| umbrella | A fix that outlived its problem | `umbrella(first, then, label, [3 fixes], say)` |
| daynight | A burden that never lets go, then relief | `daynight(first, then, [badges], say)`; an odd number of badges ends in daylight |
| locks | What must stay protected | `locks(head, [(label, icon)], say)`; 2 to 4 |

Icons: server key bin file eye box clock chat money people flag bolt check.

## Colours
`a` is the accent: the point, the problem, the thing to look at. `b` is the answer or the new way. `c` is a warm
neutral. `ok` is pass. Text on a fill uses its partner: `ona`, `onb`, `onc`, `onok`, `onnight`. Never write a hex
value in a deck; all four themes and both modes are contrast-tested only through these names.
