# nodback

[![skills.sh](https://skills.sh/b/t1ll/nodback)](https://skills.sh/t1ll/nodback/nodback)

**Stop typing "yes to 3, 7 and 12". Decide each item with a tap, talk through the ones that need it, and Claude reads it back.**

nodback is a skill for [Claude Code](https://code.claude.com). When Claude has a list of things for you to decide (audit findings, copy edits, UI changes, a checklist), it doesn't paste them into chat. It publishes a [claude.ai artifact](https://code.claude.com/docs/en/artifacts) with buttons on every row (**Approve** and **Skip**, or ones Claude names for the task, like Keep / Merge / Close), a **Discuss** button and a comment thread. You go through it whenever you like, on any device. Claude then reads your decisions straight from the artifact and gets to work.

<p align="center"><img src="docs/nodback-demo.gif" alt="Claude publishes a review page with Ship, Later and Drop buttons. One row goes to Discuss and Claude answers in its thread with a new version, which gets shipped. The rest is finished on a phone with every decision syncing live, then Claude reads the decisions back and does what each button says" width="100%"></p>

## Why

Reviewing in chat is the slow part of working with an agent. Claude lists 26 findings, you scroll up, quote, and type "yes to 3, 7 and 12, not 5". With nodback:

- **You never copy anything back.** Every decision is saved in the artifact's own database, and Claude reads it with one tool call.
- **Desk or phone, whenever.** Review at your desk next to the code, or open it on the train. All open copies update live.
- **UI changes too.** Rows can carry screenshots, a before/after slider or a live HTML mock you can click through. Good for polish rounds.
- **Buttons that fit the question.** Claude names the buttons after the actual answers (Ship / Hold / Drop, Option A / Option B) and says under each what it will do, instead of stretching "Approve" to mean something else.
- **Discuss when it's almost right.** Tap Discuss, say what's off, and Claude answers in that row's thread or posts a new version you can approve, while you keep reviewing.
- **Finish wakes Claude up.** Pressing Finish sends a comment to Claude. If the session that made the page is still running, it starts working right away.
- **Nothing to host.** No server, port, tunnel or account beyond claude.ai.

## Install

As a plugin, inside Claude Code:

```
/plugin marketplace add t1ll/nodback
/plugin install nodback@nodback
```

Or copy the skill folder by hand:

```bash
git clone https://github.com/t1ll/nodback
cp -r nodback/skills/nodback ~/.claude/skills/
```

Then ask for a page:

```
/nodback the audit findings
```

With no argument it takes the last list in the conversation that needs your decisions. As a plugin the command is `/nodback:nodback` (or `/nodback` if no other command has that name).

Claude won't publish a page you didn't ask for. If it has ten or more items for you and you said you'd review later, it may offer one in a sentence; nothing happens unless you say yes.

## How it works

1. **You type `/nodback`.** Claude turns the list into rows and publishes the artifact. Claude can also suggest it by itself when ten or more items are waiting for you and you said you'd review later. It only asks; nothing is published until you say yes.
2. **You decide.** Tap a button; each one says what Claude will do. Add a comment for a small tweak ("fine, but say 'tasks'"). Tap Discuss when you want an answer or a new version first: if the session that made the page is running, it replies on the page within a minute or two.
3. **You press Finish.** If the Claude session that made the page is still running, it wakes up. If not, tell Claude to check the page.
4. **Claude acts.** It does what each button promised, answers your comments under each row and tells you what's left. Rows still in discussion come back on the same link for another round.

## Requirements

- **Claude Code signed in with your claude.ai account**, in the terminal or the desktop app. [Artifacts](https://code.claude.com/docs/en/artifacts) are off by default in print mode (`claude -p`) and the Agent SDK, and not available with an API key or on Bedrock, Vertex or Foundry. There the skill tells you and falls back to a Markdown checklist.
- **Pages are private** until you share them from the artifact's Share menu. Anyone you give edit access can also decide and comment on it.

## How it compares

| | What you review | Where it runs | How answers get back |
|---|---|---|---|
| **nodback** | Any list Claude makes, one decision per row, incl. screenshots and live mocks | claude.ai artifacts (nothing to host) | Claude reads the artifact's database; Finish wakes the session |
| [Plannotator](https://github.com/backnotprop/plannotator) | Plans, diffs and documents, marked up inline | A local server on your machine (phone via Tailscale or your own tunnel) | Approve / deny with your markup |
| [Agent Inbox](https://github.com/langchain-ai/agent-inbox) | Interrupts in a LangGraph agent | Your own LangGraph deployment | accept / edit / respond / ignore |
| Feedback MCP servers | One question at a time | A pop-up on your machine | A blocking tool call |
| Reviewing in chat | Whatever Claude pasted | The terminal | You type it back |

The idea of an approval inbox is old. nodback removes the setup: one publish gives you a review page built for that task, on any device, with every decision stored.

## Changelog

See [CHANGELOG.md](CHANGELOG.md). 0.2.0 added custom buttons, Discuss and a comment thread per row.

## Contributing

Issues and pull requests are welcome.

- **The page** is `skills/nodback/assets/template.html`: one HTML file with no build step. Keep it flat (no rounded corners or shadows), and test it on a phone and in dark mode.
- **The instructions** are `skills/nodback/SKILL.md`. Keep them short, and explain why a step matters instead of shouting rules.
- **Tests** live in `skills/nodback/evals/`, one folder per case. Run them with `claude plugin eval skills/nodback --allow-tools Write,Edit,Bash --scaffold`. Add a case when you fix a bug.
- To try a change, run `python3 skills/nodback/scripts/fill.py rows.json review.html` and open `review.html` in a browser. Saving to Claude only works once it's published as an artifact.

## License

MIT
