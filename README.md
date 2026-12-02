# Studio board

Cleddau Studios' kanban board, for every project. Each project is one Markdown file in `boards/`, readable on GitHub and easy to edit by hand or by Claude in any repo's session.

## Board format

```markdown
# Project name
Free text lines under the title (repo, branch, current version).

## Next
- Card title #tag — optional note
## Doing
## Backlog
## Done
```

- Columns are exactly `Next`, `Doing`, `Backlog`, `Done` (any order in the file; shown in that order).
- A card is one line: `- Title`, then any `#tags`, then ` — note` (an em dash or a spaced hyphen).
- Tags with their own colour: `#blocker` (must be done before release), `#polish`, `#tech`, `#audio`, `#art`, `#later`, `#release`. Any other tag shows in grey.
- To move a card, move its line to another column. New project: add `boards/<id>.md`.

## Build the page

```bash
python tools/build.py          # dist/index.html: one self-contained page with every board, a tab per project
python tools/build.py --check  # parse only; fails on a malformed board
```

The page is read-only: the Markdown files are the source of truth. Claude publishes `dist/index.html` as an artifact after each change.

## Working rules (for Claude sessions in any project repo)

- When work starts on a card, move it to `Doing`; when it ships, move it to `Done` with the version in the note.
- New work found along the way goes in `Backlog` with a tag.
- Run `python tools/build.py --check`, commit, push, and republish the page.
