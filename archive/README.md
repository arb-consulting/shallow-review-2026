# Archive

Earlier experiments and notes from the 2026 review, kept for reference. The website and the final post are not built from these folders, and they are no longer maintained.

| Folder | What it is |
|---|---|
| [`documents/`](documents/) | The text of the 2025 post, and AI-generated research reports and comparisons from early in the project |
| [`editorial/`](editorial/) | Early drafts of the editorial, writing rules and a paper shortlist |
| [`facets-shared/`](facets-shared/) | Tags and ranks sources from every origin with one vocabulary, and builds a site to browse them |
| [`jord-facets/`](jord-facets/) | Jord's prototype for tagging LessWrong and Alignment Forum posts, with switchable views |
| [`safety-stack/`](safety-stack/) | Finds documents in The Safety Stack dataset that the other sources didn't have |
| [`taxonomy/`](taxonomy/) | Tags the shortlisted arXiv papers along several facets, with a site to browse them |

Some of the results are still in use: `facets-shared` and `safety-stack` produced the organization and Safety Stack source lists in `draft-pipeline/data/sources-links/`, and `taxonomy-discovery/build_snapshot.py` reads `facets-shared/data/`.
