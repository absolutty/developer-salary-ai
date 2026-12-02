"""Draw the sample selection and RQ3 group sizes from the published audit table."""

import csv

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import StrMethodFormatter

from survey2024 import COUNTRIES, ROOT


FIGURES = ROOT / "docs/figures"
INK = "#203447"
BLUE = "#346587"
ORANGE = "#B55B24"


def chart(title, subtitle, left):
    fig = Figure(figsize=(9, 5.2), facecolor="white")
    FigureCanvasAgg(fig)
    ax = fig.subplots()
    fig.subplots_adjust(left=left, right=0.93, top=0.76, bottom=0.20)
    fig.text(0.04, 0.91, title, size=20, weight="bold", color=INK)
    fig.text(0.04, 0.84, subtitle, size=11, color=INK)
    fig.text(0.04, 0.045, "Source: Stack Overflow Developer Survey 2024", size=9, color=INK)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#DBE2E6", linewidth=0.7)
    ax.tick_params(axis="both", length=0, labelcolor=INK, labelsize=10, pad=6)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.set_xlabel("Respondents", color=INK, labelpad=8)
    return fig, ax


def selection_figure(counts):
    stages = [
        ("All four-country responses", counts["all_responses"]["Total"]),
        ("Professional developers", counts["professional"]["Total"]),
        ("Eligible for AI-use comparison", counts["ai_use_answered"]["Total"]),
        ("Current AI users", counts["current_users"]["Total"]),
        ("Complete product-index inputs", counts["complete_product_items"]["Total"]),
        ("Eligible for employment comparison", counts["product_full_time"]["Total"]
         + counts["product_freelance"]["Total"]),
    ]
    labels, values = zip(*stages)
    fig, ax = chart("How the study sample was selected",
                    "Czechia, Slovakia, Poland and Hungary. Each row is a subset of the one above.", 0.33)
    bars = ax.barh(labels, values, height=0.58, color=BLUE)
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.13)
    ax.bar_label(bars, labels=[f"{v:,}" for v in values], padding=5, color=INK)
    return fig


def employment_figure(counts):
    employees = counts["product_full_time"]
    freelancers = counts["product_freelance"]
    countries = sorted(COUNTRIES, key=lambda c: employees[c] + freelancers[c], reverse=True)
    labels = ["Czechia" if c == "Czech Republic" else c for c in countries]
    fig, ax = chart("Employment groups by country",
                    "Current AI users with complete product-index inputs, eligible for RQ3.", 0.16)
    for group, values, offset, color in [
        ("Full-time employees", employees, -0.18, BLUE),
        ("Freelancers", freelancers, 0.18, ORANGE),
    ]:
        positions = [i + offset for i in range(len(countries))]
        bars = ax.barh(positions, [values[c] for c in countries], height=0.29,
                       color=color, label=f"{group} (n = {values['Total']:,})")
        ax.bar_label(bars, padding=4, color=INK)
    ax.set_yticks(range(len(labels)), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, max(max(employees[c], freelancers[c]) for c in countries) * 1.12)
    ax.legend(loc="lower right", frameon=False, labelcolor=INK)
    return fig


def main():
    with (ROOT / "docs/sample-counts.csv").open(newline="", encoding="utf-8") as source:
        counts = {}
        for row in csv.DictReader(source):
            measure = row.pop("measure")
            counts[measure] = {country: int(value) for country, value in row.items()}
    FIGURES.mkdir(parents=True, exist_ok=True)
    for name, figure in [("sample-selection", selection_figure(counts)),
                         ("employment-by-country", employment_figure(counts))]:
        path = FIGURES / f"{name}.png"
        figure.savefig(path, dpi=220)
        print(f"Created {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
