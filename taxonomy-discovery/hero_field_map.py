"""Hero image option: the 2026 taxonomy as an old survey map.

Each coloured country is one part and each region inside it is one agenda, with land area roughly proportional to its
classified sources. The blank islands, sea and compass are decoration. Free (no LLM calls).

    uv run python hero_field_map.py   # writes results/hero-field-map.png (2400x1256)
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Polygon, Rectangle
from matplotlib.patheffects import withStroke

import bubble_chart_combined as combined
from hero_image import H, W, pack

OUT = combined.HERE / "results" / "hero-field-map.png"
plt.rcParams["font.family"] = ["Baskerville", "Georgia", "DejaVu Serif"]
SPACING = 0.186
CENTRES = [(6.0, 7.7), (12.1, 8.7), (17.8, 7.7), (17.6, 3.0), (6.4, 3.2), (12.1, 3.9)]
NAMES = ["TRAINING\nALIGNED\nMODELS", "UNDERSTANDING\nMODELS", "DEPLOYING\nMODELS\nSAFELY", "MAKE AI\nSOLVE IT",
         "THEORY & SAFETY\nBY CONSTRUCTION", "THE WIDER\nPICTURE"]
SIZES = [36, 36, 36, 20, 20, 30]
BLANKS = [(1.9, 3.0, 0.95), (1.75, 10.3, 0.72), (22.2, 5.3, 0.8)]  # x, y, radius of the unexplored islands
PAPER, SEA, INK = "#f3e7c9", "#b9d3d6", "#3d2f20"


def noise(x: np.ndarray, y: np.ndarray, seed: int) -> np.ndarray:
    """Smooth pseudo-random field, used to make borders and coasts irregular."""
    rng, out = np.random.default_rng(seed), 0
    for freq, amp in [(0.7, 1), (1.5, 0.6), (3.1, 0.34), (6.3, 0.17), (12, 0.08)]:
        for _ in range(4):
            a, f = rng.uniform(0, 2 * np.pi, 2)
            out = out + amp * np.sin(freq * (x * np.cos(a) + y * np.sin(a)) + f) / 2
    return out


def main() -> None:
    combined.use_classified_counts()
    rng = np.random.default_rng(5)
    agendas = [(p, a[2]) for p, areas in combined.TAXONOMY.items() for _, ags in areas for a in ags if a[2]]
    parts, n = np.array([p for p, _ in agendas]), np.array([c for _, c in agendas])
    radii = SPACING * np.sqrt(n)
    centres = pack(radii, np.array([CENTRES[p] for p in parts]), parts, rng, gap=-0.05, channel=0.05)

    gx, gy = np.meshgrid(np.linspace(0, W, 2400), np.linspace(0, H, 1256))
    wx, wy = gx + 0.2 * noise(gx, gy, 1), gy + 0.2 * noise(gx, gy, 2)
    best, region = np.full(gx.shape, 99.0), np.zeros(gx.shape, int)
    for i, ((x, y), r) in enumerate(zip(centres, radii)):
        d = np.hypot(wx - x, wy - y) - r
        region = np.where(d < best, i, region)
        best = np.minimum(best, d)
    middle = np.min([np.hypot(gx - centres[parts == p, 0].mean(), gy - centres[parts == p, 1].mean()) for p in range(6)], axis=0)
    land = (best < 0.22) | ((best < 0.6) & (middle < 1.5))  # no lakes inside a country
    blank = np.min([np.hypot(wx - x, wy - y) - r for x, y, r in BLANKS], axis=0)
    coast = np.minimum(np.where(land, np.minimum(best - 0.22, -0.01), best - 0.22), blank)

    img = np.ones((*gx.shape, 3)) * to_rgb(SEA)
    img[blank < 0] = to_rgb(PAPER)
    owner = parts[region]
    for p, (_, colour) in enumerate(combined.PARTS):
        here = land & (owner == p)
        shade = 0.36 + 0.10 * ((region * 7) % 5) / 4  # neighbouring regions differ slightly
        img = np.where(here[..., None], np.array(to_rgb(PAPER)) * (1 - shade[..., None])
                       + np.array(to_rgb(colour)) * shade[..., None], img)
    img *= (1 + 0.025 * noise(gx * 1.7, gy * 1.7, 3) + rng.normal(0, 0.012, gx.shape))[..., None]  # aged paper
    vignette = 1 - 0.16 * (((gx - W / 2) / (W / 2)) ** 4 + ((gy - H / 2) / (H / 2)) ** 4) / 2
    img *= vignette[..., None]

    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.imshow(np.clip(img, 0, 1), extent=(0, W, 0, H), origin="lower", aspect="auto")

    def borders(ids: np.ndarray, **kw) -> None:
        for i in np.unique(ids[land]):
            ax.contour(gx[::2, ::2], gy[::2, ::2], np.where(land, ids == i, np.nan)[::2, ::2].astype(float), [0.5],
                       colors=INK, **kw)

    borders(region, linewidths=1.0, alpha=0.45, linestyles="dotted")
    borders(owner, linewidths=2.6, alpha=0.9)
    ax.contour(gx, gy, coast, [0], colors=INK, linewidths=2.4)
    for i, offset in enumerate((0.12, 0.26, 0.43)):  # engraved ripples off the coast
        ax.contour(gx, gy, coast, [offset], colors=INK, linewidths=0.9, alpha=0.45 - 0.12 * i)

    halo = [withStroke(linewidth=6, foreground=PAPER, alpha=0.75)]
    for p, (name, size) in enumerate(zip(NAMES, SIZES)):
        here = land & (owner == p)
        ax.text(gx[here].mean(), gy[here].mean(), name, ha="center", va="center", fontsize=size, color=INK,
                fontweight="bold", linespacing=1.15, path_effects=halo)
    for x, y, r in BLANKS:
        here = (blank < 0) & (np.hypot(gx - x, gy - y) < 2 * r)
        ax.text(gx[here].mean(), gy[here].mean(), "unexplored", ha="center", va="center", fontsize=19, style="italic", color=INK)

    # Compass rose
    cx, cy = 21.9, 2.2
    ax.add_patch(Circle((cx, cy), 0.72, fill=False, ec=INK, lw=1.6))
    for k in range(8):
        a, long = np.pi / 2 - k * np.pi / 4, 1.0 if k % 2 == 0 else 0.6
        tip = (cx + long * np.cos(a), cy + long * np.sin(a))
        for side, fill in ((1, INK), (-1, PAPER)):
            b = a + side * np.pi / 8
            ax.add_patch(Polygon([(cx, cy), tip, (cx + 0.24 * np.cos(b), cy + 0.24 * np.sin(b))], fc=fill, ec=INK, lw=1))
    ax.text(cx, cy + 1.2, "N", ha="center", va="center", fontsize=24, fontweight="bold", color=INK)

    # Double frame with a chequered scale
    for pad, lw in ((0.22, 2.5), (0.42, 1.2)):
        ax.add_patch(Rectangle((pad, pad), W - 2 * pad, H - 2 * pad, fill=False, ec=INK, lw=lw))
    for k in range(12):
        w = (W - 0.84) / 24
        for y in (0.22, H - 0.42):
            ax.add_patch(Rectangle((0.42 + 2 * k * w, y), w, 0.2, fc=INK, ec="none"))

    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    fig.savefig(OUT, dpi=100)
    print(f"Wrote {OUT}  ({n.sum()} sources, {len(agendas)} agendas)")


if __name__ == "__main__":
    main()
