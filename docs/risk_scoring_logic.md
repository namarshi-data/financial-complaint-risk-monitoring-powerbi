# Risk Scoring Logic

## High-Risk Complaint Definition

A complaint is classified as high risk if it meets at least one of the following conditions:

- The company response was late
- The complaint narrative contains at least 300 words

This definition is used for KPI reporting, company prioritization, risk monitoring, and the AI Insights page.

## Business Rationale

| Risk Driver | Rationale |
|---|---|
| Late response | Indicates potential service, operational, or process failure |
| Complex narrative | Longer narratives may require more analyst time and may contain more detailed complaint issues |

## Important Interpretation Note

The high-risk flag is an analytical indicator. It is not a regulatory risk classification, legal severity rating, or automated decisioning label.

## Operational Risk Score

The company-level operational risk score, as calculated in the report's `[Operational Risk Score]` measure:

```text
Operational Risk Score = late response rate × 50
                       + complaint volume share × 35
                       + complex narrative rate × 15
```

| Component | Weight | Why |
|---|---:|---|
| Late response rate | 50 | Lateness is the only component that measures a service failure directly |
| Complaint volume share | 35 | Share of the complaints currently in view (`ALLSELECTED` companies) |
| Complex narrative rate | 15 | A proxy for review effort, so it carries the least weight |

Each rate runs from 0 to 1, so the score runs from 0 to 100.

## Composite Risk Band

| Band | Rule |
|---|---|
| High | Late response rate of 10% or more, or a score of 35 or more |
| Medium | Late response rate of 3% or more, or a score of 15 or more |
| Low | Everything else |

In practice the band is driven by the late response rate. No company reaches a score of 35 without a late-response rate of 10% or more, so the score threshold never decides a High band on its own.

## Small-volume caution

Rates for companies with one or two complaints swing between 0% and 100%. A company with a single late complaint scores 50 or more and is banded High, and a single 300+ word narrative is enough for Medium. In the current data, 10 of the 16 High companies and 49 of the 53 Medium companies have only one complaint. Read the score alongside complaint volume, and set a minimum volume before ranking companies.

## Recommended Use

The high-risk flag and operational risk score should be used to:

- prioritize companies for operational review
- identify categories requiring deeper analysis
- monitor late response trends
- support drill-through investigation
- guide management discussion

They should not be used to:

- make automated regulatory conclusions
- classify legal severity
- make customer-level decisions
- replace analyst judgment
