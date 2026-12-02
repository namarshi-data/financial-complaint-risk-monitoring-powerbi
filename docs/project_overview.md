# Project Overview

## Project Name

**Financial Complaint Analytics & Risk Monitoring**

---

## Objective

A seven-page Power BI report that helps financial services teams monitor complaint volume, response timeliness, company concentration, review-priority indicators, category drivers and data-quality controls.

---

## Business Context

Complaint monitoring is important in financial services because it connects customer experience, operational performance, compliance readiness, and risk management.

A finance, risk, or operations team needs to understand:

- Where complaint volume is concentrated
- Whether responses are handled on time
- Which companies or categories show elevated risk indicators
- Which recurring issues require review
- Whether reporting assumptions and data quality controls are transparent

This dashboard simulates how a financial services analytics team could monitor complaint operations and surface areas requiring management attention.

---

## Dataset Summary

| Area | Value |
|---|---:|
| Complaint Records | 996 |
| Unique Complaints | 996 |
| Companies | 245 |
| Source Category Labels | 11 |
| Standardized Categories | 10 |
| Timely Response Rate | 97.9% |
| Late Response Rate | 2.1% |
| High-Risk Complaint Rate | 26.8% |
| Missing State Rate | 0.7% |
| Web Submission Rate | 100.0% |
| Date Coverage | Mar 2015 – Sep 2021 |

---

## Business Questions Answered

This dashboard answers the following business questions:

1. What is the total complaint volume and how does it trend over time?
2. Which complaint categories drive the highest volume?
3. Which companies have the highest complaint concentration?
4. Are complaint responses being handled within expected timeliness standards?
5. Which companies show higher late-response or operational risk indicators?
6. Which complaint issues appear most frequently?
7. Which categories or companies require deeper investigation?
8. Are data quality assumptions transparent enough for finance reporting?
9. How can AI visuals support directional risk-driver exploration?

---

## Dashboard Pages

The Power BI report includes seven analytical pages:

| Page | Purpose |
|---|---|
| Executive Overview | High-level complaint volume, timeliness, company concentration, and portfolio insight |
| Risk & Timeliness Monitoring | Late response tracking, timeliness target monitoring, and company-level risk ranking |
| Company Benchmarking | Company comparison, top company concentration, and category heatmap analysis |
| Company Detail Drill-through | Company-specific investigation page with trend, category, issue, and response outcome analysis |
| Category & Issue Deep Dive | Locates contributing categories and issues using volume, issue concentration, narrative length and a decomposition tree (associations, not proven causes) |
| Data Quality & Governance | Data completeness checks, validation notes, assumptions, and governance controls |
| AI Insights: Risk Drivers | Power BI Key Influencers analysis for high-risk complaint indicators |

---

## Key Metrics

| Metric | Purpose |
|---|---|
| Complaint Count | Measures total complaint volume |
| Timely Response Rate | Tracks response performance |
| Late Response Rate | Identifies response delay exposure |
| High-Risk Complaint Rate | Measures complaints flagged by operational risk rules |
| Complex Narrative Rate | Measures complaint narrative complexity |
| Top 10 Company Concentration Rate | Measures concentration risk across companies |
| Operational Risk Score | Late response rate × 50 + complaint share × 35 + complex narrative rate × 15 |

---

## High-Risk Definition

A complaint is classified as high risk if it meets at least one of the following conditions:

- The company response was late
- The complaint narrative contains at least 300 words

This business-rule definition is used for KPI reporting, risk monitoring, company prioritization, and the AI Insights page.

The high-risk flag is not a regulatory classification. It is an analytical indicator used to prioritize review.

---

## Tools and Skills Demonstrated

This project demonstrates:

- Power BI report design
- Power Query data transformation
- Star-schema data modelling
- DAX KPI development
- Time-series analysis
- Risk scoring logic
- Drill-through report design
- Decomposition tree analysis
- Power BI Key Influencers visual
- Data quality documentation
- Governance and assumptions documentation
- Python validation of source data and QA tables
