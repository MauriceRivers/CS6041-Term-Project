"""Create SVG charts from the CSV data without third-party libraries."""
import csv
import html
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent


def make_chart(name, rows):
    """Create one simple SVG line chart for an experiment case."""
    width, height = 800, 460
    left, top, right, bottom = 90, 55, 35, 75
    plot_w, plot_h = width - left - right, height - top - bottom
    max_x = max(int(r["n"]) for r in rows)
    max_y = max(float(r["median_ms"]) for r in rows) or 1

    def x_pos(r):
        return left + int(r["n"]) / max_x * plot_w

    def y_pos(r):
        return top + plot_h - float(r["median_ms"]) / max_y * plot_h

    points = " ".join(f"{x_pos(r):.1f},{y_pos(r):.1f}" for r in rows)
    ticks = []
    for i in range(5):
        val = max_y * i / 4
        y = top + plot_h * (1 - i / 4)
        ticks.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left+plot_w}" y2="{y:.1f}" stroke="#dddddd"/>')
        ticks.append(f'<text x="{left-10}" y="{y+5:.1f}" text-anchor="end" font-size="13">{val:.4g}</text>')
    circles = "".join(f'<circle cx="{x_pos(r):.1f}" cy="{y_pos(r):.1f}" r="4" fill="#155e9a"/>' for r in rows)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="white"/>
<text x="{width/2}" y="28" text-anchor="middle" font-size="20" font-family="Arial">{html.escape(name.replace("_", " ").title())}</text>
<g font-family="Arial" fill="#222">{"".join(ticks)}
<line x1="{left}" y1="{top}" x2="{left}" y2="{top+plot_h}" stroke="#333"/>
<line x1="{left}" y1="{top+plot_h}" x2="{left+plot_w}" y2="{top+plot_h}" stroke="#333"/>
<polyline points="{points}" fill="none" stroke="#155e9a" stroke-width="2.5"/>{circles}
<text x="{width/2}" y="{height-20}" text-anchor="middle" font-size="15">Number of a characters (n)</text>
<text x="22" y="{height/2}" text-anchor="middle" transform="rotate(-90 22 {height/2})" font-size="15">Median matching time (ms)</text>
<text x="{left}" y="{top+plot_h+22}" font-size="12">0</text>
<text x="{left+plot_w}" y="{top+plot_h+22}" text-anchor="end" font-size="12">{max_x}</text>
</g></svg>'''
    path = BASE / "results" / f"{name}.svg"
    path.write_text(svg, encoding="utf-8")
    print("Created:", path)


def main():
    source = BASE / "results" / "timings.csv"
    if not source.exists():
        print("First run: python regex_experiment.py")
        return
    groups = defaultdict(list)
    with source.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            groups[row["case"]].append(row)
    for name, rows in groups.items():
        make_chart(name, rows)


if __name__ == "__main__":
    main()
