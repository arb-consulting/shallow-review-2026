"""One bubble chart per part of the 2026 taxonomy: that part's agendas, one column per area.

Same data as `bubble_chart_combined.py --from-db` (sources the pipeline classified into each agenda, each source counted
once in its best-fitting agenda). All six charts share one bubble scale, so sizes compare across charts. A part that is a
single area is split into columns of at most three agendas. Free (no LLM calls).

    uv run python bubble_chart_parts.py   # writes results/part-bubbles-1.png ... part-bubbles-6.png
"""

import re

import matplotlib.pyplot as plt
from matplotlib.patches import Circle

import bubble_chart_combined as combined

OUT_DIR = combined.HERE / "results"
INK, MUTED, SURFACE = combined.INK, combined.MUTED, combined.SURFACE

# Layout in inches (the axes use 1 data unit = 1 inch)
COL_W = 4.25         # width of one column
R_MAX = 0.55         # radius of the largest agenda bubble in any part
BX = 0.65            # bubble centre, from the column's left edge
LX = 1.35            # label start, from the column's left edge
LINE = 0.29          # height of one 17pt label line
LABEL_WRAP = 19      # characters per label line
LABEL_WRAP_WIDE = 22  # same, for one-column parts, which have room to the right
HEAD_WRAP = 23       # characters per area-heading line
HEAD_LINE = 0.32     # height of one 19pt area-heading line
AREA_HEAD = 0.62     # source count and the coloured rule, under the area heading's lines
ROW_GAP = 0.28       # space between agenda rows
MAX_PER_COL = 3      # agendas per column for single-area parts


def strip_number(name: str) -> str:
    return re.sub(r"^[IVX]+\.\s*|^\d+(\.\d+)?\.?\s*", "", name)


def row_height(k: float, n: int, name: str, label_wrap: int) -> float:
    lines = len(combined.wrap(name, label_wrap))
    return max(2 * k * max(n, 1) ** 0.5, LINE * lines + 0.35) + ROW_GAP


def draw_part(p: int, k: float) -> None:
    part, colour = combined.PARTS[p]
    areas = combined.TAXONOMY[p]
    if len(areas) == 1:  # one area: split its agendas into columns with no area heading
        agendas = areas[0][1]
        columns = [(None, agendas[i:i + MAX_PER_COL]) for i in range(0, len(agendas), MAX_PER_COL)]
    else:
        columns = [(strip_number(area), agendas) for area, agendas in areas]

    label_wrap = LABEL_WRAP if len(columns) > 1 else LABEL_WRAP_WIDE

    # Headings in one chart share a height, so the rules line up
    head_h = AREA_HEAD + HEAD_LINE * max(len(combined.wrap(h, HEAD_WRAP)) if h else 0 for h, _ in columns)

    def column_height(head, agendas) -> float:
        return (head_h + 0.05 if head else 0) + sum(row_height(k, a[2], a[1], label_wrap) for a in agendas)

    body_h = max(column_height(h, a) for h, a in columns)
    height, width = body_h + 0.25, max(COL_W * len(columns) + 0.45, 6.4)  # min width: one-column parts
    fig = plt.figure(figsize=(width, height), facecolor=SURFACE)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")

    for c, (head, agendas) in enumerate(columns):
        x0, y = 0.15 + c * COL_W, height - 0.2
        if head:
            head_lines = combined.wrap(head, HEAD_WRAP)
            ax.text(x0, y, "\n".join(head_lines), ha="left", va="top", fontsize=19, fontweight="bold", color=INK,
                    linespacing=1.1)
            ax.text(x0, y - HEAD_LINE * len(head_lines) - 0.05, f"{sum(a[2] for a in agendas)} sources", ha="left",
                    va="top", fontsize=16,
                    color=MUTED)
            ax.plot([x0, x0 + COL_W - 0.35], [y - head_h + 0.16, y - head_h + 0.16], color=colour, linewidth=3.5,
                    solid_capstyle="round")
            y -= head_h + 0.05
        for aid, name, n, _, _ in agendas:
            h = row_height(k, n, name, label_wrap)
            cy = y - (h - ROW_GAP) / 2
            r = k * max(n, 1) ** 0.5
            ax.add_patch(Circle((x0 + BX, cy), r, facecolor=colour, alpha=0.28, edgecolor="none"))
            ax.add_patch(Circle((x0 + BX, cy), r, facecolor="none", edgecolor=colour, linewidth=2.2))
            lines = combined.wrap(name, label_wrap)
            top = cy + (LINE * len(lines) + 0.3) / 2
            ax.text(x0 + LX, top, "\n".join(lines), ha="left", va="top", fontsize=17, fontweight="bold",
                    color=INK, linespacing=1.12)
            ax.text(x0 + LX, top - LINE * len(lines) - 0.05, f"{n} sources", ha="left", va="top", fontsize=15,
                    color=MUTED)
            y -= h

    out = OUT_DIR / f"part-bubbles-{p + 1}.png"
    fig.savefig(out, dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Wrote {out.name}  ({strip_number(part)}: {sum(a[2] for _, ags in areas for a in ags)} sources)")


def main() -> None:
    combined.use_classified_counts()
    biggest = max(a[2] for areas in combined.TAXONOMY.values() for _, ags in areas for a in ags)
    k = R_MAX / biggest ** 0.5
    OUT_DIR.mkdir(exist_ok=True)
    for p in range(len(combined.PARTS)):
        draw_part(p, k)


if __name__ == "__main__":
    main()
