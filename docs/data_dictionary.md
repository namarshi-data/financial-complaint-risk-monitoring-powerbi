# Data Dictionary

This document describes the source data, processed fields, model-ready tables, and validation tables used in the Financial Complaint Analytics Power BI project.

The report uses one complaint-level fact table with dimension tables for date, company, category, state, response outcome and submission channel.

---

## 1. Source Table: `fact_complaints.csv`

`fact_complaints.csv` is the primary complaint-level dataset used to build the Power BI model.

| Field | Recommended Power BI Type | Description |
|---|---|---|
| Complaint ID | Whole number | Unique complaint transaction identifier. Used as the primary complaint-level key. |
| Date received | Date | Date the complaint was received. Used for monthly trends, date filtering, and reporting period analysis. |
| month | Text / Date helper | Complaint month in `YYYY-MM` format. Used as a source helper for monthly reporting. |
| Product | Text | Original product or complaint category description from the source data. |
| label_clean | Text | Cleaned complaint category key used for consistent category grouping. |
| Issue | Text | Detailed complaint issue reported by the consumer. Used for issue-level analysis. |
| Company | Text | Company associated with the complaint. Used for benchmarking, drill-through, and concentration analysis. |
| State | Text | State code associated with the complaint. Missing values are handled as `Unknown`. |
| Submitted via | Text | Complaint submission channel. In this dataset, submission channel is 100% Web. |
| Company response to consumer | Text | Company response or resolution outcome. Used to analyze response outcome mix. |
| Timely response? | Text | Source Yes/No field indicating whether the company response was timely. |
| narrative_word_count | Whole number | Word count of the complaint narrative. Used as a proxy for complaint complexity. |

---

## 2. Fields added in Power Query

Source columns are renamed on load (`Complaint ID` becomes `ComplaintID`, `Date received` becomes `DateReceived`, `Company response to consumer` becomes `CompanyResponse`, `Timely response?` becomes `TimelyResponse`, `narrative_word_count` becomes `NarrativeWordCount`, `label_clean` becomes `CategoryKey`). These fields are then added:

| Field | Type | Description |
|---|---|---|
| MonthStart | Date | First day of the complaint month. |
| CategoryKeyClean | Text | Trimmed, lower-case category key, with `money_transfers` merged into `money_transfer` (11 source labels become 10 reporting categories). |
| CategoryDisplay | Text | Readable category label used in slicers, for example "Debt Collection". |
| IsTimely | Whole number | `1` if the response was timely, otherwise `0`. |
| IsLate | Whole number | `1` if the response was late, otherwise `0`. |
| StateClean | Text | State code, with blanks replaced by `Unknown`. |

## 3. DAX calculated columns

| Field | Type | Description |
|---|---|---|
| HighRiskFlag | Whole number | `1` if the response was late (`IsTimely = 0`) or the narrative has 300 or more words, otherwise `0`. |
| High Risk Status | Text | `High Risk` or `Not High Risk`; the target field for the Key Influencers visual. |
| Narrative Complexity Band | Text | `Low` (under 100 words), `Moderate` (100–299), `Complex` (300–499) or `Very Complex` (500 or more). |

```DAX
HighRiskFlag =
VAR LateRisk =
    Fact_Complaints[IsTimely] = 0
VAR ComplexNarrativeRisk =
    Fact_Complaints[NarrativeWordCount] >= 300
RETURN
    IF (
        LateRisk || ComplexNarrativeRisk,
        1,
        0
    )
```

```DAX
Narrative Complexity Band =
SWITCH (
    TRUE (),
    Fact_Complaints[NarrativeWordCount] >= 500, "Very Complex",
    Fact_Complaints[NarrativeWordCount] >= 300, "Complex",
    Fact_Complaints[NarrativeWordCount] >= 100, "Moderate",
    "Low"
)
```

The high-risk flag is a project-defined review indicator, not a regulatory classification. 254 of the 267 flagged complaints are flagged for narrative length and 21 for a late response.

---

## 4. Power BI model tables

The model is a star schema: one complaint-level fact table and six dimensions, all related many-to-one with single-direction filtering.

| Table | Built from | Key | Relationship |
|---|---|---|---|
| `Fact_Complaints` | `fact_complaints.csv` | `ComplaintID` | One row per complaint |
| `Dim_Date` | DAX `CALENDAR` over the complaint date range | `Date` | `Fact_Complaints[DateReceived]` |
| `Dim_Company` | Distinct companies from the fact table | `Company` | `Fact_Complaints[Company]` |
| `Dim_Category` | Distinct category keys from the fact table | `CategoryKey` | `Fact_Complaints[CategoryKeyClean]` |
| `Dim_State` | Distinct cleaned states from the fact table | `State` | `Fact_Complaints[StateClean]` |
| `Dim_Response` | Distinct response outcomes from the fact table | `Response Outcome` | `Fact_Complaints[CompanyResponse]` |
| `Dim_Channel` | Distinct submission channels from the fact table | `SubmittedVia` | `Fact_Complaints[SubmittedVia]` |

### `Dim_Date` columns

| Field | Description |
|---|---|
| Date | Calendar date |
| Year | Calendar year |
| Quarter | Quarter label, for example `Q3` |
| Month Number | Month number used for sorting |
| Month Name | Short month name |
| Year Month | `YYYY-MM` label used on trend axes |
| Month Start | First date of the month |
| Year Month Index | `Year * 12 + Month`, used for sorting and month arithmetic |

### `Dim_Category` columns

| Field | Description |
|---|---|
| CategoryKey | Standardized category key |
| Complaint Category | Display label, with three long names shortened (for example "Payday / Personal Loan") |

### `Dim_Response` values

Closed with explanation, Closed with non-monetary relief, Closed with monetary relief and Untimely response.

---

## 5. QA Validation Tables

QA tables are included to support validation of aggregate outputs against the complaint-level fact table.

These tables are not the primary reporting source. They are used for control checks and reconciliation.

---

### `company_category_summary.csv`

Used to validate complaint counts and timeliness rates by company and category.

| Field | Type | Description |
|---|---|---|
| Company | Text | Company name |
| label_clean | Text | Cleaned category key |
| complaint_count | Whole number | Complaint count by company and category |
| timely_rate | Decimal | Timely response rate by company and category |

Recommended validation use:

- Compare company/category complaint counts against Power BI matrix totals.
- Validate company-level and category-level timeliness calculations.
- Support QA checks for aggregation accuracy.

---

### `monthly_category_kpis.csv`

Used to validate monthly and category-level KPI calculations.

| Field | Type | Description |
|---|---|---|
| month | Date | Complaint month (`YYYY-MM` in the CSV, loaded as the first day of the month) |
| label_clean | Text | Cleaned category key |
| complaint_count | Whole number | Complaint count by month and category |
| avg_narrative_word_count | Decimal | Average narrative word count by month and category |
| timely_rate | Decimal | Timely response rate by month and category |

Recommended validation use:

- Compare monthly complaint trends against the fact table.
- Validate monthly/category complaint counts.
- Validate average narrative complexity calculations.
- Validate monthly/category timeliness rates.

---

## 6. Data Quality Notes

Key data quality assumptions used in the project:

- Complaint ID is treated as the unique transaction key.
- Category values are standardized before reporting.
- Missing state values are classified as `Unknown`.
- Submission channel is 100% Web, so it is monitored as a data characteristic rather than used as a major segmentation driver.
- QA summary tables are used for validation, but the complaint-level fact table remains the primary reporting source.
- AI visual outputs are treated as exploratory and directional, not as automated decisioning.

---

## 7. Reporting Grain

The primary reporting grain is:

```text
One row per complaint
```

This means complaint-level analysis, company benchmarking, category analysis, timeliness monitoring, and high-risk complaint identification are all based on distinct complaint records.

---

## 8. Key Business Metrics

| Metric | Definition |
|---|---|
| Complaint Count | Distinct count of `ComplaintID` |
| Timely Response Rate | Timely response complaints divided by total complaints |
| Late Response Rate | Late response complaints divided by total complaints |
| Complex Narrative Rate | Complex narrative complaints divided by total complaints |
| High-Risk Complaint Rate | High-risk complaints divided by total complaints |
| Top 10 Company Concentration Rate | Complaint share represented by the top 10 companies |
| Operational Risk Score | Late response rate × 50 + complaint share × 35 + complex narrative rate × 15 |

---

## 9. Data Refresh Notes

The current project uses CSV files as source data.

For local refresh:

```text
data/raw/
```

For scheduled refresh in Power BI Service, source files should be moved to a supported cloud location such as OneDrive or SharePoint, and the Power Query source paths should be updated.