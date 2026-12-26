NOTE = {
    "id": "say-it-back",
    "concept": "In your own words",
    "one_liner": "Before the agent builds anything, have it repeat your request in its own words, so a"
                 " misunderstanding costs one reply instead of one rebuild.",
    "prerequisites": [],
    "related": ["grooming-skill", "ticket-scoping", "code-smell-vocabulary"],
    "skeleton": [
        "Agents build well. The bottleneck is now intent.",
        "Ask for your request back, in the agent's words.",
        "Your words repeated prove nothing. A rewording shows the gap.",
        "It works even when you lack the vocabulary.",
        "The longer the run, the more this check is worth.",
    ],
    "mechanism": [
        "Lauren Tan, an engineer on Grok Bot, keeps a skill called *in your own words*. It is about one"
        " sentence long and tells the agent to repeat what you said, but in the agent's words. Tan's"
        " reason, on the Latent Space podcast: agents now print good code by default, so the bottleneck"
        " has become intent. The open question is whether the agent understood you.",

        "The rewording is what makes it a test. An agent can echo your sentence without settling what it"
        " means. To say it differently it has to commit to one reading, and you can compare that reading"
        " with the one in your head. That explanation is this note's, not Tan's.",

        "It matters most outside your own field. Tan was making music for a game with no music"
        " background, and used the skill to have the agent restate the request and offer short clips to"
        " check against. The other cure is to learn the word. Matt Palmer, on the same podcast, gives the"
        " example: you can describe a movement that starts fast and goes slow, or you can say"
        " *exponential easing*. Palmer's way of learning such terms is by talking with the agent.",

        "A related skill does a different job: [[grooming-skill]]. That one interviews you to collect what you left out. This"
        " one checks what you did say. The video adds a useful extension: ask for the top three"
        " assumptions too, which brings some of the missing part into view.",
    ],
    "numbers": [],
    "analogy": None,
    "practice": [
        "Add one line: explain my goal back in your own words before you start.",
        "Ask for its top three assumptions in the same reply.",
        "Correct the restatement, not the finished work.",
        "Outside your field, ask for short samples along with the restatement.",
        "Ask for the proper term for what you are describing, then use it.",
    ],
    "diagrams": [
        {
            "title": "Where a misunderstanding gets caught",
            "caption": "The same wrong reading, caught at two different points. Illustrative, not measured.",
            "svg": '''<svg viewBox="0 0 520 230" role="img"
  aria-label="Two rows. Top row, no restatement: request, then build, then review, where the wrong reading is found and the build is redone. Bottom row, with restatement: request, then the agent says it back, where the wrong reading is found, then one build.">
  <text x="0" y="16" class="d-label">STRAIGHT TO WORK</text>
  <rect x="0" y="28" width="100" height="42" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="50" y="54" class="d-node" text-anchor="middle">request</text>
  <path d="M104 49 H126" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="130" y="28" width="240" height="42" rx="5" fill="var(--interference)" fill-opacity="0.2" stroke="var(--interference)"/>
  <text x="250" y="54" class="d-node" text-anchor="middle">build the wrong thing</text>
  <path d="M374 49 H396" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="400" y="28" width="118" height="42" rx="5" fill="var(--surface-2)" stroke="var(--interference)"/>
  <text x="459" y="54" class="d-node" text-anchor="middle">found here</text>
  <path d="M459 74 V92 H250 V76" stroke="var(--interference)" stroke-width="2" fill="none"/>
  <text x="354" y="108" class="d-label" text-anchor="middle">rebuild</text>
  <text x="0" y="142" class="d-label">SAY IT BACK FIRST</text>
  <rect x="0" y="154" width="100" height="42" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="50" y="180" class="d-node" text-anchor="middle">request</text>
  <path d="M104 175 H126" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="130" y="154" width="118" height="42" rx="5" fill="var(--signal)" fill-opacity="0.2" stroke="var(--signal)"/>
  <text x="189" y="180" class="d-node" text-anchor="middle">found here</text>
  <path d="M189 200 V216 H50 V202" stroke="var(--signal)" stroke-width="2" fill="none"/>
  <text x="262" y="220" class="d-label">one corrected reply</text>
  <path d="M252 175 H274" stroke="var(--muted)" stroke-width="2" fill="none"/>
  <rect x="278" y="154" width="240" height="42" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="398" y="180" class="d-node" text-anchor="middle">build the right thing</text>
</svg>''',
        },
    ],
    "source": {
        "url": "https://www.youtube.com/watch?v=iHjiMAGdD9Y",
        "channel": "Gumirov Brothers",
        "title": "SpaceX Engineer Revealed How The Top 1% Uses AI",
        "duration": "12:20",
    },
    "also": [
        {"url": "https://www.youtube.com/watch?v=wyM8cSv85hk", "channel": "Latent Space",
         "title": "Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer", "duration": "1:02:38"},
    ],
}
