# DAX Measure Library

Every measure, calculated column and calculated table in `powerbi/financial_complaint_analytics.pbix`, copied from the model. All measures live in the `_Measures` table.

---

## 1. Volume measures

### Complaint Count

```DAX
Complaint Count =
DISTINCTCOUNT ( Fact_Complaints[ComplaintID] )
```

### Total Records

```DAX
Total Records =
COUNTROWS ( Fact_Complaints )
```

### Timely Response Complaints

```DAX
Timely Response Complaints =
CALCULATE (
    [Complaint Count],
    Fact_Complaints[IsTimely] = 1
)
```

### Late Response Complaints

```DAX
Late Response Complaints =
CALCULATE (
    [Complaint Count],
    Fact_Complaints[IsLate] = 1
)
```

### Late Response Complaints Display

```DAX
Late Response Complaints Display =
COALESCE ( [Late Response Complaints], 0 )
```

### Complex Narrative Complaints

```DAX
Complex Narrative Complaints =
CALCULATE (
    [Complaint Count],
    Fact_Complaints[NarrativeWordCount] >= 300
)
```

### High-Risk Complaints

```DAX
High-Risk Complaints =
CALCULATE (
    [Complaint Count],
    FILTER (
        Fact_Complaints,
        Fact_Complaints[IsTimely] = 0
            || Fact_Complaints[NarrativeWordCount] >= 300
    )
)
```

### Company Count

```DAX
Company Count =
DISTINCTCOUNT ( Fact_Complaints[Company] )
```

### Complaint Category Count

```DAX
Complaint Category Count =
DISTINCTCOUNT ( Fact_Complaints[CategoryKeyClean] )
```

### Categories

```DAX
Categories =
DISTINCTCOUNT ( Fact_Complaints[CategoryKeyClean] )
```

---

## 2. Rate and share measures

### Timely Response Rate

```DAX
Timely Response Rate =
DIVIDE ( [Timely Response Complaints], [Complaint Count] )
```

### Late Response Rate

```DAX
Late Response Rate =
DIVIDE ( [Late Response Complaints], [Complaint Count] )
```

### Complex Narrative Rate

```DAX
Complex Narrative Rate =
DIVIDE ( [Complex Narrative Complaints], [Complaint Count] )
```

### High-Risk Complaint Rate

```DAX
High-Risk Complaint Rate =
DIVIDE (
    [High-Risk Complaints],
    [Complaint Count]
)
```

### Complaint Volume Share

```DAX
Complaint Volume Share =
DIVIDE (
    [Complaint Count],
    CALCULATE (
        [Complaint Count],
        ALLSELECTED ( Dim_Company[Company] )
    )
)
```

### Category Complaint Share

```DAX
Category Complaint Share =
DIVIDE (
    [Complaint Count],
    CALCULATE (
        [Complaint Count],
        ALLSELECTED ( Dim_Category[Complaint Category] )
    )
)
```

---

## 3. Narrative length measures

### Avg Complaint Narrative Length

```DAX
Avg Complaint Narrative Length =
AVERAGE ( Fact_Complaints[NarrativeWordCount] )
```

### Median Complaint Narrative Length

```DAX
Median Complaint Narrative Length =
MEDIAN ( Fact_Complaints[NarrativeWordCount] )
```

---

## 4. Concentration and ranking measures

### Company Complaint Rank

```DAX
Company Complaint Rank =
RANKX (
    ALLSELECTED ( Dim_Company[Company] ),
    CALCULATE (
        [Complaint Count],
        ALLSELECTED ( Dim_Category[Complaint Category] )
    ),
    ,
    DESC,
    DENSE
)
```

### Category Complaint Rank

```DAX
Category Complaint Rank =
RANKX (
    ALLSELECTED ( Dim_Category[Complaint Category] ),
    CALCULATE (
        [Complaint Count],
        ALLSELECTED ( Dim_Company[Company] )
    ),
    ,
    DESC,
    DENSE
)
```

### Top 10 Company Complaints

```DAX
Top 10 Company Complaints =
VAR TopCompanies =
    TOPN (
        10,
        ALLSELECTED ( Fact_Complaints[Company] ),
        [Complaint Count],
        DESC
    )
RETURN
    CALCULATE (
        [Complaint Count],
        KEEPFILTERS ( TopCompanies )
    )
```

### Top 10 Company Concentration Rate

```DAX
Top 10 Company Concentration Rate =
DIVIDE (
    [Top 10 Company Complaints],
    [Complaint Count]
)
```

### Avg Complaints per Company

```DAX
Avg Complaints per Company =
DIVIDE (
    [Complaint Count],
    [Company Count]
)
```

### Highest Company Complaint Count

```DAX
Highest Company Complaint Count =
MAXX (
    VALUES ( Dim_Company[Company] ),
    [Complaint Count]
)
```

---

## 5. Trend measures

### Prior Month Complaint Count

```DAX
Prior Month Complaint Count =
CALCULATE (
    [Complaint Count],
    DATEADD ( Dim_Date[Date], -1, MONTH )
)
```

### MoM Complaint Change

```DAX
MoM Complaint Change =
[Complaint Count] - [Prior Month Complaint Count]
```

### MoM Complaint Change Rate

```DAX
MoM Complaint Change Rate =
DIVIDE ( [MoM Complaint Change], [Prior Month Complaint Count] )
```

### Rolling 3M Complaint Count

```DAX
Rolling 3M Complaint Count =
CALCULATE (
    [Complaint Count],
    DATESINPERIOD (
        Dim_Date[Date],
        MAX ( Dim_Date[Date] ),
        -3,
        MONTH
    )
)
```

---

## 6. Risk scoring measures

### Operational Risk Score

```DAX
Operational Risk Score =
VAR LateComponent =
    [Late Response Rate] * 50
VAR VolumeComponent =
    [Complaint Volume Share] * 35
VAR ComplexityComponent =
    [Complex Narrative Rate] * 15
RETURN
    LateComponent + VolumeComponent + ComplexityComponent
```

### Composite Risk Band

```DAX
Composite Risk Band =
SWITCH (
    TRUE (),
    [Late Response Rate] >= 0.10 || [Operational Risk Score] >= 35, "High",
    [Late Response Rate] >= 0.03 || [Operational Risk Score] >= 15, "Medium",
    "Low"
)
```

---

## 7. Data-quality measures

### Missing State Complaints

```DAX
Missing State Complaints =
CALCULATE (
    [Complaint Count],
    FILTER (
        Fact_Complaints,
        ISBLANK ( Fact_Complaints[StateClean] )
            || Fact_Complaints[StateClean] = ""
            || Fact_Complaints[StateClean] = "Unknown"
    )
)
```

### Missing State Rate

```DAX
Missing State Rate =
DIVIDE ( [Missing State Complaints], [Complaint Count] )
```

### Min Complaint Date

```DAX
Min Complaint Date =
MIN ( Fact_Complaints[DateReceived] )
```

### Max Complaint Date

```DAX
Max Complaint Date =
MAX ( Fact_Complaints[DateReceived] )
```

### Complaint Date Range

```DAX
Complaint Date Range =
FORMAT ( [Min Complaint Date], "MMM yyyy" )
    & " - "
    & FORMAT ( [Max Complaint Date], "MMM yyyy" )
```

### Web Submission Complaints

```DAX
Web Submission Complaints =
CALCULATE (
    [Complaint Count],
    FILTER (
        Fact_Complaints,
        UPPER ( TRIM ( Fact_Complaints[SubmittedVia] ) ) = "WEB"
    )
)
```

### Web Submission Rate

```DAX
Web Submission Rate =
DIVIDE ( [Web Submission Complaints], [Complaint Count] )
```

---

## 8. Display and formatting measures

### Selected Company

```DAX
Selected Company =
SELECTEDVALUE (
    Dim_Company[Company],
    "No company selected"
)
```

### Below Target Marker Odd

```DAX
Below Target Marker Odd =
VAR CurrentRate =
    ROUND ( [Timely Response Rate], 4 )
VAR TargetRate =
    0.95
VAR MonthIndex =
    SELECTEDVALUE ( 'Dim_Date'[Year Month Index] )
RETURN
    IF (
        NOT ISBLANK ( CurrentRate )
            && CurrentRate < TargetRate
            && MOD ( MonthIndex, 2 ) = 1,
        [Timely Response Rate],
        BLANK ()
    )
```

### Below Target Marker Even

```DAX
Below Target Marker Even =
VAR CurrentRate =
    ROUND ( [Timely Response Rate], 4 )
VAR TargetRate =
    0.95
VAR MonthIndex =
    SELECTEDVALUE ( 'Dim_Date'[Year Month Index] )
RETURN
    IF (
        NOT ISBLANK ( CurrentRate )
            && CurrentRate < TargetRate
            && MOD ( MonthIndex, 2 ) = 0,
        [Timely Response Rate],
        BLANK ()
    )
```

### Company Risk Bubble Color

```DAX
Company Risk Bubble Color =
IF (
    [Late Response Rate] >= 0.10,
    "#DC2626",
    "#2563EB"
)
```

### Heatmap Background Color

```DAX
Heatmap Background Color =
VAR CellValue =
    [Complaint Count]
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( CellValue ) || CellValue = 0, "#F8FAFC",
        CellValue >= 50, "#1E3A8A",
        CellValue >= 8, "#60A5FA",
        "#DBEAFE"
    )
```

### Heatmap Text Color

```DAX
Heatmap Text Color =
VAR CellValue =
    [Complaint Count]
RETURN
    IF (
        NOT ISBLANK ( CellValue )
            && CellValue >= 50,
        "#FFFFFF",
        "#111827"
    )
```

### Response Outcome Color

```DAX
Response Outcome Color =
VAR Outcome =
    SELECTEDVALUE ( Dim_Response[Response Outcome] )
RETURN
    SWITCH (
        TRUE (),
        Outcome = "Closed with explanation", "#2563EB",
        Outcome = "Closed with monetary relief", "#15803D",
        Outcome = "Closed with non-monetary relief", "#0F766E",
        Outcome = "Untimely response", "#DC2626",
        "#6B7280"
    )
```

### DQ Status Color

```DAX
DQ Status Color =
VAR StatusValue =
    SELECTEDVALUE ( 'Data Quality Control Summary'[Status] )
RETURN
    SWITCH (
        TRUE (),
        StatusValue = "Passed", "#15803D",
        StatusValue = "Monitored", "#D97706",
        StatusValue = "Limited", "#6B7280",
        StatusValue = "Fact_Complaints", "#1F2937",
        "#6B7280"
    )
```

### DQ Status Background Color

```DAX
DQ Status Background Color =
VAR StatusValue =
    SELECTEDVALUE ( 'Data Quality Control Summary'[Status] )
RETURN
    SWITCH (
        TRUE (),
        StatusValue = "Passed", "#DCFCE7",
        StatusValue = "Monitored", "#FEF3C7",
        StatusValue = "Limited", "#F3F4F6",
        StatusValue = "Fact_Complaints", "#E5E7EB",
        "#F3F4F6"
    )
```

---

## 9. Calculated columns on `Fact_Complaints`

### HighRiskFlag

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

### High Risk Status

```DAX
High Risk Status =
IF (
    Fact_Complaints[HighRiskFlag] = 1,
    "High Risk",
    "Not High Risk"
)
```

### Narrative Complexity Band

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

### Dim_Date[Year Month Index]

```DAX
Year Month Index =
YEAR ( 'Dim_Date'[Date] ) * 12 + MONTH ( 'Dim_Date'[Date] )
```

---

## 10. Calculated tables

### Dim_Date

```DAX
Dim_Date =
ADDCOLUMNS (
    CALENDAR (
        MIN ( Fact_Complaints[DateReceived] ),
        MAX ( Fact_Complaints[DateReceived] )
    ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & FORMAT ( [Date], "Q" ),
    "Month Number", MONTH ( [Date] ),
    "Month Name", FORMAT ( [Date], "MMM" ),
    "Year Month", FORMAT ( [Date], "YYYY-MM" ),
    "Month Start", DATE ( YEAR ( [Date] ), MONTH ( [Date] ), 1 )
)
```

### Data Quality Control Summary

```DAX
Data Quality Control Summary =
DATATABLE (
    "DQ Sort Order", INTEGER,
    "Check Area", STRING,
    "Status", STRING,
    {
        { 1, "Complaint ID uniqueness", "Passed" },
        { 2, "Missing state handling", "Monitored" },
        { 3, "Date coverage", "Passed" },
        { 4, "Submission channel variation", "Limited" },
        { 5, "Primary reporting source", "Fact_Complaints" }
    }
)
```

`Data Quality Control Summary` is a static table: its statuses are entered by hand after the checks in `scripts/validate_data.py` pass, not calculated by the model.
