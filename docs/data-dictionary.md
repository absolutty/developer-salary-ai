# Analytic dataset dictionary

`data/processed/developers_2024.csv` contains one row per working professional developer in the four study countries who reported positive annual compensation, professional experience, a primary role and current AI-use status. All 1,023 rows are eligible for the current-user comparison. The index and employment comparisons use the flags below. [Sample selection](research-design.md#sample-selection)

The file is UTF-8 CSV with a header. Read it with a CSV parser because some response labels contain commas. Within multi-select fields, split the parsed value on a semicolon. An empty field represents an unobserved value. The preparation script maps both the source marker `NA` and an empty source field to this representation.

## Fields from the 2024 survey

| Column | Type | Meaning and use |
| --- | --- | --- |
| `ResponseId` | Identifier | Unique survey response within this release. Use it to join back to the source export or attach an index score. Exclude it from model predictors. |
| `Country` | Category | Country of residence. The export labels are `Czech Republic`, `Slovakia`, `Poland` and `Hungary`. Use country as an adjustment variable. |
| `ConvertedCompYearly` | Positive number, USD/year | Stack Overflow’s converted annual total compensation, including salary, bonuses and perks before deductions. Hourly workers estimated an annual equivalent. All positive values are retained. The observed range is USD 24–900,000, so document any sensitivity check involving extreme amounts. |
| `YearsCodePro` | Survey category | Years coding professionally, excluding education. Preserves exact year labels and the two open-ended responses. |
| `DevType` | Category | The respondent’s main job role, as selected in the survey. Role labels are preserved for downstream grouping. |
| `Employment` | Multi-select | Original employment statuses. Multiple selections can combine employee and freelance work, or work and study. |
| `AISelect` | Category | Current use of AI in development. Responses are “Yes”, “No, but I plan to soon” and “No, and I don't plan to”. |
| `AIAcc` | Ordered category | Trust in the accuracy of AI output. The scale runs from “Highly distrust” to “Highly trust”, with “Neither trust nor distrust” as an observed middle response. |
| `AIBen` | Multi-select | Benefits the respondent hopes to achieve, such as faster learning or increased productivity. Each selected response is retained, including “Other (please specify):” when recorded. |
| `AISearchDevHaveWorkedWith` | Multi-select | Named AI search or developer products used regularly in the past year. Use this field for the product-based index. |
| `AIToolCurrently Using` | Multi-select | Development tasks for which the respondent currently uses AI, such as writing code or testing. Use this field for the alternative task-based index. The space in the column name is part of the survey export. |

Use the pinned questionnaire for the full option lists and the question schema for the wording. The source export supplies the converted USD field alongside the questionnaire responses. [2024 source files](https://github.com/StackExchange/Survey/tree/ff9aef06f3eb182b4b3767a8ad4da1a5bd63abb0/packages/archive/2024)

## Derived fields

| Column | Values | Construction |
| --- | --- | --- |
| `years_pro_numeric` | Years | Exact year responses become integers. “Less than 1 year” is represented by the interval midpoint, 0.5 (18 respondents). “More than 50 years” would remain empty because its upper bound is unknown (zero respondents in this sample). Use the original label to vary the midpoint in a sensitivity check. |
| `employment_group` | `full_time`, `freelance`, `mixed`, `other_working` | `mixed` combines freelance work with full- or part-time employment. `freelance` covers independent contractors, freelancers and self-employed respondents with neither employee status. Among the remaining respondents, full-time employees are `full_time` and part-time employees are `other_working`. Non-work selections such as student status can coexist with any group. |
| `current_ai_user` | 0 or 1 | 1 for an explicit “Yes” (689 people), 0 for either explicit “No” (334 people). |
| `eligible_product_index` | 0 or 1 | 1 for a current user with observed trust, benefits and named products (649 people). Primary sample for RQ1 and RQ2. |
| `eligible_task_index` | 0 or 1 | 1 for a current user with observed trust, benefits and current workflow tasks (651 people). An alternative definition that overlaps the product sample. |
| `eligible_rq3` | 0 or 1 | 1 for a product-eligible respondent in `full_time` or `freelance` (390 and 122 people respectively). |

For AI follow-ups, consult `AISelect` alongside a blank. All 334 current non-users lack trust, benefit and task responses, while 144 of them reported a named product used in the past year. A blank from a current user also carries no score. The export does not identify an individual’s reason for each blank. Eligibility flags describe availability, and the index author chooses the scoring rule.
