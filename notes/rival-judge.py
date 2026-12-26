NOTE = {
    "id": "rival-judge",
    "concept": "The rival judge",
    "one_liner": "Models tend to favour answers from their own family, so the reviewer of a draft should"
                 " come from a different one.",
    "prerequisites": [],
    "related": ["adversarial-assistant", "calibrated-judge", "goal-judge", "review-triage",
                "verification-sets-the-pace"],
    "skeleton": [
        "A model reviewing itself is not a neutral judge.",
        "A fresh chat clears the history, not the taste.",
        "Draft with one model family. Judge with another.",
        "Tell the judge to assume there are flaws.",
        "You decide which criticisms hold.",
    ],
    "mechanism": [
        "Lauren Tan's skill plugin has an evals playbook: it helps you build a rubric, then uses models"
        " as judges. One of the judges comes from a different model family than the parent, because Tan"
        " found that models tend to favour responses from their own family. Adding an adversarial model"
        " makes the result, in Tan's words, less biased. Tan said this about evals; the video extends it"
        " to everyday drafts.",

        "Research backs the narrower claim that a model favours *its own* output. Panickssery and"
        " colleagues found evaluators scoring their own text higher where people saw equal quality, and"
        " the better a model recognised its own writing, the stronger the bias. A later study across"
        " seven model families adds a limit: stronger models prefer themselves mostly because their"
        " answers really are better. The harmful part shows up when the model was wrong, and then"
        " stronger models are *more* biased towards their own mistake.",

        "That is why a fresh chat is only half a fix. It removes the conversation that argued for the"
        " draft, but the same model still brings the same preferences. The second study also found that"
        " having the judge reason at length before scoring reduces the harmful bias, which helps when you"
        " only have one model.",

        "A rival is a different set of blind spots, not a correct one. It can invent convincing"
        " objections, so it proposes and you rule. For a judge you run many times, test it against your"
        " own labels first ([[calibrated-judge]]). To change how one assistant answers you, change its"
        " default instead ([[adversarial-assistant]]).",

        "Checking takes a real share of the budget. In the keynote, Tan cites a tweet from an engineer"
        " named Cindy, who puts 70% of daily tokens into verification, and says most of Tan's own usage"
        " goes there too. The video credits Armin Ronacher with the same share. In Ronacher's talk, 70%"
        " is instead roughly how far into a run verification *starts*.",
    ],
    "numbers": [
        {"value": "70", "unit": "%", "label": "of one engineer's daily tokens go to verification, by that engineer's own account"},
    ],
    "analogy": {
        "text": "You just handed the defendant a judge's wig and asked him to sentence himself.",
        "note": "A fresh chat with the same model is, in the video's image, the defendant's twin brother on"
                " the bench.",
    },
    "practice": [
        "Give the finished draft to a model from another company, in a clean chat.",
        "Say: assume this has flaws. Point to weak claims, logical leaps and missing steps.",
        "Leave out who wrote it and why you like it.",
        "Only one model available? Have it reason at length before it scores.",
        "Accept or reject each criticism yourself.",
    ],
    "diagrams": [
        {
            "title": "What a second look can see",
            "caption": "Each circle is what one model misses. A same-family judge misses nearly the same"
                       " things. Illustrative, not measured.",
            "svg": '''<svg viewBox="0 0 520 230" role="img"
  aria-label="Two pairs of circles showing blind spots. Left, author and same-family judge: the circles overlap almost completely, so most flaws are missed by both. Right, author and rival judge: the circles overlap only a little, so few flaws are missed by both.">
  <text x="120" y="18" class="d-label" text-anchor="middle">SAME FAMILY</text>
  <circle cx="108" cy="108" r="66" fill="var(--interference)" fill-opacity="0.28" stroke="var(--interference)"/>
  <circle cx="132" cy="108" r="66" fill="var(--interference)" fill-opacity="0.28" stroke="var(--interference)"/>
  <text x="120" y="105" class="d-node" text-anchor="middle">missed</text>
  <text x="120" y="121" class="d-node" text-anchor="middle">by both</text>
  <text x="120" y="208" class="d-label" text-anchor="middle">most flaws survive</text>
  <path d="M250 24 V206" stroke="var(--line)" stroke-width="1.5" fill="none"/>
  <text x="390" y="18" class="d-label" text-anchor="middle">RIVAL FAMILY</text>
  <circle cx="344" cy="108" r="66" fill="var(--signal)" fill-opacity="0.16" stroke="var(--signal)"/>
  <circle cx="436" cy="108" r="66" fill="var(--signal)" fill-opacity="0.16" stroke="var(--signal)"/>
  <path d="M390 60.7 A66 66 0 0 1 390 155.3 A66 66 0 0 1 390 60.7 Z" fill="var(--interference)" fill-opacity="0.45"/>
  <text x="322" y="105" class="d-node" text-anchor="middle">judge</text>
  <text x="322" y="121" class="d-node" text-anchor="middle">catches</text>
  <text x="458" y="105" class="d-node" text-anchor="middle">author</text>
  <text x="458" y="121" class="d-node" text-anchor="middle">got right</text>
  <text x="390" y="208" class="d-label" text-anchor="middle">only the overlap survives</text>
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
        {"url": "https://www.youtube.com/watch?v=O_zcc6Xl12g", "channel": "AI Engineer",
         "title": "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI", "duration": "17:31"},
        {"url": "https://www.youtube.com/watch?v=JNexz3Tbiu8", "channel": "AI Engineer",
         "title": "Build the Workshop Before the Software Factory — Armin Ronacher, Earendil", "duration": "19:56"},
        {"url": "https://arxiv.org/abs/2404.13076", "channel": "Panickssery, Bowman, Feng",
         "title": "LLM Evaluators Recognize and Favor Their Own Generations", "duration": "article"},
        {"url": "https://arxiv.org/abs/2504.03846", "channel": "Chen et al.",
         "title": "Do LLM Evaluators Prefer Themselves for a Reason?", "duration": "article"},
    ],
}
