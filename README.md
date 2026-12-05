# Financial Complaint Analytics & Risk Monitoring

**A seven-page Power BI report for investigating complaint concentration, response timeliness and cases that need closer review, covering 996 complaints across 245 financial companies.**

![Power BI](https://img.shields.io/badge/Power%20BI-Report-F2C811?logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-KPI%20Measures-2563EB)
![Power Query](https://img.shields.io/badge/Power%20Query-Data%20Preparation-0F766E)
![Data](https://img.shields.io/badge/Data-Public%20complaint%20sample-lightgrey)

[View the seven-page PDF](reports/financial_complaint_analytics_dashboard.pdf) · [One-page case study](docs/case_study.pdf) · [KPI definitions](docs/dax_measure_library.md) · [Data-quality controls](docs/data_quality_governance.md) · [Report tests](docs/report_test_cases.md)

![Executive Overview](screenshots/page_01_executive_overview.png)

---

## At a glance

| | |
|---|---|
| **Business problem** | Complaint teams need to see where volume concentrates, which responses run late and which cases warrant a closer look. |
| **What I built** | The Power Query preparation, a star-schema model, DAX measures and seven report pages, with Python validation, 12 report tests and documented reporting assumptions. |
| **Data** | 996 complaints from 245 companies, March 2015 to September 2021, using the fields of the U.S. CFPB Consumer Complaint Database. U.S. data, used to show complaint analytics that carry over to Canadian financial services. |
| **Quick review** | The [PDF export](reports/financial_complaint_analytics_dashboard.pdf) shows all seven pages, no Power BI needed. |

---

## What the analysis shows

| Finding | What it means |
|---|---|
| The top 10 companies account for **55.1%** of complaints, and the three credit bureaus alone for **34.8%** (Equifax 11.8%, Experian 11.6%, TransUnion 11.3%). | Volume is concentrated. Without customer or account counts, though, this doesn't show worse service: the bureaus serve very large consumer populations. |
| Only **0.7%** of credit reporting complaints were answered late, a third of the **2.1%** average. | The highest-volume category is not where timeliness breaks down. |
| Debt collection and mortgages are **26%** of complaints but **12 of the 21** late responses (57%). Mortgages run late most often, at **5.5%**. | This is the focused place to start a timeliness review. |
| **254 of the 267** "high-risk" complaints (95%) are flagged for a 300+ word narrative; **21** for a late response. | The flag mostly measures likely review effort, not lateness. |
| **75%** of complaints were received in 2019. | Comparisons across years rest on small numbers outside 2019. |

**Recommendation:** review late responses separately from long narratives, starting with debt collection and mortgages. That keeps a measurable timeliness problem from being hidden inside a word-count proxy. The reasoning, from data checks to limitations, is in the [one-page case study](docs/case_study.pdf).

---

## Business questions and report pages

| Page | Question it answers |
|---|---|
| 1. Executive Overview | Where is complaint volume concentrated, and what is the overall response picture? |
| 2. Risk & Timeliness Monitoring | Which companies or complaint groups warrant closer review for lateness or other indicators? |
| 3. Company Benchmarking | How do companies compare by volume, category mix and concentration? |
| 4. Company Detail (drill-through) | What categories, issues and outcomes sit behind one company's complaints? |
| 5. Category & Issue Deep Dive | Which issues drive each category, and where are long narratives concentrated? |
| 6. Data Quality & Governance | Which gaps and assumptions affect how the numbers should be read? |
| 7. AI Insights: Risk Drivers | Which attributes are associated with the high-risk flag? |

The decomposition tree helps locate contributing categories and issues; it doesn't prove root causes. Key Influencers results are associations, not causes.

<details>
<summary><b>Screenshots of pages 2–7</b></summary>

### Risk & Timeliness Monitoring
![Risk and Timeliness](screenshots/page_02_risk_timeliness_monitoring.png)

### Company Benchmarking
![Company Benchmarking](screenshots/page_03_company_benchmarking.png)

### Company Detail Drill-through
![Company Detail](screenshots/page_04_company_detail_drillthrough.png)

### Category & Issue Deep Dive
![Category Deep Dive](screenshots/page_05_category_issue_deep_dive.png)

### Data Quality & Governance
![Data Quality](screenshots/page_06_data_quality_governance.png)

### AI Insights: Risk Drivers
![AI Insights](screenshots/page_07_ai_insights_high_risk_drivers.png)

</details>

---

## KPI definitions

| KPI | Definition | Value |
|---|---|---:|
| Complaint count | Distinct count of Complaint ID | 996 |
| Timely response rate | Timely responses / total complaints | 97.9% |
| Late response rate | Late responses / total complaints | 2.1% |
| Top 10 company concentration | Complaints from the top 10 companies / total | 55.1% |
| Complex narrative rate | Narratives of 300+ words / total | 25.5% |
| High-risk flag | Late response **or** a 300+ word narrative | 26.8% |
| Operational risk score | Company score: late-response rate * 50 + complaint share * 35 + complex-narrative rate * 15 | Per company: 0-65 |

Company scores range from 0 to 65; the highest belong to companies with a single complaint, so read the score alongside complaint volume.

The high-risk flag and operational risk score are project-defined measures for prioritizing review. Neither is a regulatory classification, a validated severity score or an automated decision. Details: [DAX measure library](docs/dax_measure_library.md) and [risk-scoring logic](docs/risk_scoring_logic.md).

---

## Data model and quality controls

```mermaid
erDiagram
    Dim_Date ||--o{ Fact_Complaints : dates
    Dim_Company ||--o{ Fact_Complaints : receives
    Dim_Category ||--o{ Fact_Complaints : classifies
    Dim_State ||--o{ Fact_Complaints : locates
    Dim_Response ||--o{ Fact_Complaints : resolves
    Dim_Channel ||--o{ Fact_Complaints : submits
```

| Quality area | Result or treatment |
|---|---|
| Record uniqueness | 996 records, 996 unique Complaint IDs |
| Category consistency | 11 source category labels standardized to 10 reporting categories |
| Missing geography | 0.7% missing state, kept as `Unknown` so the gap stays visible |
| Channel coverage | 100% web submissions, so channel comparisons aren't possible |
| Aggregate reconciliation | QA summary counts checked against the fact table |
| Date coverage | March 2015 to September 2021, 75% in 2019 |

---

## Report testing

[`scripts/report_expected_values.py`](scripts/report_expected_values.py) recalculates every expected value straight from the source CSVs, so the tests don't rely on the report's own numbers.

| | |
|---|---|
| **Test cases** | 12, covering totals, the monthly trend, timeliness, the high-risk flag, blank values, slicers, drill-through, the QA tables and refresh from a fresh clone |
| **Defects found and fixed** | 4: the trend chart counted companies instead of complaints; file paths only worked on my computer; the date axis skipped months with no complaints; a top-10 KPI sat beside a top-5 chart |
| **Last run** | All 12 passed, 2026-12-03 |
| **Details** | [Test cases and defect log](docs/report_test_cases.md) |

---

## Technical skills

| Area | Evidence |
|---|---|
| Power BI | Seven-page report with drill-through, decomposition tree and Key Influencers |
| Power Query | Cleaning, category standardization, missing-value handling, table preparation |
| DAX | Rates, rankings, concentration, rule-based flag and weighted score |
| Data modelling | One complaint-level fact table with six dimensions |
| SQL | MySQL view layer for reporting logic and validation ([`sql/create_views.sql`](sql/create_views.sql)) |
| Python | Data validation, profiling and report-test scripts |

---

## Review the project

1. [Case study](docs/case_study.pdf): business question, data checks, analysis, finding, recommendation and limitations on one page
2. [PDF report](reports/financial_complaint_analytics_dashboard.pdf): all seven pages
3. [DAX measure library](docs/dax_measure_library.md): KPI calculations
4. [Risk-scoring logic](docs/risk_scoring_logic.md): flag definitions and assumptions
5. [Data-quality documentation](docs/data_quality_governance.md): controls and limitations
6. [Power Query transformations](docs/power_query_transformations.md): the preparation steps, copied from the report
7. [Report test cases](docs/report_test_cases.md): report totals, filters, drill-through and refresh checked against the source data

## Open locally

**Power BI report**
1. Open `powerbi/financial_complaint_analytics.pbix` in Power BI Desktop.
2. Go to **Transform data → Edit parameters** and set `DataFolder` to your local `data\raw\` folder, ending with a backslash.
3. Refresh the tables. More detail in the [deployment guide](docs/deployment_guide.md).

**Data validation**

```bash
pip install -r requirements.txt
python scripts/validate_data.py
python scripts/generate_data_profile.py
python scripts/report_expected_values.py
```

Checks and expected outputs: [validation guide](docs/data_validation_guide.md). The last script prints the expected value for each [report test](docs/report_test_cases.md).

---

## Limitations

- Results describe this 996-complaint sample. Company rankings aren't adjusted for customer base, market share or transaction volume.
- Rates for companies with one or two complaints swing between 0% and 100%: 10 of the 16 companies in the High risk band have a single complaint. Read the risk score alongside complaint volume.
- The data is U.S. complaint data and shouldn't be read as Canadian customer complaints.
- Uneven date coverage limits conclusions about long-term trends.
- Narrative length is a proxy for review effort. It doesn't measure financial, legal or regulatory severity.
- Timeliness and narrative length define the high-risk flag, so Key Influencers will naturally surface them. They shouldn't be presented as independently discovered risk drivers.

---

## About the author

**Namarshi Palit**, Data Analyst in Toronto, focused on financial reporting, BI, data quality and reconciliation.

[GitHub](https://github.com/namarshi-data) · [LinkedIn](https://www.linkedin.com/in/namarshi-palit-1a9534186) · [Email](mailto:namarshi.palit.official@gmail.com)
