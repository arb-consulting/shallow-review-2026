"""The seven bubble charts and the taxonomy map, counting only the sources listed in the post.

Reuses bubble_chart_areas.py, bubble_chart_parts.py and hero_field_map.py, but replaces their counts (every source the
pipeline classified) with the number of outputs listed under each agenda in the post's markdown. Free (no LLM calls).

    uv run python charts_from_post.py [post.md]   # writes results/listed/*.png

The committed charts match the published post (444 sources). shallow-review-2026.md also has one agent foundations
paper that is only on the website, so rerunning this with the default file counts 445.
"""

import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt

import bubble_chart_areas as areas_chart
import bubble_chart_combined as combined
import bubble_chart_parts as parts_chart

CHART_FONT = list(plt.rcParams["font.family"])
import hero_field_map as field_map  # noqa: E402  (importing it switches matplotlib to the map's font)

MAP_FONT = list(plt.rcParams["font.family"])

POST = combined.HERE.parent / "assemble-post" / "shallow-review-2026.md"
OUT_DIR = combined.HERE / "results" / "listed"
ENTRY = re.compile(r"^\s*[-*] .*, 20\d\d(-\d\d){0,2}\s*$")  # an output: "- [title](link), authors, date"
SHORT = {"singular learning theory": "SLT"}  # agenda names the charts shorten


def key(name: str) -> str:
    for long, short in SHORT.items():
        name = name.replace(long, short)
    return re.sub(r"[^a-z]", "", name.lower())


def listed_counts(post: Path) -> dict[str, int]:
    counts, heading, started = {}, "", False
    for line in post.read_text().splitlines():
        if re.match(r"#{1,3} ", line):
            heading = re.sub(r"<[^>]+>", "", line).lstrip("# ").strip()
            started = started or heading == "Taxonomy"
        elif started and ENTRY.match(line):
            counts[key(heading)] = counts.get(key(heading), 0) + 1
    return counts


def main() -> None:
    post = Path(sys.argv[1]) if len(sys.argv) > 1 else POST
    counts = listed_counts(post)
    combined.use_classified_counts()
    agendas = [ags for areas in combined.TAXONOMY.values() for _, ags in areas]
    classified = sum(a[2] for ags in agendas for a in ags)
    names = {key(a[1]) for ags in agendas for a in ags}
    assert names == set(counts), names ^ set(counts)  # every agenda is in the post, and the other way round
    for ags in agendas:
        ags[:] = [(aid, name, counts[key(name)], 0, found) for aid, name, _, _, found in ags]
    combined.use_classified_counts = lambda: None  # the charts below keep the counts set here

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    areas_chart.OUT = OUT_DIR / "area-bubbles.png"
    parts_chart.OUT_DIR = OUT_DIR
    field_map.OUT = OUT_DIR / "hero-field-map.png"
    # Fewer sources would shrink the land, so scale it back up to nearly the original map's total area
    field_map.SPACING *= 0.95 * (classified / sum(counts.values())) ** 0.5
    field_map.CENTRES[3] = (17.6, 2.75)  # a little lower, clear of the country above it
    plt.rcParams["font.family"] = CHART_FONT
    areas_chart.main()
    parts_chart.main()
    plt.rcParams["font.family"] = MAP_FONT
    field_map.main()


if __name__ == "__main__":
    main()
