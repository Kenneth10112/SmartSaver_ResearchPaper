# 04 — Style and Formatting

## General

- APA 7th edition.
- Times New Roman 12 pt as the default; follow the official template if it specifies otherwise.
- Double-space the body unless the template says otherwise.
- Use 1-inch margins.
- Use page numbers.
- Use past tense for methods and results; present tense for established facts and the system’s current behavior.
- Avoid first-person plural where the template prefers impersonal prose, but keep “the researchers” where needed.

## Headings

Follow the template hierarchy exactly:

- Chapter heading
- Section heading
- Subsection heading
- Minor heading

Do not invent a new level just to shorten a heading. If a heading is unnecessary, cut it.

## Tables and figures

- Number tables and figures by chapter: Table 2.1, Figure 2.1.
- Put the caption above tables and below figures, following the template.
- Refer to every table/figure in the text before it appears.
- Do not include a figure that is never discussed.
- Keep captions short: what it shows, not why it matters.
- Use “___” page placeholders in the Lists until final pagination.

## Scale wording

Use exactly:

| Value | Label |
|---:|---|
| 4 | Strongly Agree |
| 3 | Agree |
| 2 | Disagree |
| 1 | Strongly Disagree |

Do not use “Highly Acceptable,” “Acceptable,” “Moderately Acceptable,” or “Not Acceptable” as scale labels. Generic prose may say “acceptable” as an ordinary adjective, but not as the scale interpretation.

## ISO/IEC 25010:2023 labels

Use exactly:

1. Functional Suitability
2. Performance Efficiency
3. Compatibility
4. Interaction Capability
5. Reliability
6. Security
7. Maintainability
8. Flexibility

Safety is excluded. Do not reintroduce Usability or Portability as top-level ISO characteristics.

## Terminology

- **Hub** — the ESP32 controller.
- **Wireless Module** — an ESP32-C3 node with one capability.
- **Part** — a logical sensor or actuator, wired or wireless.
- **Occupant** — a household user.
- **Non-household adult** — a first-time user outside the test home.
- **IT professional** — an expert evaluator.
- **History Server** — designed reporting service; not deployed.
- **Unnecessary ON-time** — actuator ON-time after the need has passed.
- **Indirect energy estimate** — avoided runtime × declared wattage; not metered.

## Numbers and statistics

- Report means to two decimals: 3.27, 3.59.
- Report percentages to two decimals: 99.34%.
- Report t to two decimals: t = 55.27.
- Report p as p < .001 when below .001.
- Report r to three decimals: r = .664.
- Use “s” for seconds, “Wh” for watt-hours, “kWh” for kilowatt-hours.
- Do not report more precision than the instrument supports.

## Claims to avoid

- “The system saves X kWh” unless metered.
- “The system is more secure than Home Assistant.”
- “The system replaces Home Assistant.”
- “The system requires no setup.”
- “The results prove household-wide savings.”
- “The History Server shows…” unless explicitly labeled as designed/not deployed.

## HTML edition

The web edition is a reading copy, not a separate paper. It must match the approved Markdown. See `05-WEBSITE-COPY-LAYOUT.md`.

## Reference files

- `reference/current-paper.md` — wording and content source.
- `reference/current-paper.html` — layout reference, not content authority.
- `reference/templates/` — official Word templates.
