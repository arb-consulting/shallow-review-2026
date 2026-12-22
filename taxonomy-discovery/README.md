# Taxonomy discovery

Six ways of building a taxonomy for the 2026 shallow review, all scored the same way so they can be compared, plus the
scripts that draw the post's charts.

**The result:** the review's taxonomy (6 parts, 14 areas and 51 agendas) was put together by hand from these methods,
as described in [`combined-taxonomy.md`](combined-taxonomy.md). The final version is in
[`../draft-pipeline/data/taxonomy.yaml`](../draft-pipeline/data/taxonomy.yaml). The method comparison below used the
624 sources collected by 13 November 2026.

| Folder | Method | How items get grouped |
|---|---|---|
| `1-llm-taxonomy/` | LLM direct taxonomy | Claude reads every item at once and proposes the taxonomy; a classifier assigns items; Claude refines it from what landed where |
| `2-llm-knn-graph/` | LLM nearest-neighbour graph + Leiden | Claude reads every item and lists each one's 15 nearest items by research agenda; Leiden finds communities in that graph |
| `3-embedding-knn-graph/` | Embedding nearest-neighbour graph + Leiden (baseline) | Same as 2, but neighbours come from cosine similarity of local embeddings |
| `4-human-taxonomy/` | Hand-written taxonomy | Categories from `4-human-taxonomy/taxonomy.yaml` (written by a person); the method 1 classifier sorts items into them |
| `5-semantic-map/` | Interactive UMAP map, also scored as a taxonomy | The same 624 sources embedded, laid out with UMAP and clustered at two levels; a local website. See its README |
| `6-map-taxonomy/` | Taxonomy read off the semantic map | Categories written from scratch from the map's Ward tree over the earlier 502 facets-shared sources (`6-map-taxonomy/taxonomy.yaml`, not rewritten for the current sources); the method 1 classifier sorts items into them |

Methods 2 and 3 share everything after the neighbour lists (`shared/graph.py`), so comparing them isolates LLM vs.
embedding similarity. In both, Claude only *names* the clusters at the end; it doesn't change membership.

## Running it

From this folder, with `ANTHROPIC_API_KEY` set (or in `.env` here; otherwise the key in `archive/taxonomy/.env` or
`draft-pipeline/.env` is used):

```bash
uv sync
uv run python build_snapshot.py              # free: freezes the items (only when the source lists change)
uv run python 3-embedding-knn-graph/run.py   # ~$0.50 (naming only); downloads the embedding model once
uv run python 2-llm-knn-graph/run.py         # ~$28: 2 passes x ~130 calls, the item list is prompt-cached
uv run python 1-llm-taxonomy/run.py          # ~$6 with the default 1 refinement round
uv run python 4-human-taxonomy/run.py        # ~$1.70: sorts items into taxonomy.yaml
uv run python 6-map-taxonomy/run.py          # ~$1.90: sorts items into the map-derived taxonomy.yaml
uv run python 5-semantic-map/build.py        # ~$0.10: the map site and its taxonomy (clusters.json)
uv run python compare.py                     # scores every method (2 levels x 624 items each) and writes results/comparison.md
uv run python report.py                      # free: taxonomy.md + figures for each method
uv run python bubble_chart.py                # free: results/agenda-bubbles.png, the data-driven taxonomy's agendas sized by sources
```

Add `--limit 40` to any method to try it on a fixed random sample. Every Claude call is cached on disk in `cache/`,
so reruns only pay for calls whose prompts changed. Default model is Claude Opus 5.5; pass `--model
claude-sonnet-5-5` (or set `TAXONOMY_MODEL`) to change it. Each script prints its token use and estimated cost.

Each method writes to its own `output/`:
- `taxonomy.md` (from `report.py`): the taxonomy as a document, with descriptions, sizes, example items and scores
- `graph.png` (from `report.py`): the categories drawn on a nearest-neighbour graph. A numbered overview with a
  legend, then one panel per top-level category with its members highlighted and its subcategories labelled.
  Methods 1, 4, 5 and 6 have no graph of their own, so they're drawn on method 2's LLM neighbour graph. The layout pulls items in the
  same category together, so read spread and overlap from the panels, not from distances on the overview.
- `matrix.png`: the neighbour graph as a 624 × 624 matrix, sorted by category. Good categories are dark squares on
  the diagonal; shading off the diagonal is overlap. The title gives the share of all link strength that falls
  inside categories (method 2: 79%, method 1 on method 2's graph: 68%, method 3: 66%, method 4 on method 2's graph: 65%,
  method 6 on method 2's graph: 63%, method 5 on method 2's graph: 59%). No layout, so the most
  accurate of the graph views.
- `category_map.png`: one circle per top-level category with lines for the most strongly linked pairs, and a
  heatmap of average link strength within and between every pair of categories.
- `treemap.png`: the taxonomy as nested boxes sized by item count (hierarchy only, no links).
- `clusters.json`: the taxonomy and each item's category, in the shared format described in `shared/taxonomy.py`
- `clusters.md`: every category with all member titles
- `neighbours.json` (methods 2 and 3): each item's neighbour list; `history.json` (method 1): each refinement round

## The post's charts

`charts_from_post.py` draws the map, the overview chart and the six part charts, counting only the papers and posts
listed in the post. It is free (no Claude calls):

```bash
uv run python charts_from_post.py   # writes results/listed/
```

It reuses `bubble_chart_areas.py`, `bubble_chart_parts.py` and `hero_field_map.py`. Run on their own, those count all
811 sources the pipeline classified. The committed charts match the published post, which lists 444 sources;
`shallow-review-2026.md` has one more, which is only on the website.

## Input

The 624 sources in draft-pipeline's source lists (`draft-pipeline/data/sources-links/*-2026.txt`), frozen by
`build_snapshot.py` into `data/items-2026-11-13.jsonl`:

| Source | Items | Text |
|---|---|---|
| arXiv shortlist | 355 | abstract (from the shortlist CSV) |
| LessWrong / AF shortlist | 160 | opening ~2,000 characters |
| Org research pages (Lenz's list) | 80 | page opening (from facets-shared) |
| Safety Stack | 29 | abstract or quotes (from facets-shared); 13 more are already in the arXiv shortlist |

Items get short ids (`P001`...) in prompts. They are positions in the snapshot, so rerunning `build_snapshot.py`
renumbers them and every method has to be rerun. The whole set is about 275k tokens, so it still fits in one prompt.

Unlike the earlier snapshot of facets-shared (285 items, 21 October), these items have no scope or 2025 agenda tags,
so nothing is dropped as out of scope and the "agreement with 2025" score is gone.

## Methods in more detail

**1. LLM direct taxonomy.** Propose (one call, whole item set, effort high) → assign each item to one leaf or
"other" using only names and descriptions (batches of 20, effort low) → refine (`--rounds`, default 1: Claude sees
each category's members and the "other" pile, then merges, splits, renames and adds) → reassign.

**2. LLM nearest-neighbour graph.** The item list goes in the cached system prompt; each call asks for the 15 nearest
items to 5 target items. "Near" means same research problem or agenda, not shared method or model. Each pass
(`--passes`, default 2) shows the items in a different order (original, reversed) to reduce position bias. Edge
weight averages over passes and both directions, so a pair that picked each other in both passes weighs 1.

**3. Embedding nearest-neighbour graph.** `BAAI/bge-large-en-v1.5` embeddings of title + text (`--embedder` to
change), 15 nearest by cosine similarity.

**4. Hand-written taxonomy.** Edit `4-human-taxonomy/taxonomy.yaml` (names and descriptions, optional
subcategories) and rerun; the descriptions are what the classifier sees, so write them as inclusion criteria. The
first six categories organise the field by the model stage each technique acts on; "Misuse and dangerous
capabilities" and "Evaluations and auditing" were added after a coverage test left 19 of 285 items with no home
(now 2). Like method 1, it has no graph of its own, so its figures use method 2's LLM neighbour graph. With 8
categories and 9 leaves it's coarser than the others, which makes reassignment accuracy and within-category link
share easier to score well on.

**Graph → taxonomy (2 and 3).** Leiden community detection with the resolution tuned to give about 10 top-level
clusters, then Leiden again inside each top cluster for about one subcluster per 10 items (`--top-target`,
`--sub-size`). Members of clusters smaller than 3 join the large cluster they're most linked to. Claude then names
each cluster from its members' titles and openings.

## Scoring (`compare.py`)

| Metric | What it measures |
|---|---|
| Reassign top / leaf | A fresh classifier sees only category names and descriptions and re-sorts every item. The share that land where the method put them: do items fit their category, and are categories distinguishable? |
| Most-confused pairs | Which categories the classifier mixes up: candidates to merge or redescribe |
| Other | Share of items in "other" (coverage) |
| Balance, sizes | Size entropy (1 = equal sizes) and smallest–largest top-level category |
| Agreement between methods | Adjusted Rand index between methods' top levels |

Caveats:
- Method 1 assigns items with the same kind of classifier the score uses, so its reassignment accuracy is partly
  self-consistency and will run higher. The graph methods' descriptions are written after the fact, so their score
  also tests how well the names describe the clusters.
- Not yet measured: stability across reruns (e.g. different Leiden seeds or item orderings).
