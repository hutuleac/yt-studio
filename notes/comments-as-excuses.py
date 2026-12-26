NOTE = {
    "id": "comments-as-excuses",
    "concept": "Comments as an escape hatch",
    "one_liner": "Give an agent a place to write prose and it will use it to justify the shortcut, so replace"
                 " the comment with an error that asks for the real fix.",
    "prerequisites": [],
    "related": ["docs-drift", "deterministic-gauntlet", "trust-pyramid", "patterns-spread"],
    "skeleton": [
        "Agents explain a shortcut instead of avoiding it.",
        "The comment makes the shortcut look approved.",
        "The next agent reads it and does the same.",
        "Lauren Tan's team banned 99% of comments.",
        "A lint error can say: fix the root cause.",
    ],
    "mechanism": [
        "Lauren Tan found agents using comments, docs, rules and skills as a place to write down why they"
        " did not do the right thing. The timers that slowed Cursor down came with comments explaining why"
        " each quick fix was justified. The right fix was hard, and the comment was a way out.",

        "The opposite failure uses the same channel. An agent over-reacts to one small correction, writes"
        " it down, and from then on it is treated as a rule that can never be broken.",

        "So the Grok Bot team banned 99% of comments. Tan gives three reasons: they go stale, people"
        " rarely read them, and they hand the agent an excuse. The worst part is a fourth: they can't be"
        " enforced. A note telling the next agent not to do something is never something you can trust."
        " ([[docs-drift]] covers the staleness.)",

        "What replaces them is a lint rule with a helpful message, one that tells the agent to fix the"
        " root cause rather than patch around it. Same sentence, better place. It appears at the moment"
        " of the mistake, and the work can't go through until it is dealt with. In the Pocock livestream"
        " the same idea is put as the agent bumping into the rules at the right moment, instead of having"
        " to remember them.",
    ],
    "numbers": [
        {"value": "99", "unit": "%", "label": "of code comments banned on the Grok Bot team"},
    ],
    "analogy": None,
    "practice": [
        "Search recent agent changes for comments that defend a workaround.",
        "Treat each one as a bug report about the code beneath it.",
        "Write lint messages that name the real fix, not only the ban.",
        "Before banning comments, decide where a real why will live.",
        "Check your rules file for one-off corrections that became laws.",
    ],
    "diagrams": [
        {
            "title": "The same advice in two places",
            "caption": "A comment can be read and ignored. A failing check has to be dealt with.",
            "svg": '''<svg viewBox="0 0 520 210" role="img"
  aria-label="Two rows. As a comment: shortcut, then a comment that justifies it, then it is merged and copied. As a lint error: shortcut, then an error saying fix the root cause, then the real fix is merged, with a loop back until it passes.">
  <text x="0" y="16" class="d-label">AS A COMMENT</text>
  <rect x="0" y="28" width="120" height="44" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="60" y="55" class="d-node" text-anchor="middle">shortcut</text>
  <path d="M124 50 H146" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="150" y="28" width="190" height="44" rx="5" fill="var(--interference)" fill-opacity="0.18" stroke="var(--interference)"/>
  <text x="245" y="55" class="d-node" text-anchor="middle">note: why it's fine</text>
  <path d="M344 50 H366" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="370" y="28" width="148" height="44" rx="5" fill="var(--interference)" fill-opacity="0.18" stroke="var(--interference)"/>
  <text x="444" y="55" class="d-node" text-anchor="middle">merged, copied</text>
  <text x="0" y="118" class="d-label">AS A LINT ERROR</text>
  <rect x="0" y="130" width="120" height="44" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="60" y="157" class="d-node" text-anchor="middle">shortcut</text>
  <path d="M124 152 H146" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="150" y="130" width="190" height="44" rx="5" fill="var(--signal)" fill-opacity="0.18" stroke="var(--signal)"/>
  <text x="245" y="157" class="d-node" text-anchor="middle">error: fix the cause</text>
  <path d="M344 152 H366" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="370" y="130" width="148" height="44" rx="5" fill="var(--signal)" fill-opacity="0.18" stroke="var(--signal)"/>
  <text x="444" y="157" class="d-node" text-anchor="middle">real fix merged</text>
  <path d="M245 178 V194 H60 V180" stroke="var(--signal)" stroke-width="2" fill="none"/>
  <text x="258" y="198" class="d-label">again until it passes</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=O_zcc6Xl12g",
        "channel": "AI Engineer",
        "title": "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI",
        "duration": "17:31",
    },
    "also": [
        {"url": "https://www.youtube.com/watch?v=MN9dGgmLyso", "channel": "Matt Pocock",
         "title": "LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX",
         "duration": "1:05:36"},
    ],
}
