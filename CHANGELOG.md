# Changelog

## 0.2.0 (2026-12-17)

Buttons fit the question, and rows that need a conversation get one.

### Added

- **Custom buttons.** Claude names the buttons for the task (Keep / Merge / Close, Ship / Hold / Drop) through `actions` in `rows.json`, for the whole page or for one row. Each button has a hint saying what Claude will do when you pick it, shown under the buttons. The default stays Approve and Skip.
- **Discuss.** Every row has a Discuss button for "almost right". Say what's off and Claude answers in the row's thread or posts a new version (marked v2) for you to decide on, while you keep reviewing.
- **A comment thread per row** replaces the single note. Comments are saved as you type and sent with ⌘↵. Claude's replies show up live with a "new reply" counter.
- **Filter tabs** for Discuss and for each button, and the `d` (discuss) and `c` (comment) keys. `1`–`9` pick buttons.
- **Finish** posts any unsent comments, wakes Claude with a one-line summary and saves the counts in `meta/status`.
- `fill.py` checks `actions`: 1 to 6 buttons, unique ids, a label and a valid tone, no button called `discuss`. It warns when a button has no hint or a page has more than four.
- Evals for custom buttons and for answering a Discuss wake. The apply-returned-decisions eval now covers threads and revisions.

### Changed

- **The Change button is gone.** For a small tweak, approve and add a comment. To see it again first, use Discuss.
- A decision now stores the button's id and label and the row version it was made on. Comments are stored in `messages/<row>~<id>` and new versions in `revisions/<row>`.
- Row ids can no longer contain `~` (it separates message ids) and are at most 48 characters.
- New demo GIF in the README showing custom buttons and a Discuss round.

### Compatibility

- Notes and replies from 0.1.0 pages still show in the row's thread.

## 0.1.0 (2026-12-01)

First release, renamed from tapback and then rowcall to nodback.

- A review page published as a claude.ai artifact, with Approve / Change / Skip and a note per row, on desktop and phone.
- Rows can show screenshots, a before/after slider or a live HTML mock.
- Finish wakes the Claude session that made the page. Claude reads the decisions back from the artifact's database and replies under each row.
- Claude publishes only on `/nodback` or when you ask for a page, and otherwise offers it in one sentence.
- `fill.py` to validate rows and fill the template, plus evals.
