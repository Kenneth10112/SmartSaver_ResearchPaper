# 02 — Decisions Already Made

These are settled unless the user explicitly reopens them.

| # | Decision | Reason / note |
|---:|---|---|
| 1 | Use **ISO/IEC 25010:2023**, not the 2011 model | Professor required the 2023 core characteristics. |
| 2 | Use eight characteristics: Functional Suitability, Performance Efficiency, Compatibility, Interaction Capability, Reliability, Security, Maintainability, Flexibility | Safety is intentionally excluded. |
| 3 | Use **36 ISO items**, filtered from the 46-item draft | Removed server-dependent items; kept local-system items. |
| 4 | Use **26 TAM items**: 7 feature prioritisation, 7 PU, 8 PEOU, 4 attitude/intention | Corrects an earlier mistaken 29-item description. |
| 5 | Use one four-point scale everywhere: **Strongly Agree / Agree / Disagree / Strongly Disagree** | Replaces all “Highly Acceptable” wording. |
| 6 | Do not use “usability” or “portability” as ISO characteristic labels | Use Interaction Capability and Flexibility. Generic prose may still say “ease of use.” |
| 7 | Treat the History Server as designed, not deployed | No live server evaluation, savings, or analytics. |
| 8 | Do not claim metered energy savings | Only indirect avoided-energy estimate from runtime × declared wattage. |
| 9 | Do not claim SmartSaver is superior to Home Assistant | Home Assistant is broader and more mature; SmartSaver’s advantage is packaging, cost, and constrained simplicity. |
| 10 | Do not claim “no setup” | SmartSaver still requires Wi-Fi, login, pairing, part enablement, and rules. |
| 11 | Appendices A–Q remain the target set | Rebuild each document; do not use the reference group’s seven names. |
| 12 | Appendix A has two letters: A1 non-IT and A2 IT expert | Correct authors are Amboya, Carillo, and Perez. |
| 13 | Appendix M is a note, not source code | “Not practical to print 15k+ lines of source code.” |
| 14 | No change-tracking file in the new folder | User explicitly said not to transfer the old tracking. |
| 15 | Build the new paper from scratch in `paper/` | Mostly same content, but with additions and word/page reduction. |
| 16 | The user approves all micro decisions | Ask before changes to headings, tables, figures, cuts, and wording. |
| 17 | Keep the website as a single-page HTML edition with a fixed sidebar and anchored sections | Do not turn it into a marketing site. |
| 18 | Use synthetic-data caution internally | TAM, ISO, and runtime data are simulated drafts; do not present them as real empirical evidence. |

## Appendices status

- A1 and A2 letters: created with the correct three researchers.
- A–Q: rebuild one at a time; several drafts exist in the old paper.
- E ethical clearance and F signed language-editing certificate cannot be fabricated.
- Q CVs need personal details.

## What was discarded

- The earlier combined appendices DOCX used the reference group’s seven names. It is superseded.
- The old change timeline is not part of the new folder.
- The old paper is reference content only, not the new final file.
