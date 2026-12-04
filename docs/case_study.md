<a href="case_study.pdf"><img src="images/case_study_page.png" alt="Is “High Risk” Sending Complaint Reviewers to the Right Cases?. 254 of 267 flagged complaints involved long narratives; 21 involved late responses. Portfolio case study using 996 public U.S. complaints across 245 companies." width="100%"></a>

[Open the PDF](case_study.pdf) · [Back to the project](../README.md)

<details>
<summary><b>Text version</b></summary>

## Business problem

A complaint operations manager has limited review capacity. A dashboard flags 267 complaints as high risk, but that label combines two different signals: a late response or a narrative containing at least 300 words. Before allocating reviewers, the manager needs to understand whether the flag identifies service failures, potential review workload or both.

## My approach

I separated flagged complaints by the rule that triggered them, compared late-response rates across product categories and checked report calculations against independently recalculated Python values.

## Data checks

996 unique complaint IDs across 245 companies; seven missing state values kept as Unknown; all 996 submitted online, so channels can’t be compared.

## What I found

<img src="images/case_study_chart.png" width="560" alt="Bar chart of 267 flagged complaints by trigger: 246 long narrative only, 8 both, 13 late response only." />

254 of the 267 flagged complaints involved long narratives, while only 21 involved late responses. The combined flag therefore primarily reflected narrative length, whose relationship with review effort had not been validated.

Debt collection and mortgages accounted for 12 of the 21 late responses, despite representing approximately 26% of complaints. Separately, 12 report test cases found four defects, all fixed.

## Decision supported & expected benefit

Complaint operations can investigate the 21 late responses separately while retaining severity review for other complaints. This makes the purpose of each review queue explicit. Correcting February 2019’s count from 68 to 147 also gives management an accurate volume measure for workload discussions.

## Recommended action

Separate response timeliness from narrative length. Use late responses to investigate service performance and treat narrative length as an unvalidated workload indicator. Begin the timeliness investigation with the 12 late debt-collection and mortgage cases.

**How I’d measure it:** track late-response rates over time and validate narrative length against actual handling time before using it for staffing.

## Limitations

This is a small U.S. sample: 750 of the 996 complaints (75%) are from 2019. Category differences rest on few late cases, and the 300-word threshold is a project assumption rather than a validated severity measure. Review time saved was not measured.

</details>
