"""Normalize published CC233 report summaries to a fixed reference value."""
from fractions import Fraction as F
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent


def normalize(estimate, lower, upper, reference):
    estimate, lower, upper, reference = map(F, (estimate, lower, upper, reference))
    if reference <= 0 or not lower <= estimate <= upper:
        raise ValueError("Use a positive reference and an ordered interval.")
    return tuple(v / reference for v in (estimate, lower, upper))


def result():
    # Reported values, not participant-level data.
    ratios = normalize("0.011", "-0.048", "0.090", "0.48")
    return dict(zip(("estimate", "lower", "upper"), ratios))


if __name__ == "__main__":
    with (ROOT / "cc233_reference_ratios.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("quantity", "exact_ratio", "percent_of_fixed_reference"))
        for key, value in result().items():
            writer.writerow((key, str(value), f"{float(value * 100):.6f}"))
