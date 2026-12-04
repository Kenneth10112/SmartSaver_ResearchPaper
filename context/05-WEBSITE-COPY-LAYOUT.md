# 05 — Website Copy and Layout

The web edition is a **reading copy** of the paper. It should feel like a clean academic document, not a product landing page.

Preliminaries and appendices are already handled; the new web edition should mirror only Chapters 1–4 and References unless the user asks for the full compilation.

Latest hosted copy for comparison:

https://kenneth10112.github.io/SmartSaver-Documentation/

## Page shell

Use a single HTML file with:

- Sticky top bar
- Left sidebar table of contents
- Main paper column
- Back-to-top button
- Print stylesheet

Suggested path:

`paper/SmartSaver-Research-Paper.html`

## Layout

### Top bar

- Dark ink background.
- Small brand mark, paper title, and short subtitle.
- Buttons: `Contents`, `Print`, `Top`.
- Do not add marketing navigation or a hero call-to-action.

### Sidebar

- Fixed/sticky on desktop.
- About 288 px wide.
- Scrollable independently.
- TOC hierarchy:
  - Preliminary pages
  - Chapter 1
  - Chapter 2
  - Chapter 3
  - Chapter 4
  - References
  - Appendices
- Active section highlighted with a left border and soft accent background.
- On mobile, collapse into a toggleable drawer.

### Main column

- Centered paper surface with a warm off-white background.
- Maximum readable width around 820–900 px.
- Generous margins; no dense sidebars inside the paper.
- Serif body, sans-serif labels.
- Keep body font around 17 px on screen.

## Visual system

Reuse the existing tokens from `reference/current-paper.html`:

- Ink `#2f2a24`
- Paper `#fffdf8`
- Canvas `#f3ede2`
- Accent `#8a4b32`
- Line `#d8cdbb`
- Serif body, sans UI, mono for code

Do not introduce a new brand palette. The design should remain consistent with the previous edition.

## Content structure

1. **Cover block**
   - Paper title
   - “Research Paper” or “Capstone Research”
   - Authors
   - Adviser
   - Institution
   - Date
   - Short abstract teaser, 2–3 sentences maximum

2. **Preliminary pages**
   - Approval Sheet placeholder
   - Acknowledgment
   - Dedication
   - Abstract
   - List of Figures
   - List of Tables
   - List of Appendices

3. **Chapters**
   - Chapter heading with a horizontal rule
   - Section headings
   - Minor headings
   - Body copy

4. **Tables**
   - Caption above the table
   - Horizontally scrollable wrapper
   - Compact font inside tables
   - No full-page table unless necessary

5. **Figures**
   - Caption below the figure
   - Image full width of the paper column
   - No decorative image borders beyond a thin line

6. **Callouts**
   - Use only for important scope notes or caveats.
   - Keep to 1–3 sentences.
   - Do not turn every paragraph into a card.

## Copy tone

- Academic, direct, and concise.
- No marketing language.
- No “revolutionary,” “seamless,” “cutting-edge,” or “game-changing.”
- Prefer concrete claims: “The local system passed 22 tests,” not “The system performed excellently.”
- Keep paragraphs short; one idea per paragraph.
- Avoid repeating the same limitation in every chapter.

## Navigation behavior

- Smooth scroll to anchors.
- Highlight the active section.
- Keep the sidebar position when navigating.
- Back-to-top appears after scrolling.
- Keyboard-accessible buttons.
- No automatic carousel, animation, or autoplay.

## Print behavior

- Hide top bar, sidebar, and back-to-top.
- Remove background canvas and shadows.
- Use black text on white.
- Avoid page breaks inside tables and figures.
- Show table/figure captions.
- Keep page size A4 or Letter as specified by the template.

## Responsive behavior

- Below 900 px: hide sidebar by default; show a `Contents` button.
- Tables scroll horizontally.
- Figures scale to width.
- Do not reduce body text below 15 px.

## Important

The HTML must be generated from the approved Markdown, not maintained as a separate source of truth. If the Markdown changes, update the HTML and re-check the TOC.
