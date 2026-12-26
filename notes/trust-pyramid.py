NOTE = {
    "id": "trust-pyramid",
    "concept": "The upside-down trust pyramid",
    "one_liner": "Put each correction in the most automatic layer that can hold it: code design first, then"
                 " static checks and tests, then verification, and written rules last.",
    "prerequisites": [],
    "related": ["deterministic-gauntlet", "patterns-spread", "choke-point", "claude-md-as-index"],
    "skeleton": [
        "Spend most effort where the code does the checking.",
        "Best: design the mistake out.",
        "Next: a lint rule, a type or a test.",
        "Then: let the agent run and verify its work.",
        "Last: prose, for what truly needs judgment.",
    ],
    "mechanism": [
        "Lauren Tan draws the agent's environment as a pyramid standing on its point. The two wide layers"
        " at the top are deterministic: first the code itself (API design, architecture, refactoring),"
        " then lint rules, types, compilers and tests. Verification comes next. The narrow tip is prose:"
        " rules, skills and `AGENTS.md`, kept for things that need judgment.",

        "The order follows cost. A check in code gives the same answer every time and runs without anyone"
        " reading it. In an interview with Matt Palmer, Tan calls prose and human review the most"
        " expensive parts of an agent loop, so the aim is to keep moving each problem upwards. The lower"
        " a rule sits, the more often you pay for it.",

        "Two examples show the top layers at work. Tan's team found that anything that requires nuance to"
        " use well often leads to slop, and React's `useEffect` is the classic case. It has good uses,"
        " but agents misuse it, so it is banned in product code and allowed only in some places inside"
        " the APIs of Dune, the team's own framework. The other is folder structure. Agents kept"
        " importing main-thread code into the renderer, which made the interface stutter. Now two top-level"
        " folders are named for the two sides, and imports between them are forbidden by lint rules and a"
        " dependency check.",

        "Neither rule is clever. Tan's point is what each one removes: one less thing to look for in"
        " review, for good. Why a written rule fades is its own note:"
        " [[deterministic-gauntlet]]. This is the map for where to put it instead.",
    ],
    "numbers": [],
    "analogy": None,
    "practice": [
        "When you correct the agent, ask: which layer could hold this?",
        "Try the top first. Can the API make the mistake impossible?",
        "If not, write a lint rule, a type or a test.",
        "If a feature takes nuance to use well, ban it and allow named exceptions.",
        "Name folders for their boundary, and block imports across it.",
        "Write prose only for what still needs judgment.",
    ],
    "diagrams": [
        {
            "title": "Where a correction should live",
            "caption": "Start at the top and move down only when a layer can't hold the rule. Widths show"
                       " priority, not measured effort.",
            "svg": '''<svg viewBox="0 0 520 250" role="img"
  aria-label="An upside-down pyramid of four layers. Widest at the top: code design. Then lint, types and tests. Then verification. The narrow tip at the bottom: prose rules. The top is labelled checked by code, the bottom read by a model.">
  <path d="M10 14 H510 L462 66 H58 Z" fill="var(--signal)" fill-opacity="0.34" stroke="var(--signal)"/>
  <path d="M63 72 H457 L409 124 H111 Z" fill="var(--signal)" fill-opacity="0.22" stroke="var(--signal)"/>
  <path d="M116 130 H404 L356 182 H164 Z" fill="var(--signal)" fill-opacity="0.11" stroke="var(--signal)"/>
  <path d="M169 188 H351 L303 240 H217 Z" fill="var(--interference)" fill-opacity="0.2" stroke="var(--interference)"/>
  <text x="260" y="45" class="d-node" text-anchor="middle">code design: make it impossible</text>
  <text x="260" y="103" class="d-node" text-anchor="middle">lint, types, tests: make it fail</text>
  <text x="260" y="161" class="d-node" text-anchor="middle">verification: run it</text>
  <text x="260" y="217" class="d-node" text-anchor="middle">prose: ask</text>
  <text x="0" y="236" class="d-label">every rule here gets reread</text>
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
        {"url": "https://www.youtube.com/watch?v=7_kbBlaCQ9k", "channel": "Matt Palmer",
         "title": "Software factories, the future of engineering, and mindset with Lauren Tan",
         "duration": "1:32:41"},
    ],
}
