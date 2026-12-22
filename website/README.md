# Shallow Review of Technical AI Safety 2026 - website

A Next.js site for the 2026 review, adapted from the [2025 website](https://github.com/arb-consulting/shallow-review-website) by [@OAGr](https://github.com/OAGr) and [@gavento](https://github.com/gavento).

```bash
npm install
npm run dev      # http://localhost:3000
npm run build    # static site in out/
```

## Deployment

The site is at https://2026.shallowreview.ai, on GitHub Pages. Pushing a change in `website/` to `main` deploys it (`.github/workflows/deploy-website.yml`). The content is not rebuilt there, so run `npm run convert` and commit the result first.

## Updating the content

`npm run convert` rebuilds `src/data/generated/` and the papers CSV in `public/` (don't edit either by hand) from:

| Source | Used for |
|---|---|
| `../draft-pipeline/data/taxonomy.yaml` | parts, areas and agendas: names, descriptions, order |
| `../assemble-post/shallow-review-2026.md` | agenda fields and outputs, the "2026 in brief", About, Methods and Inactive pages |
| `../draft-pipeline/data/data.db` | full authors, organizations, summaries, citations and karma in the papers CSV |

After editing a draft, run `python assemble.py` in `../assemble-post` first. The converter fails if the post and the taxonomy disagree, and lists any TODOs left in the post. It also lists papers that are not in `data.db`, such as ones added by hand after the last pipeline run. Their organizations, summary, citations and karma are left empty in the CSV, including any you filled in by hand.

The descriptions of general approaches and target cases are in `src/data/reference/`, and section colours are in `src/constants/colors.ts`.
