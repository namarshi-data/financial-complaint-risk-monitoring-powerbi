# Case Study: Is "High Risk" Pointing Reviewers to the Right Complaints?

**Project:** Financial Complaint Analytics & Risk Monitoring (Power BI) · **Data:** 996 complaints, 245 companies, 2015–2021

## 1. Business question

A complaint operations manager needs to decide where reviewers should spend their time. The report flags **267 complaints (26.8%) as "high risk"**. Before acting on that number, the question is: **what is the flag measuring, and where are the timeliness problems?**

## 2. Data checks

- **Records:** 996 rows, 996 unique complaint IDs, 245 companies.
- **Categories:** 11 source category labels standardized to 10 reporting categories.
- **Missing values:** 7 complaints (0.7%) have no state. They're kept as "Unknown" so the gap stays visible.
- **Coverage gaps:** every complaint was submitted online, so channels can't be compared. 75% arrived in 2019, so year-on-year trends aren't reliable.
- **Report testing:** 12 test cases checked against values recalculated in Python. They caught four defects, now fixed. For example, the monthly trend was counting companies instead of complaints (February 2019 showed 68, not 147).

## 3. Analysis

The high-risk flag is a complaint answered late **or** a narrative of 300+ words. I broke the 267 flagged complaints down by which rule triggered them, then compared late-response rates by category.

| What triggered the flag | Complaints |
|---|---:|
| 300+ word narrative only | 246 |
| Late response only | 13 |
| Both | 8 |
| **Flagged as high risk** | **267** |

## 4. Finding

- **The flag mostly measures how much people wrote.** 254 of the 267 flags (95%) involve a long narrative, and only 21 involve a late response. Narrative length suggests a case will take longer to review; it isn't a service failure.
- **The timeliness problem is small and concentrated.** 21 complaints (2.1%) were answered late. Debt collection and mortgages are 26% of complaints but 12 of the 21 late responses (57%). Mortgages run late most often (5 of 91, or 5.5%). Credit reporting, the largest category at 42.6% of complaints, runs late only 0.7% of the time.
- **Late doesn't mean ignored.** 20 of the 21 late complaints were still closed with a response; only one received no timely response at all.

## 5. Recommendation

1. **Report the two signals separately.** Track late responses as a service KPI against the 95% timeliness target. Track long narratives as a workload indicator for triage and staffing.
2. **Start the timeliness review with debt collection and mortgages.** That's 12 late cases to read in full, rather than 267 mixed ones.
3. **Set a minimum volume before ranking companies.** 10 of the 16 companies in the High risk band have a single complaint.

## 6. Limitations

- **Small counts:** category late rates rest on very few cases (mortgages: 5 of 91). They show where to look first, not proven differences.
- **Untested threshold:** the 300-word cut-off is a project assumption. It hasn't been checked against actual review time or outcomes.
- **No size adjustment:** the sample is U.S. complaint data and isn't adjusted for company size, so high volume doesn't by itself mean poor service.
- **Circular drivers:** Key Influencers will always surface timeliness and narrative length, because they define the flag. They aren't independently discovered risk drivers.

Supporting detail: [risk-scoring logic](risk_scoring_logic.md) · [KPI definitions](dax_measure_library.md) · [report test cases](report_test_cases.md) · [data-quality controls](data_quality_governance.md)
