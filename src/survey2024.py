"""Source, sample selection and cohort definitions for the 2024 survey."""

import csv
import gzip
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/2024/results.csv"
SHA256 = "7f2c2dbf6989d00b80a7351de4bb3af4b52b21cc52d5c947891bbc4f4e5cbe49"
COUNTRIES = ("Czech Republic", "Slovakia", "Poland", "Hungary")
NON_USERS = {"No, but I plan to soon", "No, and I don't plan to"}
ITEMS = {
    "trust": "AIAcc",
    "benefits": "AIBen",
    "products": "AISearchDevHaveWorkedWith",
    "tasks": "AIToolCurrently Using",
}
GROUPS = ("full_time", "freelance", "mixed", "other_working")


def present(value):
    return value.strip() not in {"", "NA"}


def employment_group(value):
    statuses = set(value.split(";"))
    full = "Employed, full-time" in statuses
    part = "Employed, part-time" in statuses
    contractor = "Independent contractor, freelancer, or self-employed" in statuses
    if contractor and (full or part):
        return "mixed"
    if contractor:
        return "freelance"
    if full:
        return "full_time"
    if part:
        return "other_working"
    return None


def experience_band(value):
    if value == "Less than 1 year":
        return "under_5"
    if value == "More than 50 years":
        return "15_plus"
    years = int(value)
    if years < 5:
        return "under_5"
    if years < 15:
        return "5_to_14"
    return "15_plus"


def response_measures(row, group):
    """Yield the audit measures this response belongs to, in selection order."""
    yield "all_responses"
    amount = row["ConvertedCompYearly"]
    paid = present(amount) and float(amount) > 0
    if paid:
        yield "all_positive_pay"
    if row["MainBranch"] != "I am a developer by profession":
        return
    yield "professional"
    if not paid:
        return
    yield "professional_positive_pay"
    if group is None:
        return
    yield "working_professional_positive_pay"
    if not present(row["YearsCodePro"]):
        return
    yield "with_experience"
    if not present(row["DevType"]):
        return
    yield "with_role"
    use = row["AISelect"]
    if not present(use):
        yield "ai_use_missing"
        return
    yield "ai_use_answered"
    if use in NON_USERS:
        yield "current_non_users"
        if present(row[ITEMS["products"]]):
            yield "non_users_with_products"
        followups = ("trust", "benefits", "tasks")
        if any(present(row[ITEMS[item]]) for item in followups):
            yield "non_users_with_any_ai_followup"
        return
    if use != "Yes":
        raise ValueError(f"Unknown AI use response: {use!r}")
    yield "current_users"
    answered = {item for item, field in ITEMS.items() if present(row[field])}
    yield from answered
    if {"trust", "benefits", "products"} <= answered:
        yield "complete_product_items"
        yield f"product_{group}"
        if group in ("full_time", "freelance"):
            band = experience_band(row["YearsCodePro"])
            yield f"product_{group}_{band}"
    if {"trust", "benefits", "tasks"} <= answered:
        yield "complete_task_items"
        yield f"task_{group}"


def country_responses():
    """Read the pinned export and yield responses from the four study countries."""
    archive = SOURCE.with_suffix(".csv.gz")
    if archive.is_file():
        path, open_source = archive, gzip.open
    elif SOURCE.is_file():
        path, open_source = SOURCE, open
    else:
        raise SystemExit("Missing survey data. Restore data/raw/2024/results.csv.gz from Git.")
    digest = hashlib.sha256()
    with open_source(path, "rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != SHA256:
        raise SystemExit("Unexpected results.csv checksum. Use the 2024 revision in README.md.")

    with open_source(path, "rt", encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if row["Country"] in COUNTRIES:
                yield row
