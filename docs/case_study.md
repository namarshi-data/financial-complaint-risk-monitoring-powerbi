# Case Study: Does the "High-Risk" Flag Support Complaint Review Priorities?

**Project:** Financial Complaint Analytics & Risk Monitoring - Power BI
**Scope:** Sample of 996 U.S. financial complaints across 245 companies, 2015-2021

## Business question

The dashboard flags 267 complaints (26.8%) as "high risk." Before using that flag to prioritize reviews, I investigated what it measures and where late responses are concentrated.

## Data validation

- Confirmed 996 unique complaint IDs across 245 companies.
- Standardized 11 source category labels into 10 reporting categories.
- Retained seven missing state values as Unknown.
- Identified coverage limitations: all complaints were submitted online, and 75% were received in 2019.
- Tested the report through 12 test cases, comparing outputs with independently recalculated Python results. Four defects were identified and corrected, including a monthly trend counting companies instead of complaints: February 2019 displayed 68 instead of 147.

## Analysis

The complaint-level flag combines two conditions: a late response or a narrative containing at least 300 words. I separated these conditions and compared response timeliness across categories.

| Flag trigger | Complaints |
|---|---:|
| Long narrative only | 246 |
| Late response only | 13 |
| Both | 8 |
| **Total flagged** | **267** |

## Findings

**The flag primarily captures narrative length.**
Long narratives account for 254 of the 267 flagged complaints - 95.1%. Word count does not establish severity, and its relationship with review effort has not been tested.

**Late responses concentrate in debt collection and mortgages.**
Together, these categories represent approximately 26% of complaints but account for 12 of the 21 late responses (57.1%). Mortgages have the highest observed late-response rate, at 5.5% (5 of 91), compared with 2.1% overall.

**Company risk rankings are sensitive to small counts.**
In the separate company-level scoring model, 10 of the 16 companies assigned to the High risk band have only one complaint. These rankings need a visible sample-size qualification.

## Recommendations

1. **Separate timeliness from narrative length.** Report late-response counts and rates against the project-defined 95% timeliness target. Present long narratives as a potential workload indicator, pending validation against actual review effort.
2. **Begin the timeliness investigation with the 12 late cases in debt collection and mortgages.** Review their circumstances before recommending process changes.
3. **Qualify company comparisons by complaint count.** Display the denominator beside each score and mark low-volume results as insufficient evidence for reliable ranking.

## Limitations

- Findings describe this U.S. complaint sample; they do not establish performance across the wider industry.
- Small late-response counts limit comparisons between categories.
- The 300-word threshold is an unvalidated project assumption.
- Complaint volumes are not adjusted for company size or customer exposure.
- Uneven time coverage limits trend interpretation, and the single submission channel prevents channel comparisons.
- Using timeliness and narrative length to explain a flag defined by those same variables creates circular analysis; it does not identify independent risk drivers.

Supporting documentation: [Risk-scoring logic](risk_scoring_logic.md) · [KPI definitions](dax_measure_library.md) · [Report test cases](report_test_cases.md) · [Data-quality controls](data_quality_governance.md)
