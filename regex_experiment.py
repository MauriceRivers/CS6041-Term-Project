"""CS 6041 Track B: Regular-expression matching performance experiment.

Run: python regex_experiment.py
Uses only the Python standard library.
"""
import csv
import re
import statistics
import time
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "results"
REPEATS = 7
# Keep potentially exponential tests small so the program finishes promptly.
CASES = [
    ("literal_match", r"a+b", lambda n: "a" * n + "b", [10, 100, 1000, 5000, 10000]),
    ("literal_failure", r"a+b", lambda n: "a" * n + "c", [10, 100, 1000, 5000, 10000]),
    ("nested_quantifier_failure", r"(a+)+$", lambda n: "a" * n + "!", list(range(4, 19, 2))),
    ("alternation_failure", r"(a|aa)+$", lambda n: "a" * n + "!", list(range(4, 25, 4))),
]


def measure(pattern, text):
    """Return median nanoseconds for fullmatch across repeated runs."""
    samples = []
    matched = False
    for _ in range(REPEATS):
        start = time.perf_counter_ns()
        matched = pattern.fullmatch(text) is not None
        samples.append(time.perf_counter_ns() - start)
    return statistics.median(samples), matched


def main():
    """Run all cases, save CSV results, and print a short summary."""
    OUTPUT.mkdir(exist_ok=True)
    rows = []
    for name, expression, make_text, lengths in CASES:
        compiled = re.compile(expression)
        print(f"\n{name}: {expression}")
        for n in lengths:
            text = make_text(n)
            median_ns, matched = measure(compiled, text)
            row = {"case": name, "pattern": expression, "n": n,
                   "input_length": len(text), "median_ns": median_ns,
                   "median_ms": round(median_ns / 1_000_000, 6),
                   "matched": matched, "repeats": REPEATS}
            rows.append(row)
            print(f"  n={n:5d}  median={row['median_ms']:.6f} ms  matched={matched}")
    path = OUTPUT / "timings.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved {len(rows)} measurements to {path}")
    print("Run python plot_results.py to generate the SVG graphs.")


if __name__ == "__main__":
    main()
