# Assemble the post

Combines the edited text and the agenda lists into the full post, `shallow-review-2026.md`.

```bash
python assemble.py          # writes shallow-review-2026.md
python assemble.py --docx   # also writes a Word file for Google Docs (needs pandoc)
```

It only needs Python's standard library.

| File | Contents |
|---|---|
| `editorial.md` | The introduction and "2026 in brief" |
| `draft-2026-v5.md` | The taxonomy, and each agenda's summary, names, critiques and outputs. It started as the draft exported by `../draft-pipeline` and was then edited by hand |
| `sections/` | The closing sections, added in filename order: agendas without outputs, methods, and other reviews |
| `shallow-review-2026.md` | The result. Don't edit it by hand, because `assemble.py` overwrites it |

The charts come from `../taxonomy-discovery/results/listed/`.

## Updating the website

The website is built from `shallow-review-2026.md`. After editing a file here:

1. Run `python assemble.py`.
2. Run `npm run convert` in [`../website`](../website/).
3. Commit the changed files in both folders. Merging them into `main` updates the website.

The post on LessWrong was edited separately, so changes here don't reach it.
