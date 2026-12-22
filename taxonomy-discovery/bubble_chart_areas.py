"""Simpler bubble chart of the 2026 taxonomy: one bubble per area (14), in one column per part (6).

Same data as `bubble_chart_combined.py --from-db` (sources the pipeline classified into each agenda, each source counted
once in its best-fitting agenda), summed per area. Bubble area is proportional to the area's sources. Free (no LLM calls).

    uv run python bubble_chart_areas.py   # writes results/area-bubbles.png
"""

import re

import matplotlib.pyplot as plt
from matplotlib.patches import Circle

import bubble_chart_combined as combined

OUT = combined.HERE / "results" / "area-bubbles.png"
INK, MUTED, SURFACE = combined.INK, combined.MUTED, combined.SURFACE

# Layout in inches (the axes use 1 data unit = 1 inch)
COL_W = 3.1          # width of one part's column
R_MAX = 1.0          # radius of the largest bubble
HEAD_H = 1.35        # part heading, its source count and the coloured rule
LABEL_H = 1.1        # area name (up to 2 lines) and its agenda count, under a bubble
GAP = 0.35           # space between one area's label and the next bubble
TOP_PAD = 0.2        # space above the part headings


def wrap(text: str, width: int) -> str:
    return "\n".join(combined.wrap(text, width))


def strip_number(name: str) -> str:
    return re.sub(r"^[IVX]+\.\s*|^\d+(\.\d+)?\.?\s*", "", name)


def main() -> None:
    combined.use_classified_counts()
    areas_by_part = {
        p: [(strip_number(area), sum(a[2] for a in agendas), len(agendas)) for area, agendas in areas]
        for p, areas in combined.TAXONOMY.items()
    }
    biggest = max(n for areas in areas_by_part.values() for _, n, _ in areas)
    k = R_MAX / biggest ** 0.5

    def part_height(p: int) -> float:
        return HEAD_H + sum(2 * k * n ** 0.5 + LABEL_H + GAP for _, n, _ in areas_by_part[p])

    columns = combined.COLUMNS  # parts IV and V are one area each and share a column
    height = TOP_PAD + max(sum(part_height(p) for p in col) for col in columns)
    width = COL_W * len(columns)
    fig = plt.figure(figsize=(width, height), facecolor=SURFACE)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")

    total = sum(n for areas in areas_by_part.values() for _, n, _ in areas)

    for c, col in enumerate(columns):
        x0, y = c * COL_W, height - TOP_PAD
        cx = x0 + COL_W / 2
        for p in col:
            part, colour = combined.PARTS[p]
            part_name = strip_number(part)
            ax.text(x0 + 0.15, y, wrap(part_name, 17), ha="left", va="top", fontsize=20, fontweight="bold",
                    color=INK, linespacing=1.1)
            y -= 0.88
            ax.plot([x0 + 0.15, x0 + COL_W - 0.2], [y, y], color=colour, linewidth=4, solid_capstyle="round")
            y -= HEAD_H - 0.88
            for name, n, n_agendas in areas_by_part[p]:
                r = k * n ** 0.5
                cy = y - r
                ax.add_patch(Circle((cx, cy), r, facecolor=colour, alpha=0.28, edgecolor="none"))
                ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor=colour, linewidth=2.5))
                ax.text(cx, cy, str(n), ha="center", va="center", fontsize=26, fontweight="bold", color=INK)
                y = cy - r - 0.12
                agendas = f"{n_agendas} agenda" + ("s" if n_agendas > 1 else "")
                # A part that is a single area of the same name doesn't repeat the name under its bubble
                if name.lower() != part_name.lower():
                    label = wrap(name, 19)
                    ax.text(cx, y, label, ha="center", va="top", fontsize=18, fontweight="bold", color=INK,
                            linespacing=1.1)
                    y_agendas = y - 0.33 * (label.count("\n") + 1) - 0.05
                else:
                    y_agendas = y
                ax.text(cx, y_agendas, agendas, ha="center", va="top", fontsize=16, color=MUTED)
                y -= LABEL_H + GAP
            y -= 0.25  # space before the next part in the same column

    OUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUT, dpi=150, facecolor=fig.get_facecolor())
    print(f"Wrote {OUT}  ({total} sources)")


if __name__ == "__main__":
    main()
