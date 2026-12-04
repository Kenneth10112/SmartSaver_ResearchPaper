# 03 — Paper Structure and Page Reduction

## Rebuild scope

Only Chapters 1–4 and References are in scope. The preliminaries and Appendices A–Q are already taken care of; do not rebuild or discuss them unless the user reopens them.

Use the current hosted copy for comparison:

https://kenneth10112.github.io/SmartSaver-Documentation/

## Template order

Use the CAPSTONE template in `reference/templates/`.

### Preliminary pages — already handled

Do not rebuild these. They are listed only for context.

- Approval Sheet
- Acknowledgment
- Dedication
- Abstract
- Table of Contents
- List of Figures
- List of Tables
- List of Appendices

### Chapter 1 — Project Rationale

- Introduction
- Review of Related Literature and Studies
  - Related Literature
  - Related Studies
- Statement of the Problem
  - General Problem
  - Specific Problems
- Objectives of the Study
  - General Objective
  - Specific Objectives
- Scope and Delimitation
- Significance of the Study
- Theoretical Framework
- Conceptual Framework
- Hypothesis of the Study
- Definition of Terms
  - Conceptual Definitions
  - Operational Definitions

### Chapter 2 — System Development and Methodology

- Research Design
- Research Subjects
- Research Instruments
- Data Gathering Procedure
- Data Analysis and Statistical Treatment
- Ethical Considerations
- System Development Methodology
- Requirements Specifications and Analysis
- Logical Specifications
- Physical Specifications
- System Design
- System Implementation
- Tools and Technologies Used
- Schedule Timeline
- Responsibilities
- Implementation Plan
- Verification, Validation, and Testing

### Chapter 3 — Results, Discussion, and Interpretation of Data

- Overview of the Chapter
- System Testing Results
  - Functional Testing
  - Non-Functional Testing
  - Runtime and Timing Results
- System Evaluation Results
  - Profile of User Participants
  - Evaluation Criteria
  - Scale and Verbal Interpretation
  - Results and Discussion
  - Comparison with Related Systems
  - Hypothesis Testing
- Discussion

### Chapter 4 — Conclusion and Recommendations

- Summary of the Study
- Summary of Findings
- Conclusion
- Recommendations
- Future Work and Direction for Future Research

### References

### Appendices A–Q — already handled

Do not rebuild these. See `09-APPENDICES.md` only for reference if the user reopens them.

## Required core visuals

The new paper should keep only visuals that carry evidence or explain the design. Candidate set:

1. Conceptual framework
2. Data gathering procedure
3. DFD Level 0
4. Logical data flow Level 1
5. Physical architecture
6. Hub power schematic
7. Hub sensor schematic
8. Wireless relay schematic
9. Wireless motion schematic
10. ERD
11. Selected dashboard screenshots
12. Gantt chart
13. Verification and validation flow
14. Serial-monitor or test evidence
15. Bench photo
16. System-test dashboard
17. Functional test summary
18. Runtime comparison
19. TAM construct means
20. ISO characteristic means

Do not keep a figure just because the old paper had it. If two figures tell the same story, keep one.

## Required core tables

- Functional requirements
- Non-functional requirements
- Data entities
- GPIO assignments
- Requirements-to-test traceability
- Respondent distribution
- Evaluation scale
- TAM construct results
- TAM item-level counts
- ISO characteristic results
- ISO item-level counts
- Comparison matrix
- Chapter 4 at-a-glance tables (User Acceptance, Software Quality, Runtime/Energy)

## Page reduction strategy

The target page count is not yet confirmed. Ask the user first.

Default cuts, in order:

1. Remove repeated explanations of the same rule/override/pairing flow.
2. Condense the literature review to argument + source, not long summaries.
3. Move step-by-step procedures and full forms to appendices.
4. Replace long prose with compact tables where the table is clearer.
5. Keep one screenshot per interface pattern, not every page.
6. Shorten Chapter 4 so it summarizes rather than repeats Chapter 3.
7. Remove generic definitions that are not used in the analysis.
8. Keep caveats short and factual.

Do not cut:

- The problem and objectives
- The scope boundary
- The system architecture and testing evidence
- The limitations
- The ISO/TAM method and results
- The indirect-energy caveat

## Micro-decision protocol

Before each section:

1. State the section’s purpose in one sentence.
2. State what will be kept, cut, or added.
3. Show the proposed table/figure list.
4. Wait for approval.
5. Draft only that section.
