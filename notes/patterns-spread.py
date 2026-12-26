NOTE = {
    "id": "patterns-spread",
    "concept": "Agents copy the garden",
    "one_liner": "An agent treats whatever is already in the codebase as the house style, so one workaround"
                 " left in place becomes many.",
    "prerequisites": [],
    "related": ["codebase-as-environment", "no-greenfield", "docs-drift", "average-answer-pull"],
    "skeleton": [
        "Your codebase is one of the agent's largest inputs.",
        "Whatever is there looks like the approved pattern.",
        "So a workaround gets copied by the next agent.",
        "At agent speed, weeds spread before you notice.",
        "Block new cases first. Then clean up the old ones.",
    ],
    "mechanism": [
        "Agents produce output from their input, and the code they read is one of the biggest inputs they"
        " get. An agent has no way to know that a pattern was a rushed fix someone regretted. It sees code"
        " that exists, and takes it for how things are done here. Workarounds, deprecated calls and old"
        " debt all get copied on equal terms with the good parts.",

        "Speed is what turns this from an annoyance into a problem. Lauren Tan remembers"
        " coming in to three pull requests to review in 2024, and puts today's number at more like 300."
        " With code arriving as a near-continuous stream, a bad pattern multiplies before anyone notices"
        " it.",

        "Tan's example comes from Cursor. Agents kept reaching for timers such as `setTimeout` and"
        " `requestAnimationFrame` as quick fixes. The real cause sat deeper: VS Code's imperative style"
        " clashed with React's declarative one, and the timers papered over the gap. They spread"
        " everywhere, and creating and destroying so many of them made the app lag.",

        "This is a different failure from the one in [[codebase-as-environment]]. There the agent repeats"
        " a mistake because it remembers nothing. Here it repeats one because it read your code"
        " carefully. The upside works the same way: in a clean codebase, what gets copied is the good"
        " part.",
    ],
    "numbers": [
        {"value": "3 → 300", "unit": "pull requests", "label": "to review, 2024 against now, as Tan tells it"},
    ],
    "analogy": {
        "text": "It's like you have some weeds or pests growing in your garden, and then they spread"
                " everywhere before you know it.",
        "note": "The gardener does not place every leaf. The job is the frame things grow on, and pulling"
                " weeds early.",
    },
    "practice": [
        "Find one workaround that agents keep repeating.",
        "Add a rule that blocks new copies of it.",
        "Then remove the copies that already exist.",
        "Ask what the workaround was hiding, and fix that.",
        "Delete deprecated code instead of marking it deprecated.",
    ],
    "diagrams": [
        {
            "title": "One workaround, three rounds of agents",
            "caption": "Each agent reads the code before it and copies what it finds. Illustrative, not measured.",
            "svg": '''<svg viewBox="0 0 520 220" role="img"
  aria-label="Three grids of nine files side by side. In the first, one file holds a workaround. In the second, three files do. In the third, seven of nine do.">
  <rect x="0" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="48" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="96" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="0" y="74" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="48" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="96" y="74" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="0" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="48" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="96" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <text x="68" y="16" class="d-label" text-anchor="middle">first shortcut</text>
  <path d="M146 94 H180" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="190" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="238" y="26" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="286" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="190" y="74" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="238" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="286" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="190" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="238" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="286" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <text x="258" y="16" class="d-label" text-anchor="middle">next agents</text>
  <path d="M336 94 H370" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="380" y="26" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="428" y="26" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="476" y="26" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="380" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="428" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="476" y="74" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="380" y="122" width="40" height="40" rx="4" fill="var(--surface-2)" fill-opacity="1" stroke="var(--line)"/>
  <rect x="428" y="122" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <rect x="476" y="122" width="40" height="40" rx="4" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <text x="448" y="16" class="d-label" text-anchor="middle">a while later</text>
  <rect x="0" y="190" width="16" height="16" rx="3" fill="var(--interference)" fill-opacity="0.55" stroke="var(--interference)"/>
  <text x="24" y="203" class="d-label">file with the workaround</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=O_zcc6Xl12g",
        "channel": "AI Engineer",
        "title": "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI",
        "duration": "17:31",
    },
}
