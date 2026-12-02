# AI tool use and developer compensation

This team project uses the 2024 Stack Overflow Developer Survey to study how AI engagement relates to annual compensation in Czechia, Slovakia, Poland and Hungary.

- [Research design](docs/research-design.md) defines the questions, hypotheses and planned comparisons.
  See [Sample selection](docs/research-design.md#sample-selection) for the eligibility criteria and group sizes.
- [Country counts](docs/sample-counts.csv) gives the full selection table, including item availability and employment groups.
- [Data dictionary](docs/data-dictionary.md) explains every output column, the handling of missing responses and how the analysis groups are defined.

## Use the analysis dataset

After cloning the repository, open [the analysis dataset](data/processed/developers_2024.csv). It contains one row per eligible respondent. The [full survey responses](data/raw/2024/results.csv.gz), [question schema](data/raw/2024/schema.csv) and [questionnaire](data/raw/2024/survey.pdf) are also included.

To regenerate the analysis dataset from the repository root, run the following command with Python 3.8 or later. Both scripts read the compressed CSV directly and verify the SHA-256 digest of its decompressed contents using the Python standard library.

```sh
python3 src/prepare_data.py
```

Use the following filters before constructing the AI index or fitting models.

| Analysis | Filter | Expected rows |
| --- | --- | ---: |
| Current AI use and compensation | All rows, grouped by `current_ai_user` | 1,023 |
| Product-based index and compensation, including the experience interaction (RQ1–RQ2) | `eligible_product_index == 1` | 649 |
| Freelance versus full-time interaction (RQ3) | `eligible_rq3 == 1`, grouped by `employment_group` | 512 |
| Alternative index based on workflow tasks | `eligible_task_index == 1` | 651 |

For model prediction, use the index items listed in the dictionary and estimate any data-dependent index weights on training data. The eligibility flags select rows and should stay out of the predictor matrix.

## Reproduce the sample audit

Run `python3 src/audit_sample.py` to print the country counts as CSV. To compare them with the version in Git, run `python3 src/audit_sample.py | diff - docs/sample-counts.csv` in a POSIX shell. An empty diff means the counts match.

## Visualize the study sample

![Six stages from the four-country survey sample to the employment comparison](docs/figures/sample-selection.png)

![Full-time employee and freelancer counts by country among respondents eligible for RQ3](docs/figures/employment-by-country.png)

The first figure shows nested samples. Of the 1,023 developers eligible for the current-use comparison, 689 currently use AI and 649 have the three product-index inputs. The employment comparison includes 512 of these 649 developers. The second figure shows how many respondents each country contributes to that comparison. Only five freelancers in Hungary qualify.

Both figures use the absolute counts in [the audit table](docs/sample-counts.csv). To regenerate them in PyCharm, run **3. plot sample** using the project interpreter. On a fresh checkout, install Matplotlib in that interpreter first. The terminal equivalent is:

```sh
python3 -m pip install "matplotlib>=3.7,<4"
python3 src/plot_sample.py
```

The source is the Stack Overflow Developer Survey 2024. The bundled responses and the derived analytic dataset are available under the Open Database License (ODbL) 1.0. [Pinned source files](https://github.com/StackExchange/Survey/tree/ff9aef06f3eb182b4b3767a8ad4da1a5bd63abb0/packages/archive/2024) · [Survey methodology](https://survey.stackoverflow.co/2024/methodology) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
