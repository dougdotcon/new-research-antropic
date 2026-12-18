"""Sensitivity checks on published aggregate counts. No individual records."""
import csv
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def min_label_flips(m_in, p_in, m_out, p_out):
    """Minimum helpful relabelings to erase a traced-share difference."""
    if min(m_in, p_in, m_out, p_out) < 0 or min(m_in+p_in, m_out+p_out) == 0:
        raise ValueError("Use nonnegative counts and positive group totals")
    n, k = m_in+p_in, m_out+p_out
    # Flips in the opposite directions cannot help reach the target.
    return min((x+y, x, y) for x in range(m_in+1) for y in range(p_out+1)
               if F(m_in-x, n) <= F(m_out+y, k))


def scaled_gain(added_slope, recovered_percent):
    """Linear rescaling of a reported recovery percentage."""
    return F(added_slope) * F(recovered_percent) / 100


def rows():
    for paternal_inside in range(5):
        total, inside_flips, outside_flips = min_label_flips(41, paternal_inside, 107, 244)
        yield (paternal_inside, total, inside_flips, outside_flips)


def ci_contains(low, high, value):
    if low > high:
        raise ValueError("Invalid interval")
    return low <= value <= high


if __name__ == "__main__":
    with (ROOT / "label_flips_026.csv").open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(("inside_paternal", "minimum_flips", "inside_m_to_p", "outside_p_to_m"))
        out.writerows(rows())
