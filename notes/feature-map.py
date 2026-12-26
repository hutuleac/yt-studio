NOTE = {
    "id": "feature-map",
    "concept": "The feature map",
    "one_liner": "Give the agent a site map of your app as users see it, so it can find and test a feature"
                 " without guessing what you meant.",
    "prerequisites": ["checkable-oracle"],
    "related": ["agent-eyes", "say-it-back", "repo-as-onboarding-packet", "which-test-when"],
    "skeleton": [
        "Let the agent run the app and debug it.",
        "It still has to know what to open.",
        "A feature map lists the app as users see it.",
        "\"The thingy in the left sidebar\" now has a name.",
        "Add a small command-line tool to drive the app.",
    ],
    "mechanism": [
        "The basic form of verification is letting the agent run the code and use the debugging tools"
        " people use, such as the Chrome DevTools protocol. That covers *how* to look. It leaves open"
        " *where*: an agent told to check the thingy in the left sidebar has to guess.",

        "Lauren Tan's verification skills include a feature map, described as a kind of site map of every"
        " feature in the application from the user's point of view. It gives you and the agent shared"
        " vocabulary. A code index can't do this job, because people report problems in terms of what"
        " they see, not which file it lives in.",

        "The second part is a custom command-line tool inside the skill. Without it, an agent works out"
        " how to drive the app afresh each time. With it, every run uses the same driver, which costs"
        " fewer tokens. And because the driver is code, it can be tested itself.",

        "It adds up when a release is cut. Tan's team has agents go through the whole new build like a"
        " real user, look for bugs, open fixes and merge them automatically. That only works on top of"
        " the checks from the rest of this lesson.",
    ],
    "numbers": [],
    "analogy": None,
    "practice": [
        "List your app's features in the words users would use.",
        "For each: how to reach it, and what working looks like.",
        "Keep the map in the repo, next to the verification skill.",
        "Wrap the common steps in one small command-line tool.",
        "Update the map in the same change that adds a feature.",
    ],
    "diagrams": [],

    "source": {
        "url": "https://www.youtube.com/watch?v=O_zcc6Xl12g",
        "channel": "AI Engineer",
        "title": "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI",
        "duration": "17:31",
    },
}
