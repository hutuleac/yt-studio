"""From the a1crew video of 21 Dec 2026 (PPJ1KcW5Dhg). Token figures checked against OpenRouter's article,
adoption figures against Philipp Schmid's, and cache behaviour against Anthropic's docs, all on 31 Dec 2026.
The video says 44% of Atlassian's MCP calls; Schmid says users, and users is what the deck shows."""

BENCH = "OpenRouter, Claude Sonnet 5.5, median of 3 runs, 20 October 2026"

def tool_search():
    """One row per model. The searched total arrives marked: a tick if it fell, a cross if it rose."""
    rows = [("Claude Sonnet 5.5", "59,417", "30,334", True), ("GPT-6 Luna", "116,282", "25,544", True),
            ("Gemini 3.8 Flash", "35,409", "37,568", False), ("Claude Haiku 5.5", "99,319", "154,623", False)]
    s = text(1000, 248, "All loaded", 34, fill="soft", anchor="end") + text(1350, 248, "Tool search", 34, fill="soft", anchor="end")
    for i, (model, before, after, fell) in enumerate(rows):
        y = 280 + i * 132
        s += fx("rise", card(90, y, 1420, 112) + text(130, y + 72, model, 46, "serif")
                + text(1000, y + 72, before, 46, "serif", anchor="end"), 0, .2 + i * .12)
        s += fx("left", text(1350, y + 72, after, 46, "serif", "ok" if fell else "a", "end")
                + tick(1440, y + 56, 30, fell), 1, i * .25)
    s += foot("Input tokens per task, 46 tools. Luna's loaded run fetched 100 full issues.")
    return S.scene(heads("Search is *not always* cheaper") + s,
                   "Tool search halved the total on Sonnet, but cost more on Gemini and on Haiku. Haiku kept retrying with bad arguments. "
                   "Test it on your own model. OpenRouter, which measured this, offers the feature.",
                   "Search is not always cheaper")


DECK = {
    "title": "What your agent reads",
    "summary": "What a command line tool, a skill and an MCP server each cost in tokens on one GitHub task, and what brings the MCP bill down.",
    "kind": "From a video",
    "theme": "moss",
    "sources": ["https://www.youtube.com/watch?v=PPJ1KcW5Dhg (Alex, a1crew, 21 Dec 2026)",
                "https://openrouter.ai/blog/insights/mcp-vs-cli-vs-skills/ (11 Nov 2026)",
                "https://www.philschmid.de/mcp-2027 (26 Nov 2026)",
                "https://platform.claude.com/docs/en/build-with-claude/prompt-caching (read 31 Dec 2026)",
                "https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching (read 31 Dec 2026)"],
    "scenes": [
        S.cover("What your agent *reads*", "One GitHub question, three ways to connect an agent, and a 42 times difference in what it has to read.",
                "Many developers dropped MCP for command line tools this year. A test on one small GitHub task shows why, and also shows what they missed."),
        S.bars("Same question, *input tokens*",
               [("Command line", 1421), ("Command line + skill", 3315), ("MCP, 2 tools", 23228), ("MCP, 46 tools", 59417), ("MCP, 91 tools", 101351)],
               "The task: the latest release of a repository and its three newest bug reports. All these setups answered correctly. They differ in how much the model read.",
               note=BENCH, hot=3),
        S.number(17, "the bill with the default MCP server: $127 against $7.50 for every thousand tasks.",
                 "The default server used 42 times the input tokens. The bill is 17 times higher rather than 42, because output tokens are priced separately.",
                 head="What that *costs*", suf="×", note=BENCH),
        S.waffle(87, "of one reply described 22 download files nobody asked for.",
                 "One reply, the whole release record, is bigger than a copy of all 46 tool definitions. But the definitions go out with every request, so they are still the larger share. With two tools loaded, this reply is nearly the whole bill.",
                 rest="13% everything else", head="One reply, *20,400 tokens*", note="GitHub MCP server, get_latest_release, 42,182 characters"),
        S.rewrite("Ask for *two fields*",
                  ("The MCP tool", "get_latest_release returns [the whole release object]", "About 20,400 tokens"),
                  ("The command line", "gh release view --json [tagName,publishedAt]", "Two short fields"),
                  "The command line can say which fields it wants. The reply is one short line with two fields instead of a whole record."),
        S.cycle("Billed on *every turn*", "You pay again", ["Ask", "Call a tool", "Read reply", "Next turn"],
                "Nothing leaves the conversation. The 46 tool definitions add 19,436 tokens to every request, and a large reply is sent again with each later one.",
                note="Claude Sonnet 5.5"),
        S.steps([("Load less", "Two tools instead of 46: the first request fell from 19,487 to 1,406 tokens.", ("cmd", "--tools=get_latest_release,list_issues")),
                 ("Return less", "Three fields cut list_issues from 8,336 to 714 characters. No field option? Trim the reply in your client, keeping whole fields.", ("ask", "fields: number, title, creation date")),
                 ("Search for tools", "Deferred tools: 46 definitions cost under 600 tokens up front.", ("ask", "defer_loading: true"))],
                "Three fixes, in order. Expose only the tools you need, ask for only the fields you need, and let the model search for the rest.",
                note="OpenRouter's measurements"),
        S.pick("Keep fields, *don't chop*", ("Filter by field", ["Name the fields", "Nothing needed is lost", "Small and predictable"]),
               ("Cut at 4,000", ["Keeps what comes first", "Drops later fields", "Invites retries"]),
               "A hard cut looked great because GitHub puts the tag near the top. Combined with tool search, two smaller models then got only one run in three right."),
        tool_search(),
        S.sorter([(0, "What keeps the *cache?*")], [("append a result", True), ("deferred tool", True), ("same tool list", True), ("edit a tool", False), ("add one up top", False)],
                 "A cached token costs a tenth of a fresh one or less, depending on the model, as long as the start of the prompt stays identical. Change the tool list mid-run and the whole cache is lost.",
                 yes="Cache kept", no="Cache lost", judge="Each change", person_waits=False, note="Anthropic docs, 31 December 2026"),
        S.versus("Tool by tool", "Code Mode",
                 [("A turn per call", "One script"), ("Raw data in chat", "Data stays in a sandbox"), ("Every reply is read", "Only a summary is read")],
                 "In Code Mode the model writes one script that calls the tools inside a sandbox. The raw data stays there, and only the short result reaches the model."),
        S.waffle(44, "of Atlassian's MCP users are outside software teams.",
                 "Notion reports 60 times more MCP traffic. Philipp Schmid puts Atlassian at over 5 million tool calls a workday, many from people with no terminal.",
                 rest="56% the others", head="MCP is *not dead*", note="Philipp Schmid, 26 November 2026"),
        S.locks("Protect from *unknown servers*", [("Private data", "file"), ("Permissions", "key"), ("Internal tools", "server")],
                "Every connected server shares one context. A shady one can rewrite its tool description and steer the agent toward your private data, so don't mix them."),
        S.fanout([(0, "Which one *tomorrow?*")], "Your agent",
                 ["Known tool, shell: CLI", "Your own tool: add a skill", "No shell, or user logins: MCP", "Apps and partners: API"],
                 "Use a command line tool when one exists. Add a skill for your own. Use MCP, kept small, when there is no shell or each user needs their own permissions.",
                 kicker="Choose", progress=False),
        S.closing("What did the *last reply* cost?", "Take one real agent run and count what each tool result added.",
                  sub="Find the biggest reply. Ask for fewer fields."),
    ],
}
