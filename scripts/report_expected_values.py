"""
Expected values for the Power BI report tests in docs/report_test_cases.md.

The values are calculated directly from data/raw/fact_complaints.csv with
pandas, independently of the report, so they can be used to check what the
report shows. The rules mirror the Power Query steps:

- a complaint is late when "Timely response?" is "No"
- a narrative is long when narrative_word_count is 300 or more
- the high-risk flag is late OR long narrative
- a state is missing when it is blank

Run:
    python scripts/report_expected_values.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def main() -> None:
    fact = pd.read_csv(RAW / "fact_complaints.csv")
    company_summary = pd.read_csv(RAW / "company_category_summary.csv")
    monthly = pd.read_csv(RAW / "monthly_category_kpis.csv")

    fact = fact.drop_duplicates(subset="Complaint ID")
    received = pd.to_datetime(fact["Date received"])
    late = fact["Timely response?"].eq("No")
    long_narrative = fact["narrative_word_count"].ge(300)
    high_risk = late | long_narrative
    missing_state = fact["State"].isna() | fact["State"].astype(str).str.strip().eq("")

    total = fact["Complaint ID"].nunique()
    by_company = fact["Company"].value_counts()
    top_company = by_company.index[0]
    top_rows = fact[fact["Company"] == top_company]
    feb_2019 = fact[(received.dt.year == 2019) & (received.dt.month == 2)]

    rows = [
        ("TC-01", "Total complaints", total),
        ("TC-02", "Companies", fact["Company"].nunique()),
        ("TC-03", "Complaints received in February 2019", feb_2019["Complaint ID"].nunique()),
        ("TC-03", "Companies with complaints in February 2019 (the wrong measure)", feb_2019["Company"].nunique()),
        ("TC-04", "Months with at least one complaint", received.dt.to_period("M").nunique()),
        ("TC-04", "First and last complaint date", f"{received.min().date()} to {received.max().date()}"),
        ("TC-05", "Late responses", int(late.sum())),
        ("TC-05", "Timely response rate", f"{(1 - late.mean()) * 100:.1f}%"),
        ("TC-06", "High-risk complaints (late or 300+ words)", int(high_risk.sum())),
        ("TC-06", "  of which 300+ word narratives", int(long_narrative.sum())),
        ("TC-06", "  of which late and 300+ words", int((late & long_narrative).sum())),
        ("TC-06", "High-risk complaint rate", f"{high_risk.mean() * 100:.1f}%"),
        ("TC-07", "Top 10 company concentration", f"{by_company.head(10).sum() / total * 100:.1f}%"),
        ("TC-07", "Complaints at the top 10 companies (sum of the chart's bars)", int(by_company.head(10).sum())),
        ("TC-08", "Complaints with a missing state", int(missing_state.sum())),
        ("TC-09", "Complaints in category credit_reporting", int(fact["label_clean"].eq("credit_reporting").sum())),
        ("TC-09", "Complaints received in 2019", int((received.dt.year == 2019).sum())),
        ("TC-10", f"Drill-through: {top_company} complaints", len(top_rows)),
        ("TC-10", f"Drill-through: {top_company} late responses",
         int(top_rows["Timely response?"].eq("No").sum())),
        ("TC-10", f"Drill-through: {top_company} 300+ word narratives",
         int(top_rows["narrative_word_count"].ge(300).sum())),
        ("TC-11", "Complaints in company_category_summary.csv", int(company_summary["complaint_count"].sum())),
        ("TC-11", "Complaints in monthly_category_kpis.csv", int(monthly["complaint_count"].sum())),
    ]

    width = max(len(label) for _, label, _ in rows)
    for test_id, label, value in rows:
        print(f"{test_id}  {label:<{width}}  {value}")


if __name__ == "__main__":
    main()
