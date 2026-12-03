# Power Query Transformations

The Power Query steps used in `powerbi/financial_complaint_analytics.pbix`, copied from the report. Each source path is built from the `DataFolder` text parameter, which holds the full path to the repository's `data\raw\` folder, so the report refreshes on any computer once that one value is set (see the [deployment guide](deployment_guide.md)).

---

## 1. Query overview

| Query | Source | Role |
|---|---|---|
| `Fact_Complaints` | `data/raw/fact_complaints.csv` | One row per complaint; the primary reporting table |
| `Dim_Company` | `Fact_Complaints` | Distinct companies |
| `Dim_Category` | `Fact_Complaints` | Standardized category keys and display labels |
| `Dim_State` | `Fact_Complaints` | Cleaned states, with blanks shown as `Unknown` |
| `Dim_Response` | `Fact_Complaints` | Company response outcomes |
| `Dim_Channel` | `Fact_Complaints` | Submission channels |
| `QA_CompanyCategorySummary` | `data/raw/company_category_summary.csv` | Validation reference only |
| `QA_MonthlyCategoryKPIs` | `data/raw/monthly_category_kpis.csv` | Validation reference only |
| `_Measures` | Empty table | Holds the DAX measures |

`Dim_Date`, the high-risk flag, the high-risk status label and the narrative complexity band are DAX calculated tables and columns, not Power Query steps. They are documented in the [DAX measure library](dax_measure_library.md).

---

## 2. `Fact_Complaints`

What the steps do:

1. Load the CSV and set column types.
2. Rename columns to model-friendly names (`ComplaintID`, `DateReceived`, `CompanyResponse`, `NarrativeWordCount` and others).
3. Add `MonthStart`, the first day of the complaint month.
4. Add `CategoryKeyClean`: trimmed, lower-case category keys, with `money_transfers` merged into `money_transfer`. This turns 11 source labels into 10 reporting categories.
5. Add `CategoryDisplay`, a readable label such as "Debt Collection".
6. Add `IsTimely` and `IsLate` as 1/0 flags from `Timely response?`.
7. Add `StateClean`, replacing blank states with `Unknown` so the 7 records stay in every total.
8. Remove duplicate complaint IDs (none exist in the current data; the step protects future refreshes).

```powerquery
let
  Source = Csv.Document(File.Contents(DataFolder & "fact_complaints.csv"), [Delimiter = ",", Columns = 12, Encoding = 65001]),
  #"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"Complaint ID", Int64.Type}, {"Date received", type date}, {"month", type date}, {"Product", type text}, {"label_clean", type text}, {"Issue", type text}, {"Company", type text}, {"State", type text}, {"Submitted via", type text}, {"Company response to consumer", type text}, {"Timely response?", type text}, {"narrative_word_count", Int64.Type}}, "en-US"),
    #"Renamed Columns" = Table.RenameColumns(#"Changed column type",{{"Complaint ID", "ComplaintID"}, {"Date received", "DateReceived"}, {"month", "MonthText"}, {"label_clean", "CategoryKey"}, {"Submitted via", "SubmittedVia"}, {"Company response to consumer", "CompanyResponse"}, {"Timely response?", "TimelyResponse"}, {"narrative_word_count", "NarrativeWordCount"}}),
    #"Changed Type" = Table.TransformColumnTypes(#"Renamed Columns",{{"ComplaintID", type text}, {"DateReceived", type date}, {"MonthText", type text}, {"Product", type text}, {"CategoryKey", type text}, {"Issue", type text}, {"Company", type text}, {"State", type text}, {"SubmittedVia", type text}, {"NarrativeWordCount", Int64.Type}}),
    #"Added Custom" = Table.AddColumn(#"Changed Type", "MonthStart", each Date.StartOfMonth([DateReceived])),
    #"Changed Type1" = Table.TransformColumnTypes(#"Added Custom",{{"MonthStart", type date}}),
    #"Added Custom1" = Table.AddColumn(#"Changed Type1", "CategoryKeyClean", each if Text.Lower(Text.Trim([CategoryKey])) = "money_transfers"
then "money_transfer"
else Text.Lower(Text.Trim([CategoryKey]))),
    #"Changed Type2" = Table.TransformColumnTypes(#"Added Custom1",{{"CategoryKeyClean", type text}}),
    #"Added Custom2" = Table.AddColumn(#"Changed Type2", "CategoryDisplay", each Text.Proper(Text.Replace([CategoryKeyClean], "_", " "))),
    #"Changed Type3" = Table.TransformColumnTypes(#"Added Custom2",{{"CategoryDisplay", type text}}),
    #"Added Custom3" = Table.AddColumn(#"Changed Type3", "IsTimely", each if [TimelyResponse] = "Yes" then 1 else 0),
    #"Changed Type4" = Table.TransformColumnTypes(#"Added Custom3",{{"IsTimely", Int64.Type}}),
    #"Added Custom4" = Table.AddColumn(#"Changed Type4", "IsLate", each if [TimelyResponse] = "No" then 1 else 0),
    #"Changed Type5" = Table.TransformColumnTypes(#"Added Custom4",{{"IsLate", Int64.Type}}),
    #"Added Custom5" = Table.AddColumn(#"Changed Type5", "StateClean", each if [State] = null or Text.Trim([State]) = "" then "Unknown" else Text.Trim([State])),
    #"Changed Type6" = Table.TransformColumnTypes(#"Added Custom5",{{"StateClean", type text}}),
    #"Removed Duplicates" = Table.Distinct(#"Changed Type6", {"ComplaintID"})
in
    #"Removed Duplicates"
```

---

## 3. Dimension tables

Each dimension is built from `Fact_Complaints`, so every key in the fact table has a matching dimension row.

### `Dim_Company`

```powerquery
let
    Source = Fact_Complaints,
    #"Removed Other Columns" = Table.SelectColumns(Source,{"Company"}),
    #"Removed Duplicates" = Table.Distinct(#"Removed Other Columns")
in
    #"Removed Duplicates"
```

### `Dim_Category`

Shortens three long display labels for the report visuals.

```powerquery
let
    Source = Fact_Complaints,
    #"Removed Other Columns" = Table.SelectColumns(Source,{"ComplaintID", "CategoryKeyClean", "CategoryDisplay"}),
    #"Removed Columns" = Table.RemoveColumns(#"Removed Other Columns",{"ComplaintID"}),
    #"Renamed Columns" = Table.RenameColumns(#"Removed Columns",{{"CategoryKeyClean", "CategoryKey"}}),
    #"Removed Duplicates" = Table.Distinct(#"Renamed Columns"),
    #"Replaced Value" = Table.ReplaceValue(#"Removed Duplicates","Credit Card Or Prepaid Card","Credit Card / Prepaid Card",Replacer.ReplaceText,{"CategoryDisplay"}),
    #"Replaced Value1" = Table.ReplaceValue(#"Replaced Value","Payday Loan Title Loan Or Personal Loan","Payday / Personal Loan",Replacer.ReplaceText,{"CategoryDisplay"}),
    #"Replaced Value2" = Table.ReplaceValue(#"Replaced Value1","Vehicle Loan Or Lease","Vehicle Loan / Lease",Replacer.ReplaceText,{"CategoryDisplay"}),
    #"Renamed Columns1" = Table.RenameColumns(#"Replaced Value2",{{"CategoryDisplay", "Complaint Category"}})
in
    #"Renamed Columns1"
```

### `Dim_State`

```powerquery
let
    Source = Fact_Complaints,
    #"Removed Other Columns" = Table.SelectColumns(Source,{"StateClean"}),
    #"Renamed Columns" = Table.RenameColumns(#"Removed Other Columns",{{"StateClean", "State"}}),
    #"Removed Duplicates" = Table.Distinct(#"Renamed Columns")
in
    #"Removed Duplicates"
```

### `Dim_Response`

```powerquery
let
    Source = Fact_Complaints,
    #"Removed Other Columns" = Table.SelectColumns(Source,{"CompanyResponse"}),
    #"Removed Duplicates" = Table.Distinct(#"Removed Other Columns"),
    #"Renamed Columns" = Table.RenameColumns(#"Removed Duplicates",{{"CompanyResponse", "Response Outcome"}})
in
    #"Renamed Columns"
```

### `Dim_Channel`

```powerquery
let
    Source = Fact_Complaints,
    #"Removed Other Columns" = Table.SelectColumns(Source,{"SubmittedVia"}),
    #"Removed Duplicates" = Table.Distinct(#"Removed Other Columns")
in
    #"Removed Duplicates"
```

---

## 4. QA tables

These tables are loaded for reconciliation only. No report visual uses them as a source.

### `QA_CompanyCategorySummary`

```powerquery
let
  Source = Csv.Document(File.Contents(DataFolder & "company_category_summary.csv"), [Delimiter = ",", Columns = 4, Encoding = 65001]),
  #"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"Company", type text}, {"label_clean", type text}, {"complaint_count", Int64.Type}, {"timely_rate", type number}}, "en-US")
in
  #"Changed column type"
```

### `QA_MonthlyCategoryKPIs`

```powerquery
let
  Source = Csv.Document(File.Contents(DataFolder & "monthly_category_kpis.csv"), [Delimiter = ",", Columns = 5, Encoding = 65001]),
  #"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"month", type date}, {"label_clean", type text}, {"complaint_count", Int64.Type}, {"avg_narrative_word_count", type number}, {"timely_rate", type number}}, "en-US")
in
  #"Changed column type"
```

---

## 5. Relationships

| From (many) | To (one) |
|---|---|
| `Fact_Complaints[Company]` | `Dim_Company[Company]` |
| `Fact_Complaints[CategoryKeyClean]` | `Dim_Category[CategoryKey]` |
| `Fact_Complaints[StateClean]` | `Dim_State[State]` |
| `Fact_Complaints[CompanyResponse]` | `Dim_Response[Response Outcome]` |
| `Fact_Complaints[SubmittedVia]` | `Dim_Channel[SubmittedVia]` |
| `Fact_Complaints[DateReceived]` | `Dim_Date[Date]` |

All relationships are many-to-one with single-direction filtering.

---

## 6. Validation after refresh

Run `python scripts/validate_data.py` before refreshing, then confirm in the report:

| Check | Expected |
|---|---:|
| Total records | 996 |
| Unique complaint IDs | 996 |
| Late response complaints | 21 |
| Timely response rate | 97.9% |
| Missing state rate | 0.7% |
| Web submission rate | 100.0% |
