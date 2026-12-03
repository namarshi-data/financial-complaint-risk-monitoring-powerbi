# Report Test Cases

These tests check that the Power BI report shows the same numbers as its source data, that filters and drill-through behave as expected, and that the report refreshes on another computer.

**How the expected values are produced.** `scripts/report_expected_values.py` recalculates every expected value directly from `data/raw/` with pandas, independently of the report and its DAX. A test passes only when the report matches that independent calculation.

```bash
python scripts/report_expected_values.py
```

**How to run the tests.** Open `powerbi/financial_complaint_analytics.pbix` in Power BI Desktop, clear all slicers, then work through the table below. Record the date and result in the last column.

---

## Test cases

| ID | Area | Check | Expected | Result |
|---|---|---|---|---|
| TC-01 | Totals | Executive Overview: Total Complaints card | 996 | |
| TC-02 | Totals | Company Benchmarking: number of companies | 245 | |
| TC-03 | Trend | Monthly Complaint Volume Trend: hover over February 2019 | 147 complaints | |
| TC-04 | Trend | On the trend chart, select **More options (…) → Export data** and check the exported rows | Months run from 2015-03 to 2021-09; 60 months have complaints; values sum to 996 | |
| TC-05 | Timeliness | Executive Overview: Late Response Complaints and Timely Response Rate cards | 21 late; 97.9% timely | |
| TC-06 | Risk flag | Executive Overview: High-Risk Complaints card | 267 (26.8% of complaints): 254 with 300+ word narratives plus 21 late, minus 8 that are both | |
| TC-07 | Concentration | Executive Overview: Top 10 Company Concentration Rate card, and the bars in Top 10 Companies by Complaint Volume | 55.1%; the 10 bars add up to 549 (549 ÷ 996 = 55.1%) | |
| TC-08 | Blank values | Data Quality & Governance: missing-state count; no "(Blank)" item in any company, category or state slicer or visual | 7, shown as "Unknown"; no "(Blank)" items | |
| TC-09 | Filters | Executive Overview: set Complaint Category to Credit Reporting and read Total Complaints; clear it, then set Year to 2019 | 424; then 750 | |
| TC-10 | Drill-through | Right-click EQUIFAX, INC. in Top 5 Companies → Drill through → Company Detail | 118 complaints; 1 late; 99.2% timely; categories Credit Reporting 113 and Debt Collection 5 | |
| TC-11 | QA tables | In Table view, total `complaint_count` in QA_CompanyCategorySummary and QA_MonthlyCategoryKPIs | 996 in each | |
| TC-12 | Refresh | On a second computer, set the `DataFolder` parameter to the clone's `data\raw\` folder and refresh | Refresh completes without errors; TC-01 to TC-11 still pass | |

---

## Defect log

| ID | Found by | Defect | Fix | Status |
|---|---|---|---|---|
| D-01 | TC-03 | The Monthly Complaint Volume Trend used `[Company Count]`, which counts distinct companies, instead of `[Complaint Count]`. February 2019 showed 68 instead of 147. | Replaced the measure on the chart's Y-axis with `[Complaint Count]`. | Open |
| D-02 | TC-12 | The three CSV sources used absolute paths on the author's computer (`D:\...`), so the report could not refresh anywhere else. | Added a `DataFolder` text parameter and built each source path from it. | Open |
| D-03 | TC-04 | The trend chart's month axis is categorical, so months with no complaints are skipped (for example 2020-07, 2020-08 and 2020-10 to 2021-02). Equal spacing for unequal gaps makes the trend look smoother than it is. | Put `Dim_Date[Month Start]` on the X-axis and set the axis type to Continuous. | Open (optional) |
| D-04 | TC-07 | The Top 10 Company Concentration Rate card sat beside a chart of only the top 5 companies (423 complaints, 42.5%), so readers could not see which companies made up the 55.1%. | Set a Top N filter of 10 by `[Complaint Count]` on the chart and retitled it Top 10 Companies by Complaint Volume. | Open |

Change **Status** to "Fixed (date)" after retesting.

---

## Limitations

- The tests cover the report's totals, filters, drill-through and refresh. They don't test visual formatting or the AI visuals on page 7.
- The high-risk flag combines lateness with narrative length. Narrative length measures likely review effort, not severity, so passing TC-06 confirms the calculation, not the flag's usefulness. See [risk-scoring logic](risk_scoring_logic.md).
