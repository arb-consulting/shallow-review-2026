"""Assemble the 2026 shallow review from the editorial and the pipeline draft.

The output follows the outline of the 2025 post (archive/documents/shallow-review-2025.md):
title and links, the editorial (introduction and the year in brief), the main post
(taxonomy and agenda sections), then the closing sections in sections/ (agendas without
public outputs, graveyard, methods, other reviews), in filename order.

    python assemble.py                      # editorial.md + draft-2026-v5.md -> shallow-review-2026.md
    python assemble.py --draft other.md -o out.md
    python assemble.py --docx               # also writes shallow-review-2026.docx (needs pandoc) for Google Docs
"""

import argparse
import subprocess
import re
from pathlib import Path

HERE = Path(__file__).parent

HEADER = """\
# Shallow review of technical AI safety, 2026

Stephen McAleese, Lenz Dagohoy, Jord Nguyen, Boden Moraski, Tomáš Gavenčiak, Gavin Leech

[**Website**](https://2026.shallowreview.ai)   ·   [**Data**](https://2026.shallowreview.ai/shallow-review-2026-papers.csv)   ·   [**Repo**](https://github.com/arb-consulting/shallow-review-2026)
"""

# Closing sections, assembled in filename order: agendas without public outputs, graveyard,
# methods, other reviews. Add a file (e.g. "6-appendix.md") to add a section.
SECTIONS_DIR = HERE / "sections"

# Google Docs export escapes that the editorial writing rules forbid (e.g. "2026\." or "1\)").
DOCS_ESCAPE = re.compile(r"\\([.)(&])")


def clean_editorial(text: str) -> str:
    lines = text.splitlines()
    # Drop the note to editors at the top, e.g. "(This will be pasted at the top of the main post)".
    while lines and (not lines[0].strip() or lines[0].strip().startswith("(")):
        lines.pop(0)
    text = "\n".join(lines)
    text = DOCS_ESCAPE.sub(r"\1", text)
    return text.strip() + "\n"


def split_draft(text: str) -> tuple[str, str]:
    """Split the draft into the taxonomy outline and the agenda sections.

    The pipeline draft is: taxonomy outline, '---', a generator stats block
    ('# AI Safety Shallow Review 2026' and its counts), '---', agenda sections.
    """
    outline, rest = text.split("\n---\n", 1)
    stats_heading = re.search(r"^# .*$", rest, re.MULTILINE)
    if not stats_heading:
        raise SystemExit("Could not find the stats block after the taxonomy outline")
    body = rest[stats_heading.end():]
    body = body.split("\n---\n", 1)[1]  # skip the stats lines
    return outline.strip(), body.strip()


def shift_headings(text: str) -> str:
    """Raise every heading one level, so meta-agendas are '#' as in the 2025 post."""
    return re.sub(r"^#(#+) ", r"\1 ", text, flags=re.MULTILINE)


def add_group_descriptions(body: str, outline: str) -> str:
    """Put each meta-agenda's and area's outline description under its heading, as the 2025 post did."""
    descriptions = {}
    for line in outline.splitlines():
        m = re.match(r"^(?:- \*\*[\d.]+ |  - [\d.]+ )\[.*?\]\(#(\w+)\)\**: (.+)$", line)
        if m:
            descriptions[m.group(1)] = m.group(2)

    def add(m: re.Match) -> str:
        desc = descriptions.get(m.group(2))
        return f"{m.group(0)}\n\n*{desc}*" if desc else m.group(0)

    return re.sub(r'^(#{1,2}) <span id="(\w+)".*$', add, body, flags=re.MULTILINE)


def add_part_charts(body: str, pattern: str) -> str:
    """Put each part's agenda chart under its heading and description (part n gets pattern.format(n=n))."""
    count = iter(range(1, 100))

    def add(m: re.Match) -> str:
        n = next(count)
        name = re.sub(r"<.*?>", "", m.group(1)).lstrip("# ").strip()
        return f"{m.group(0)}\n\n![{name}: agendas]({pattern.format(n=n)})"

    # A part heading, optionally followed by its italic one-line description
    return re.sub(r"^(# <span id=.*)$(\n\n\*[^\n]*\*)?", add, body, flags=re.MULTILINE)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--editorial", type=Path, default=HERE / "editorial.md")
    parser.add_argument("--draft", type=Path, default=HERE / "draft-2026-v5.md")
    parser.add_argument("--sections", type=Path, default=SECTIONS_DIR, help="Folder of closing sections (default: sections/)")
    parser.add_argument("--part-charts", default="../taxonomy-discovery/results/listed/part-bubbles-{n}.png",
                        help="Chart under each part heading, with {n} for the part number (default: the charts from "
                             "taxonomy-discovery/charts_from_post.py; pass '' for none)")
    parser.add_argument("--image", default="../taxonomy-discovery/results/listed/area-bubbles.png",
                        help="Taxonomy chart, relative to the output (default: the 14-area chart from "
                             "taxonomy-discovery/charts_from_post.py; pass '' for the draft's per-agenda chart)")
    parser.add_argument("--docx", action="store_true", help="Also write a .docx with pandoc, for Google Docs")
    parser.add_argument("-o", "--output", type=Path, default=HERE / "shallow-review-2026.md")
    args = parser.parse_args()

    editorial = clean_editorial(args.editorial.read_text(encoding="utf-8"))
    outline, body = split_draft(args.draft.read_text(encoding="utf-8"))
    body = add_group_descriptions(shift_headings(body), outline)
    if args.part_charts:
        body = add_part_charts(body, args.part_charts)
    # The taxonomy section shows only a chart; the nested outline is used above for descriptions.
    if args.image:
        taxonomy = f"# Taxonomy\n\n![2026 taxonomy]({args.image})"
    else:  # the draft's own chart (one bubble per agenda)
        image = re.search(r"^!\[.*$", outline, re.MULTILINE)
        taxonomy = "# Taxonomy" + (f"\n\n{image.group(0)}" if image else "")

    counts = {
        "n_parts": len(re.findall(r"^# <span", body, re.MULTILINE)),
        # An agenda is any section with agenda fields; some areas are a single agenda.
        "n_agendas": len(re.findall(r"^\*\*One-sentence summary:", body, re.MULTILINE)),
        "n_links": len(re.findall(r"^- \*\*\[", body, re.MULTILINE)),
    }

    closing = [p.read_text(encoding="utf-8") for p in sorted(args.sections.glob("*.md"))]
    parts = [HEADER, editorial, taxonomy, "---", body, *closing]
    text = "\n\n".join(p.strip() for p in parts) + "\n"
    # A list needs a blank line before it, or some Markdown readers run its items into the previous paragraph.
    # The exception is "**Outputs in 2026:**", which sits directly above its papers (pandoc is told to allow this).
    text = re.sub(r"(?m)^((?![-*] |\*\*Outputs in 2026:)\S.*)\n(?=[-*] )", r"\1\n\n", text)
    text = re.sub(r"(?m)^(\*\*Outputs in 2026:\*\*.*)\n\n+(?=[-*] )", r"\1\n", text)
    args.output.write_text(text, encoding="utf-8")
    print(f"Wrote {args.output.name}: " + ", ".join(f"{k[2:]}={v}" for k, v in counts.items()))
    if args.docx:
        # For Google Docs: upload the .docx to Drive and open it with Google Docs; the charts are embedded
        docx = args.output.with_suffix(".docx")
        subprocess.run(["pandoc", str(args.output), "-f", "markdown+lists_without_preceding_blankline", "-t", "docx",
                        f"--resource-path={args.output.parent}", "-o", str(docx)], check=True)
        print(f"Wrote {docx.name}")


if __name__ == "__main__":
    main()
