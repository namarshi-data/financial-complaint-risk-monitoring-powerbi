# Data Validation Guide

## Purpose

The project includes Python scripts for repeatable data-quality checks and data profiling.

## Install Requirements

```bash
pip install -r requirements.txt
```

## Run Validation

```bash
python scripts/validate_data.py
```

## Generate Data Profile

```bash
python scripts/generate_data_profile.py
```

## Checks in `validate_data.py`

The script stops with `[FAIL]` and a non-zero exit code on the first failed check, so GitHub Actions marks the run as failed.

| Check | What it confirms |
|---|---|
| Required files | `fact_complaints.csv`, `company_category_summary.csv` and `monthly_category_kpis.csv` exist |
| Required columns | All 12 source columns are present |
| Complaint ID uniqueness | No duplicate complaint IDs |
| Complaint ID completeness | No missing complaint IDs |
| Timely response values | Only `Yes` or `No` |
| Date validity | Every `Date received` parses as a date |
| Submission channel | Reports a warning if more than one channel appears, because the documentation assumes 100% Web |
| Company/category reconciliation | Counts in `company_category_summary.csv` match the fact table exactly |
| Monthly/category reconciliation | Counts in `monthly_category_kpis.csv` match the fact table exactly |

## Checks done in Power BI after refresh

| Check | Expected |
|---|---:|
| Total records and unique complaints | 996 and 996 |
| Late response complaints | 21 |
| High-risk complaints | 267 |
| Missing state rate | 0.7% |
| Reporting categories | 10 |

## Governance Notes

Validation outputs should be reviewed before dashboard refreshes and after major transformation changes.
