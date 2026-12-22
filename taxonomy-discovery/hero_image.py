"""Hero image for the 2026 post: the taxonomy as a sea-depth chart, seen from above.

Each dot is one source the pipeline classified (same counts as `bubble_chart_areas.py`), grouped into its agenda and
coloured by part, so the six parts read as six island groups. The water is shallowest where there is most work. No text,
so it also works as a small thumbnail. Free (no LLM calls).

    uv run python hero_image.py   # writes results/hero-image.png (2400x1256, the 1.91:1 link-preview shape)
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

import bubble_chart_combined as combined

OUT = combined.HERE / "results" / "hero-image.png"
W, H = 24.0, 12.56   # data units; 100 px each
SPACING = 0.156      # distance scale between neighbouring dots
GAP = 0.16           # water between agendas
# Rough centre of each part's island group
CENTRES = [(5.0, 7.9), (12.0, 8.2), (19.0, 7.7), (16.4, 2.9), (5.7, 2.8), (11.0, 2.9)]
DOTS = [colour for _, colour in combined.PARTS]  # same colours as the other charts
WATER = ["#0b2f4e", "#0f4668", "#166583", "#23889c", "#48aab0", "#7fc9c2", "#b9e2d3", "#e6f0dc", "#faf3df"]


def pack(radii: np.ndarray, homes: np.ndarray, parts: np.ndarray, rng: np.random.Generator, gap: float = GAP,
         channel: float = 1.0) -> np.ndarray:
    """Pulls circles towards their homes while pushing overlaps apart; `channel` is the space between parts."""
    pos = homes + rng.normal(0, 0.9, homes.shape)
    for step in range(4000):
        pos += (homes - pos) * 0.012 * (1 - step / 4000)
        d = pos[:, None] - pos[None]
        dist = np.hypot(d[..., 0], d[..., 1]) + np.eye(len(pos))
        same = parts[:, None] == parts[None]
        need = radii[:, None] + radii[None] + np.where(same, gap, channel)
        push = np.clip(need - dist, 0, None) * (1 - np.eye(len(pos)))
        pos += (d / dist[..., None] * push[..., None]).sum(1) * 0.3
    return pos


def main() -> None:
    combined.use_classified_counts()
    rng = np.random.default_rng(7)
    agendas = [(p, a[2]) for p, areas in combined.TAXONOMY.items() for _, ags in areas for a in ags if a[2]]
    n = np.array([c for _, c in agendas])
    radii = SPACING * np.sqrt(n)
    parts = np.array([p for p, _ in agendas])
    centres = pack(radii, np.array([CENTRES[p] for p in parts]), parts, rng)

    xy, colours = [], []
    for (p, count), c in zip(agendas, centres):  # sunflower spiral: evenly spaced dots in a disc
        i = np.arange(count) + 0.5
        angle = i * np.pi * (3 - 5 ** 0.5) + rng.uniform(0, 6.28)
        xy.append(c + (SPACING * np.sqrt(i))[:, None] * np.c_[np.cos(angle), np.sin(angle)])
        colours += [DOTS[p]] * count
    xy = np.concatenate(xy)

    # Depth: density of sources, with gentle waves so the contours look natural
    gx, gy = np.meshgrid(np.linspace(0, W, 1200), np.linspace(0, H, 628))
    field = np.zeros_like(gx)
    for x, y in xy:
        d2 = (gx - x) ** 2 + (gy - y) ** 2
        field += np.exp(-d2 / (2 * 0.42 ** 2)) + 0.16 * np.exp(-d2 / (2 * 1.25 ** 2))
    field = np.log1p(field)
    wave = sum(np.sin(gx * a + gy * b + f) for a, b, f in [(0.9, 0.5, 0), (-0.6, 1.1, 2), (1.5, -0.8, 4), (0.4, 1.9, 1)])
    field += 0.055 * wave
    levels = np.concatenate([[field.min() - 1], np.linspace(0.12, 0.72 * field.max(), 13), [field.max() + 1]])
    cmap = LinearSegmentedColormap.from_list("water", WATER)

    fig = plt.figure(figsize=(W, H), facecolor=WATER[0])
    ax = fig.add_axes((0, 0, 1, 1))
    ax.contourf(gx, gy, field, levels=levels, colors=[cmap(v) for v in np.linspace(0, 1, len(levels) - 1)])
    ax.contour(gx, gy, field, levels=levels[1:-1], colors="white", linewidths=0.9, alpha=0.28)
    ax.scatter(xy[:, 0], xy[:, 1], s=(0.102 * 2 * 72) ** 2, c=colours, linewidths=0, zorder=5)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    fig.savefig(OUT, dpi=100)
    print(f"Wrote {OUT}  ({len(xy)} sources, {len(agendas)} agendas)")


if __name__ == "__main__":
    main()
