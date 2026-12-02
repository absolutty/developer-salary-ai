"""Build the respondent-level analytic dataset from the pinned 2024 survey."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from survey2024 import ITEMS, ROOT, country_responses, employment_group, present, response_measures


OUTPUT = ROOT / "data/processed/developers_2024.csv"
SOURCE_FIELDS = (
    "ResponseId", "Country", "ConvertedCompYearly", "YearsCodePro", "DevType",
    "Employment", "AISelect", *ITEMS.values(),
)
DERIVED_FIELDS = (
    "years_pro_numeric", "employment_group", "current_ai_user",
    "eligible_product_index", "eligible_task_index", "eligible_rq3",
)


def numeric_experience(value):
    if value == "Less than 1 year":
        return 0.5
    if value == "More than 50 years":
        return None
    return int(value)


def prepared_responses():
    seen = set()
    for row in country_responses():
        group = employment_group(row["Employment"])
        measures = set(response_measures(row, group))
        if "ai_use_answered" not in measures:
            continue
        response_id = row["ResponseId"]
        if not present(response_id) or response_id in seen:
            raise ValueError(f"Missing or duplicate ResponseId: {response_id!r}")
        seen.add(response_id)
        cleaned = {k: row[k] if present(row[k]) else None for k in SOURCE_FIELDS}
        product_eligible = "complete_product_items" in measures
        cleaned.update(
            years_pro_numeric=numeric_experience(row["YearsCodePro"]),
            employment_group=group,
            current_ai_user=int("current_users" in measures),
            eligible_product_index=int(product_eligible),
            eligible_task_index=int("complete_task_items" in measures),
            eligible_rq3=int(product_eligible and group in ("full_time", "freelance")),
        )
        yield cleaned


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT.parent) as work_dir:
        temporary = Path(work_dir) / OUTPUT.name
        with temporary.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream, fieldnames=SOURCE_FIELDS + DERIVED_FIELDS, lineterminator="\n"
            )
            writer.writeheader()
            writer.writerows(prepared_responses())
        temporary.replace(OUTPUT)
    print(f"Created {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
