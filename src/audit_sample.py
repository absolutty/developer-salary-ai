"""Reproduce the 2024 survey availability counts using Python's standard library."""

import csv
import sys
from collections import Counter

from survey2024 import COUNTRIES, GROUPS, ITEMS, country_responses, employment_group, response_measures


METRICS = (
    "all_responses", "all_positive_pay", "professional", "professional_positive_pay",
    "working_professional_positive_pay", "with_experience", "with_role",
    "ai_use_answered", "current_users", "current_non_users", "ai_use_missing",
    "non_users_with_products", "non_users_with_any_ai_followup",
    *ITEMS, "complete_product_items", "complete_task_items",
    *(f"product_{group}" for group in GROUPS),
    *(f"task_{group}" for group in GROUPS),
    *(f"product_{group}_{band}" for group in ("full_time", "freelance")
      for band in ("under_5", "5_to_14", "15_plus")),
)


def main():
    counts = {country: Counter() for country in COUNTRIES}
    for row in country_responses():
        group = employment_group(row["Employment"])
        counts[row["Country"]].update(response_measures(row, group))

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["measure", *COUNTRIES, "Total"])
    for metric in METRICS:
        values = [counts[country][metric] for country in COUNTRIES]
        writer.writerow([metric, *values, sum(values)])


if __name__ == "__main__":
    main()
