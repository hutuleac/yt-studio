NOTE = {
    "id": "judgeable-work",
    "concept": "Pick work you can judge at a glance",
    "one_liner": "Everyone rents the same models, so start from a job you have done for years, where"
                 " you can tell good work from bad almost instantly.",

    "prerequisites": [],
    "related": ["skill-from-corrections", "checkable-oracle", "verification-sets-the-pace"],

    "skeleton": [
        "Everyone has the same model. The difference is how the work is wired.",
        "What you learned doing your job is the part the model does not have.",
        "Pick a result where you can tell good from bad almost instantly.",
        "Charge for the finished result, not your hours.",
    ],

    "mechanism": [
        "Garry Tan, Y Combinator's CEO, in a clip Nate Herk plays: the 2x people and the 100x people"
        " use the exact same Claude, so the leverage is not in the model but in how you wire the"
        " work. Coding is not the gate either: by Tan's account, someone on YC's finance team who is"
        " not a programmer collapsed about 100 Excel workbooks into one app.",

        "What is left is what you know. Tan describes a trend of founders aged 35 to 45 who have been"
        " around and know what to build; Tan says 400 of those people can outperform an entire"
        " department. Herk draws the general point: AI is new to everyone, but the"
        " details you picked up over years on a job are not in the model, so build around those.",

        "Judging fast matters because your corrections are how the work improves. If you cannot say"
        " at a glance what is wrong, you cannot steer the next attempt. This is a different test"
        " from [[checkable-oracle]]: there a machine grades the output and the agent can loop alone;"
        " here the grader is your own trained eye, which is what starts the file off.",

        "To choose the first job, Tan asks one question: what task do you do every week that you hate"
        " the most? Following up after a sales call is Herk's example.",

        "Pricing follows. The hours per result fall as your process improves, so billing hours would"
        " pay you less for delivering faster and better work.",

        "The headline figure needs its limits. Tan says there are companies going from zero to 15"
        " million dollars of annual recurring revenue in about four months with two or three people"
        " and a few hundred skill files, without naming them in that clip. Herk says Tan elsewhere"
        " names Emergent, with 15 people at that number. Tech Startups reported Emergent passing 15"
        " million about 90 days after launch, alongside a 30 million dollar funding round; that report"
        " gives no headcount. It is an outlier, not a forecast for your first job.",
    ],

    "numbers": [
        {"value": "$15M", "unit": "ARR", "label": "in about four months with two or three people, says Tan, naming no company"},
        {"value": "100", "unit": "workbooks", "label": "collapsed into one app by a non-programmer, per Tan"},
    ],

    "analogy": None,

    "practice": [
        "Ask Claude: \u201cInterview me about my work until you really understand what I'm good at.\u201d",
        "Then ask for three results a business would pay for monthly, and who would buy each.",
        "Of the three, pick the one you can judge as good or bad almost instantly.",
        "Price the finished result by its value, not by the time it took you.",
    ],

    "diagrams": [],

    "source": {"url": "https://www.youtube.com/watch?v=7act2C9Vwm0", "channel": "Nate Herk | AI Automation",
               "title": "Y Combinator CEO Explains: The New Rules of Building a Company", "duration": "11:57"},
    "also": [
        {"url": "https://techstartups.com/2025/09/24/emergent-raises-30m-in-series-a-funding-led-by-lightspeed-hits-15m-arr-just-90-days-after-launch/",
         "channel": "Tech Startups", "title": "Emergent raises $30M in series A funding led by Lightspeed, hits $15M ARR just 90 days after launch",
         "duration": "article"},
    ],
}
