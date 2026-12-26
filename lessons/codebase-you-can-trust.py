LESSON = {
    "id": "codebase-you-can-trust",
    "title": "Fix the garden, not the agent",
    "subject": "Agent-ready codebases",
    "standfirst": "When an agent gets something wrong, the lasting fix is in the codebase. Lauren Tan's"
                  " keynote shows how to do that until there is little left to review.",
    "audience": "You run coding agents on a real codebase and keep making the same corrections.",
    "notes": ["patterns-spread", "trust-pyramid", "comments-as-excuses", "feature-map", "review-the-evidence"],
    "bridges": {
        "trust-pyramid": "Blocking a weed takes a rule. The next question is where that rule should live.",
        "comments-as-excuses": "Prose sits at the bottom of the pyramid for a second reason: agents write in it"
                               " too.",
        "feature-map": "Static checks stop the known mistakes. For the rest, the agent has to run the app, and"
                       " know where to look.",
        "review-the-evidence": "With the known mistakes blocked and the app tested, your own review changes"
                               " shape.",
    },
    "closing": {
        "title": "Fix the loop before you automate it",
        "body": "If your basic loop produces slop, automating it produces more slop and burns more tokens. Take"
                " the last correction you gave an agent and turn it into a check today. Automate when there is"
                " little left to correct.",
    },
}
