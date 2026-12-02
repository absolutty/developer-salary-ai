# AI tool use and annual compensation among professional developers

## Aim and motivation

We ask whether professional developers who report greater engagement with AI tools also report higher annual compensation, and whether that association varies with experience or employment status. We use the 2024 Stack Overflow Developer Survey for a cross-sectional study of respondents in Czechia, Slovakia, Poland and Hungary. [Stack Overflow, AI](https://survey.stackoverflow.co/2024/ai) · [Stack Overflow, Work](https://survey.stackoverflow.co/2024/work)

In three randomized field experiments, Cui and colleagues found that access to an AI coding assistant increased the number of tasks developers completed on average. Less experienced developers showed larger productivity gains. Whether an experience gradient also appears in compensation is a separate empirical question. Pay depends in part on the role and labor market in which a developer works. Stack Overflow’s analysis of its earlier surveys illustrates how compensation varies across roles and countries. [Cui et al., *Management Science* (2026)](https://doi.org/10.1287/mnsc.2025.00535) · [Stack Overflow, analysis of developer compensation (2023)](https://stackoverflow.blog/2023/05/15/stories-from-our-survey-salary-in-the-time-of-pandemic/)

Employment status may matter because a freelancer’s annual earnings depend on securing contracts as well as completing work. Hui, Reshef and Zhou found short-term earnings declines among freelancers in occupations more exposed to generative AI on one online platform. Their study measured occupational exposure. Our survey measures developers’ own reported engagement, so the direction of the freelancer comparison remains an open question. [Hui, Reshef & Zhou, *Organization Science* (2024)](https://doi.org/10.1287/orsc.2023.18441)

## Research questions and hypotheses

The primary comparison is the percentage difference in annual compensation associated with a one-standard-deviation increase in the proposed AI index among respondents for whom that index is defined. The comparisons below account for country, developer role, professional experience and employment status.

| Research question | Null hypothesis | Alternative hypothesis and expected direction |
| --- | --- | --- |
| **RQ1 · Overall association.** Among comparable developers, how does annual compensation vary with the AI index? | H0₁. The adjusted association is zero. | H1₁. The association differs from zero. We expect higher compensation at higher index values. |
| **RQ2 · Professional experience.** Does the index–compensation association vary with years of professional coding experience? | H0₂. The index slope is constant across years of experience. | H1₂. The slope varies with experience. We expect the association to be more positive earlier in a developer’s career. |
| **RQ3 · Employment status.** Does the index–compensation association differ between freelancers and full-time employees? | H0₃. The two groups have equal index slopes. | H1₃. The slopes differ. The team’s working expectation is a more positive slope among freelancers. |

## Sample selection

The survey includes 2,892 respondents living in Czechia, Slovakia, Poland or Hungary. Of these, 2,239 identified as professional developers. We retained one row per respondent who reported positive annual compensation in USD, employee or freelance work, professional coding experience, a primary role and current AI-use status. Open-ended experience categories count as observed. The resulting sample contains **1,023 developers**, including 689 current AI users and 334 current non-users. Both explicit “No” answers count as current non-use, including plans to start using AI.

For **RQ1 and RQ2**, 649 of the 689 current users reported all three inputs for the product-based index, covering trust in AI output, benefits they hope to achieve and named products used regularly in the past year. Each respondent counts once per question, including multi-select questions. Blank fields and the survey marker `NA` indicate missing responses. Using current workflow tasks as the third input yields an overlapping sample of 651. [Data dictionary](data-dictionary.md)

For **RQ3**, 512 of the 649 product-eligible respondents fall into the two comparison groups. They comprise 390 full-time employees without freelance status and 122 freelancers or independent contractors, including self-employed respondents, without employee status. The other 99 reported both employee and freelance work, and 38 reported part-time employment only among the work categories. We pool all four countries and adjust for residence. Hungary contributes only five freelancers to this comparison, so country-specific results are descriptive. [Counts by country and employment group](sample-counts.csv)

## What the variables measure

| Variable | Proposed measure and interpretation |
| --- | --- |
| Annual compensation | Use the survey’s USD-converted annual compensation field (`ConvertedCompYearly` in the project notes). It covers gross compensation including bonuses and perks. Hourly workers estimate an annual equivalent. Report amounts in USD and use positive amounts for log-scale comparisons. [2024 compensation question](https://survey.stackoverflow.co/2024/work) |
| AI engagement | The proposed `AI_Index` combines several responses. In the 2024 survey, trust concerns the accuracy of AI output, benefits are outcomes respondents **hope** to achieve, and the workflow question asks which **tasks** involve AI. The technology section separately asks which named products respondents used regularly over the past year. Use named products for the primary breadth measure and document what a higher score means before examining compensation. [2024 AI questions](https://survey.stackoverflow.co/2024/ai) · [2024 technology questions](https://survey.stackoverflow.co/2024/technology) |
| Current AI use | Retain the direct question about current use. It supports a separate comparison between current users and explicit non-users, including respondents who only plan future use. Keep missing answers distinct. A non-user whose follow-up question was skipped has no observed engagement score. [2024 AI usage question](https://survey.stackoverflow.co/2024/ai) |
| Experience and developer role | Use years of **professional** coding experience (`YearsCodePro`) as a continuous measure and primary developer role (`DevType`) to account for occupational differences. A year of experience gives RQ2 a common unit without imposing an arbitrary junior/senior cutoff. |
| Employment status and country | Use `Employment` to distinguish full-time employees from independent contractors, freelancers or self-employed respondents. The 2024 item allows multiple selections. Preserve mixed statuses and omit them from the two-group contrast in RQ3. Use country of residence (`Country`) to compare developers within national labor markets. [2024 employment question](https://survey.stackoverflow.co/2024/work) |

## Analysis and interpretation

For RQ1, fit an ordinary least-squares model of log annual compensation with the standardized index and the four adjustment variables above. For an index coefficient *b*, report the adjusted percentage difference in geometric mean compensation as 100 × (exp(*b*) − 1), with a 95% confidence interval. For RQ2 and RQ3, add the index-by-experience and index-by-employment interactions in separate models, retaining their main effects. Test each interaction directly. Two subgroup estimates can have different p-values even when the difference between their slopes is small. Use two-sided tests and report the two secondary interaction tests with a Holm adjustment.

Finalize the scoring rule before examining compensation differences. Check the index range within each group before estimating interactions, and report group counts and uncertainty alongside the estimates.

Participation and reporting of compensation are voluntary. Recruitment through Stack Overflow channels favors developers who encounter those invitations. Employer AI policies, working hours and client mix may relate to both tool use and pay. A respondent’s current tool use may also postdate their pay agreement. Interpret the estimates as associations among the surveyed developers. [2024 survey methodology](https://survey.stackoverflow.co/2024/methodology) · [2024 compensation question](https://survey.stackoverflow.co/2024/work)
