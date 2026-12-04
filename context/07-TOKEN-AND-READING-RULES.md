# 07 — Token and Reading Rules

The new session should be economical. The reference paper is about 2,300 lines, the figures folder is about 5 MB, and the firmware is over 15,000 lines.

## First pass

Read only:

1. `START-HERE.md`
2. `context/01-PROJECT-CONTEXT.md`
3. `context/02-DECISIONS.md`
4. `context/03-PAPER-STRUCTURE.md`
5. `context/04-STYLE-AND-FORMATTING.md`

That is enough to propose a plan. Do not read the reference paper yet.

## During drafting

- Read only the section of `reference/current-paper.md` that matches the current section.
- Use `grep` to locate a heading, then `read` with `offset`/`limit`.
- Keep each read under about 200 lines unless the user asks for a full audit.
- Do not paste large tool outputs back to the user.
- Summarize source material in 2–5 sentences before drafting.
- Prefer the compact context files over the old paper.
- Do not read all figures. Read an image only when its content is being described or checked.
- Do not read the whole source tree. Use `06-SYSTEM-DETAILS-INDEX.md`.
- Do not run web searches unless a citation or current fact is needed.

## Practical limits

- Full paper: do **not** read in one pass.
- Full `docs/spec/`: do **not** read in one pass.
- Full firmware: do **not** read at all unless a specific function is required.
- Full HTML: read the shell/CSS only when changing layout.
- Spreadsheets: read only the summary sheet or the needed columns.
- PDFs/images: avoid unless the task is visual.

## Conversation discipline

- Ask one focused question at a time.
- Do not produce a full chapter without approval.
- Do not restate the whole context in every response.
- Do not create a change log.
- If the user asks for a small edit, make only that edit.

## Good pattern

1. `grep` for the heading.
2. Read 40–100 lines around it.
3. Draft a short section.
4. Ask for approval.
5. Move on.

## Bad pattern

- Loading the full paper.
- Loading the full HTML.
- Loading multiple spec files “just in case.”
- Reading every figure.
- Reading source code to answer a paper-format question.
