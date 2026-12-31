NOTE = {
    "id": "week-two-dip",
    "concept": "The week-two quit",
    "one_liner": "An agent setup costs more than it saves at first, and most people stop just before"
                 " the context and corrections start paying back.",

    "prerequisites": [],
    "related": ["skill-from-corrections", "judgeable-work"],

    "skeleton": [
        "Week one is a toy: thin library, clumsy skills, more fixing than saving.",
        "Week two is where most people quit.",
        "Week four is where the agent starts answering with your context.",
        "By week twelve a dozen skills run the parts of your week you dreaded.",
    ],

    "mechanism": [
        "Garry Tan's account of the first months: in week one the library is thin, the skills are"
        " clumsy and you fix more than you save. By week four the flywheel catches and the agent"
        " answers with your context. Most people who try it quit in week two.",

        "The reason for the shape is that the two things that make it work are both things you"
        " accumulate: context written into files and corrections written into skills. On day one"
        " there are none, so all you see is the cost of correcting.",

        "Herk's reading is that a bad first attempt then feels like proof that AI cannot do your job,"
        " although Tan says up front that the first one will be bad. The quitting happens at the"
        " point where the effort is largest and the return has not yet shown.",

        "These weeks are Tan's description from experience, not a measured study. Use them as a"
        " reason to decide the trial length in advance, not as a promised date.",
    ],

    "numbers": [
        {"value": "Week 2", "unit": "", "label": "when most people quit"},
        {"value": "Week 4", "unit": "", "label": "when the flywheel catches"},
        {"value": "Week 12", "unit": "", "label": "a dozen skills, and a tool or two others ask to borrow"},
    ],

    "analogy": {
        "text": "It's like watching a kid fall off the bike twice and then just deciding that they're never"
                " going to be able to ride one.",
        "note": "Nate Herk. Two falls say nothing about the ceiling, only that practice has just started.",
    },

    "practice": [
        "Expect the first weeks to cost more time than they save.",
        "Before you start, commit to a trial of at least four weeks.",
        "Judge progress by whether the same correction stops coming back, not by hours saved in week one.",
    ],

    "diagrams": [
        {
            "title": "Where people leave",
            "caption": "Illustrative shape of Tan's account, not measured data: the cost comes first,"
                       " and most quit before the curve turns.",
            "svg": '''<svg viewBox="0 0 460 224" role="img"
  aria-label="A curve of net time saved over twelve weeks. It dips below zero, reaches its low around week two where most people quit, crosses back up at week four and climbs steeply to week twelve.">
  <text x="0" y="14" class="d-label">net time saved</text>
  <line x1="20" y1="140" x2="450" y2="140" stroke="var(--line)" stroke-dasharray="3 3"/>
  <path d="M20 140 C40 168 55 180 90 180 C125 180 140 160 165 140 C250 80 340 50 440 30" fill="none" stroke="var(--signal)" stroke-width="2.5"/>
  <circle cx="90" cy="180" r="5" fill="var(--interference)"/>
  <circle cx="165" cy="140" r="5" fill="var(--signal)"/>
  <circle cx="440" cy="30" r="5" fill="var(--signal)"/>
  <text x="90" y="200" class="d-node" text-anchor="middle">most quit here</text>
  <text x="90" y="216" class="d-label" text-anchor="middle">week 2</text>
  <text x="176" y="156" class="d-label">week 4: it catches</text>
  <text x="440" y="54" class="d-label" text-anchor="end">week 12</text>
</svg>''',
        },
    ],

    "source": {"url": "https://www.youtube.com/watch?v=7act2C9Vwm0", "channel": "Nate Herk | AI Automation",
               "title": "Y Combinator CEO Explains: The New Rules of Building a Company", "duration": "11:57"},
}
