# SQL View Layer

## Purpose

The SQL view layer supports cleaned reporting outputs, data validation, and Power BI model preparation.

## Objects created

Script: [`sql/create_views.sql`](../sql/create_views.sql), written for MySQL and tested on MariaDB 10.11. It expects the source CSV loaded as a table named `fact_complaints` with the original column names, and can be rerun safely.

| Object | Purpose |
|---|---|
| `vw_fact_complaints_clean` | Clean complaint-level reporting table |
| `dim_date` (table), `vw_dim_company`, `vw_dim_category`, `vw_dim_state`, `vw_dim_response`, `vw_dim_channel` | Dimensions matching the Power BI model |
| `vw_monthly_complaint_kpis` | Monthly complaint volume and KPI trends |
| `vw_company_category_kpis` | Company and category-level complaint analysis |
| `vw_company_risk_summary_base`, `vw_company_risk_summary` | Company-level timeliness, operational risk score (same weights as Power BI) and risk band |
| `vw_category_summary` | Category-level volume, timeliness and narrative length |
| `vw_portfolio_summary` | Overall portfolio KPI summary |
| `vw_data_quality_summary` | Data-quality control metrics |
| `vw_missing_state_exceptions` | Records with missing or unknown state values |

## Why Include SQL?

Including SQL demonstrates that the dashboard logic can be moved beyond Power BI and prepared for database-backed reporting environments.

This is useful for:

- reporting automation
- repeatable view logic
- Power BI DirectQuery or import preparation
- QA validation
- analyst handoff
- governance documentation

## Note

The Power BI report runs from the CSV files. The SQL layer reproduces the same definitions in a database, so the numbers can be checked outside Power BI: on the current data it returns 996 complaints, 21 late responses, 267 high-risk complaints and a 55.1% top-10 concentration, matching the report.
