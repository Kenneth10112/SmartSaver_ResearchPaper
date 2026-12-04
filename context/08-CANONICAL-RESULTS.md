# 08 — Canonical Results

These are the numbers to keep consistent unless the user explicitly changes the data.

## Data status

The TAM, ISO, and runtime datasets are **simulated/draft** workbooks for structure review. Do not describe them as real participant evidence. If the user supplies real data, recompute every mean, test, chart, and table.

Reference data:

- `reference/data/TAM_Responses_26_DRAFT.xlsx`
- `reference/data/IT_Evaluation_36_Responses_5_DRAFT.xlsx`
- `reference/data/RUNTIME_SIMULATION.csv`

## TAM

26 user participants: 6 household, 20 non-household.

| Construct | Overall mean | SD | Household | Non-household | Interpretation |
|---|---:|---:|---:|---:|---|
| Feature prioritisation | 3.34 | 0.32 | 3.57 | 3.27 | Strongly Agree |
| Perceived Usefulness | 3.29 | 0.31 | 3.56 | 3.21 | Strongly Agree |
| Perceived Ease of Use | 3.13 | 0.25 | 3.44 | 3.04 | Agree |
| Attitude and intention | 3.36 | 0.41 | 3.67 | 3.26 | Strongly Agree |
| Overall TAM | 3.27 | 0.28 | 3.55 | 3.19 | Strongly Agree |

- PEOU–PU correlation: **r = .664**
- Cronbach’s alpha: **.91**
- Item count: **26** (7 feature prioritisation, 7 PU, 8 PEOU, 4 attitude/intention)

## ISO/IEC 25010:2023

Five IT professional evaluators; 36 items; eight characteristics; Safety excluded.

| Characteristic | Mean |
|---|---:|
| Functional Suitability | 3.60 |
| Performance Efficiency | 3.50 |
| Compatibility | 3.80 |
| Interaction Capability | 3.66 |
| Reliability | 3.44 |
| Security | 3.60 |
| Maintainability | 3.55 |
| Flexibility | 3.60 |
| **Overall 36-item average** | **3.59** |
| **Overall rating** | **3.60** |

- Strongest: Compatibility, 3.80
- Lowest: Reliability, 3.44
- Security: 3.60, limited by unencrypted ESP-NOW and the undeployed server
- Recommendation summary: 2 “without reservation,” 3 “with improvements”

## Runtime

20 paired trials.

| Measure | Manual | Automatic |
|---|---:|---:|
| Mean unnecessary ON-time | 544.00 s | 3.59 s |
| Mean difference | — | 540.41 s |
| Reduction | — | 99.34% |
| Paired test | — | t = 55.27, p < .001 |
| Estimated avoided energy at 60 W | — | 9.01 Wh / 0.00901 kWh |

The earlier automatic mean of 0.97 s was replaced because a rule plus sensor evaluation realistically takes about 2–4 s. The revised automatic range is 3.32–3.92 s, SD 0.17 s.

## Functional testing

- 22 local functional tests passed
- 0 local failures
- 2 server-dependent tests not executed
- History Server path excluded from operational results

## Golden wording

Use:

- “The automatic condition reduced mean unnecessary ON-time by 540.41 s, or 99.34%.”
- “The paired t-test was significant, t = 55.27, p < .001.”
- “The avoided-energy value is an indirect estimate, not a metered reading.”
- “Compatibility was the strongest ISO characteristic at 3.80; reliability was the lowest at 3.44.”
- “All eight characteristics fell within the Strongly Agree range.”

Do not use:

- “The system saved 9.01 Wh” without “estimated.”
- “Reliability was strongest at 3.87.” That is an old value.
- “Highly Acceptable.”
- “Security was the weakest characteristic” as a blanket claim; reliability is lower.
