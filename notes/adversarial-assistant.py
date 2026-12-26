NOTE = {
    "id": "adversarial-assistant",
    "concept": "Make the assistant argue against you",
    "one_liner": "Models sound persuasive even when wrong, so set them up to counter-argue first and"
                 " flag their own weak spots, instead of agreeing with you.",
    "prerequisites": [],
    "related": ["checkable-oracle", "hallucination-types", "average-answer-pull"],
    "skeleton": [
        "The AI is fluent, persuasive and imperfect.",
        "In the BCG study it argued harder when pushed back on while wrong.",
        "Have it open with the counter-argument to your premise.",
        "Have it say which claims rest on training and where it is weak.",
        "Then push back on it too. Never take the first answer.",
    ],
    "mechanism": [
        "The failure is social, not factual: a confident, well-written answer lowers your guard."
        " Lakhani's persuasion study found that when consultants pushed back on GPT-4 it often"
        " argued harder, even when wrong. The video does not explain why the model does this; the"
        " point is the defensive habit.",

        "The remedy is a system prompt that inverts the default. He cites a LinkedIn post of"
        " someone's Claude system prompt that starts with the counter-argument that your premise"
        " may be wrong, and for each claim states how much is from training, how confident it is"
        " and where the argument is weak. On top of that: ask for three arguments against a"
        " proposal, ask for extra research on red flags and black swans, and spend tokens freely"
        " on research agents, since models are thrifty by default.",

        "A second speaker, in a Genius Network talk, adds a test for the answer itself:"
        " *true intuition uplifts quietly; false intuition flatters loudly*. An answer that feeds"
        " your ego, or contradicts what you already know to be true, deserves more doubt, not"
        " less. He gives no evidence for the rule; it is a heuristic for spotting the yes-man.",
        "Lauren Tan has a principle for the same move, *attack the premise*. On Latent Space, Tan describes it as a way out of being stuck: when you keep butting your head against a problem, stop trying fixes and question the assumptions that define it. The Gumirov Brothers' video moves it earlier, to before the draft, because a review can only tell you whether the work followed the brief. If the offer is weak, a better sales page will not save it.",
    ],
    "numbers": [],
    "analogy": None,
    "practice": [
        "Add to your system prompt: counter-argue first, mark confidence and weak points.",
        "For any proposal ask for three reasons it is wrong or irrelevant.",
        "Run a second pass for red flags and black swans; allow it extra tokens.",
        "Push back on the answer yourself before acting on it.",
        "Close with: what should I have asked you? What am I missing? What are my blind spots?",
        'Stuck after several fixes? Say: attack the premise of this problem.',
        'Before a big draft, ask whether solving it as stated gets you the result you want.',
    ],
    "diagrams": [],

    "source": {
        "url": "https://www.youtube.com/watch?v=vFOnDsy58NU",
        "channel": "Silicon Valley Girl",
        "title": "Harvard AI Professor: The People Most at Risk From AI Aren’t Who You Think",
        "duration": "51:35",
    },
    "also": [
        {
            "url": "https://www.youtube.com/watch?v=sfXuNNY_smE",
            "channel": "Genius Network Highlights",
            "title": "If I Had 10 Minutes With Your AI Prompts, Here's What I'd",
            "duration": "10:23",
        },
        {'url': 'https://www.youtube.com/watch?v=iHjiMAGdD9Y', 'channel': 'Gumirov Brothers', 'title': 'SpaceX Engineer Revealed How The Top 1% Uses AI', 'duration': '12:20'},
        {'url': 'https://www.youtube.com/watch?v=wyM8cSv85hk', 'channel': 'Latent Space', 'title': 'Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer', 'duration': '1:02:38'},
    ],
}
