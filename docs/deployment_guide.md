# Deployment Guide

This guide explains how to open, refresh, publish, and share the Power BI report included in this repository.

## 1. Open the Report Locally

1. Clone or download the repository.
2. Open the Power BI file:

   `powerbi/financial_complaint_analytics.pbix`

3. In Power BI Desktop, go to **Home > Transform data > Edit parameters**.
4. Set `DataFolder` to the full path of this repository's `data\raw\` folder on your computer, ending with a backslash, for example:

   `C:\Users\<you>\financial-complaint-risk-monitoring-powerbi\data\raw\`

   All three CSV sources (`fact_complaints.csv`, `company_category_summary.csv` and `monthly_category_kpis.csv`) are built from this one parameter.

5. Refresh the dataset.
6. Review each report page to confirm visuals, slicers, drill-through navigation, and AI visuals load correctly. To check the numbers, run the [report test cases](report_test_cases.md).
7. Save the updated PBIX file.

## 2. Publish to Power BI Service

1. Sign in to Power BI Service.
2. Create or select a workspace, for example:

   `Finance Analytics`

3. From Power BI Desktop, select:

   `Home > Publish`

4. Publish the report to the selected workspace.
5. Open the report in Power BI Service and confirm that all pages render correctly in Reading View.
6. Export a PDF copy (**File > Export > Export to PDF**) for readers without Power BI.
7. Update the screenshots in `screenshots/` if any page changed.

## 3. Scheduled Refresh

The current report uses local CSV files. For scheduled refresh in Power BI Service, move the source files to a supported cloud location such as OneDrive or SharePoint.

After moving the files:

1. Update the Power Query source paths.
2. Republish the PBIX file.
3. Configure dataset credentials in Power BI Service.
4. Test refresh manually before enabling a schedule.