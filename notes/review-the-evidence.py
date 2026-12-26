NOTE = {
    "id": "review-the-evidence",
    "concept": "Review the evidence, not every diff",
    "one_liner": "Once the code checks itself, your review moves to proof that it works, and to samples that"
                 " show what to fix in the environment.",
    "prerequisites": ["trust-pyramid"],
    "related": ["review-checkpoints", "review-triage", "feature-map", "permission-tiers", "rival-judge"],
    "skeleton": [
        "Look at videos, screenshots and diagrams first.",
        "Sample the code. Don't read every change.",
        "One odd mistake: let it go.",
        "Same shortcut from several agents: fix the environment.",
        "Hard to verify? Then keep reading the diffs.",
    ],
    "mechanism": [
        "Lauren Tan says code review on the team has shrunk into looking at verification artifacts: videos,"
        " screenshots, diagrams and formal checks. Tan also built a skill that draws the feature as a"
        " state chart from the user's point of view, and finds it much easier to review next to the"
        " videos. A state chart shows whether the agent understood the intent, which a long diff hides.",

        "It rests on the earlier steps. If every correction becomes a permanent check, there is less to"
        " look for each time, until most changes can merge without a person. [[review-checkpoints]] asks"
        " when a person should look. This is about *what* they look at.",

        "Reading does not stop. In a livestream with Matt Pocock, Tan compares it to running several"
        " restaurants: you can't taste every dish, but you never stop tasting. You go in each day, pick"
        " samples and look hard. A one-off mistake may need nothing. When several agents take the same"
        " shortcut, you change the lint rules, types or skills, not that one agent.",

        "The results are self-reported, by someone who builds the product. The team merged 11,000 pull"
        " requests in a month, and about 0.5% get reverted, a share Tan says has fallen. A revert rate"
        " counts what was undone, not every bug. Tan says the app also got faster, without giving figures."
        " And volume is not features: on Latent Space, Tan put new features at perhaps under 20% of those"
        " changes, with the rest going to fixes, speed and polish.",

        "The limit is Tan's own. Where work is very hard to verify by program, it is very hard to reach"
        " this point. It also took Tan six months.",
    ],
    "numbers": [
        {"value": "11,000", "unit": "pull requests", "label": "merged by the team in one month"},
        {"value": "0.5", "unit": "%", "label": "of them reverted, roughly; not the same as a bug rate"},
        {"value": "<20", "unit": "%", "label": "of them new features, by Tan's estimate"},
        {"value": "6", "unit": "months", "label": "for Tan to reach this level of trust"},
    ],
    "analogy": {
        "text": "You cannot be tasting every single dish that comes out of your kitchen, especially if you have"
                " multiple restaurants.",
        "note": "You taste to learn about the kitchen, not to approve the plate.",
    },
    "practice": [
        "Ask for a video or screenshots with every visible change.",
        "Ask for a state chart when the behaviour has several steps.",
        "Read a few changes closely each day, chosen at random.",
        "Seen the same shortcut twice? Turn it into a check.",
        "Track how often changes get reverted before you loosen review.",
        "Keep full review where a mistake can't be undone.",
    ],
    "diagrams": [
        {
            "title": "What a sample is for",
            "caption": "The sample decides what changes in the environment, not only whether one change passes.",
            "svg": '''<svg viewBox="0 0 520 210" role="img"
  aria-label="A flow. Many changes lead to a small sample. The sample splits: a one-off mistake leads to move on; the same shortcut several times leads to add a check, which loops back to improve all future changes.">
  <rect x="0" y="62" width="126" height="46" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="63" y="90" class="d-node" text-anchor="middle">all changes</text>
  <path d="M130 85 H156" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="160" y="62" width="110" height="46" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="215" y="90" class="d-node" text-anchor="middle">a sample</text>
  <path d="M274 85 H292 V34 H310" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <path d="M274 85 H292 V136 H310" stroke="var(--signal)" stroke-width="2" fill="none"/>
  <text x="314" y="10" class="d-label">one-off mistake</text>
  <rect x="314" y="18" width="204" height="40" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="416" y="43" class="d-node" text-anchor="middle">move on</text>
  <text x="314" y="106" class="d-label">same shortcut, several agents</text>
  <rect x="314" y="114" width="204" height="44" rx="5" fill="var(--signal)" fill-opacity="0.2" stroke="var(--signal)"/>
  <text x="416" y="141" class="d-node" text-anchor="middle">add a check</text>
  <path d="M416 162 V184 H63 V112" stroke="var(--signal)" stroke-width="2" fill="none"/>
  <text x="240" y="202" class="d-label" text-anchor="middle">every later change passes through it</text>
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
        {"url": "https://www.youtube.com/watch?v=wyM8cSv85hk", "channel": "Latent Space",
         "title": "Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer", "duration": "1:02:38"},
    ],
}
