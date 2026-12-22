# Shallow Review of Technical AI Safety 2026

The data and code behind the 2026 shallow review: a list of the year's technical AI safety work, sorted into 51 research agendas.

- **Post:** [Shallow review of technical AI safety, 2026](https://www.lesswrong.com/posts/efN4a9C534NToQoTg/shallow-review-of-technical-ai-safety-2026-1) on LessWrong
- **Website:** [2026.shallowreview.ai](https://2026.shallowreview.ai)
- **Data:** [every paper and post in the review](https://2026.shallowreview.ai/shallow-review-2026-papers.csv), as a CSV file

By Stephen McAleese, Lenz Dagohoy, Jord Nguyen, Boden Moraski, Tomáš Gavenčiak and Gavin Leech.

## How the review is made

```
scraping-scripts ──▶ draft-pipeline ──▶ assemble-post ──▶ website
  find papers         classify, score      add the text      publish
  and posts           and draft            around the lists
                           ▲
                  taxonomy-discovery
                  choose the agendas
```

| Folder | What it does |
|---|---|
| [`scraping-scripts/`](scraping-scripts/) | Collects arXiv papers and LessWrong / Alignment Forum posts, and uses Claude to filter and shortlist them |
| [`taxonomy-discovery/`](taxonomy-discovery/) | Compares ways of grouping the sources into agendas, and draws the post's charts |
| [`draft-pipeline/`](draft-pipeline/) | Files each source under an agenda, scores its importance and exports a draft for people to edit |
| [`assemble-post/`](assemble-post/) | Holds the edited text and combines it into the full post |
| [`website/`](website/) | The source of the website |
| [`archive/`](archive/) | Earlier experiments and notes, kept for reference |

Each folder has its own README with setup and commands. The [Methods page](https://2026.shallowreview.ai/methodology/) explains how sources were chosen.

The code was written for this review and changed as we went, so expect to adapt it rather than run it unchanged. Most steps call the Claude API, which costs money.

## Main data files

| File | Contents |
|---|---|
| [`website/public/shallow-review-2026-papers.csv`](website/public/shallow-review-2026-papers.csv) | The papers and posts on the website, with authors, date, agenda and summary |
| [`assemble-post/shallow-review-2026.md`](assemble-post/shallow-review-2026.md) | The full text as Markdown |
| [`draft-pipeline/data/taxonomy.yaml`](draft-pipeline/data/taxonomy.yaml) | The taxonomy: 6 parts, 14 areas and 51 agendas |
| [`draft-pipeline/data/data.db`](draft-pipeline/data/data.db) | All 811 sources the pipeline classified, including those not in the post (SQLite; [schema](draft-pipeline/docs/DATA.md)) |

The website lists 445 papers and posts and the post lists 444. The extra one is [Current Research Threads in Agent Foundations at Resolution](https://www.lesswrong.com/posts/29tqNXhfSQkZksuHp/current-research-threads-in-agent-foundations-at-resolution).

## The 2025 review

The 2025 data is in [`draft-pipeline/archive/data-2025/`](draft-pipeline/archive/data-2025/):

- [`2025-12-16-draft-post-review/`](draft-pipeline/archive/data-2025/2025-12-16-draft-post-review/) has the final version: `agendas.csv`, `papers.csv`, and the full export as JSON and YAML. The tables are also on Google Sheets: [agendas](https://docs.google.com/spreadsheets/d/1uwqeSkl1fGO7bWbbDdNi5QbJ_Zw_a6HO-XlnO18ohLc/edit?gid=249818450#gid=249818450), [outputs](https://docs.google.com/spreadsheets/d/1uwqeSkl1fGO7bWbbDdNi5QbJ_Zw_a6HO-XlnO18ohLc/edit?gid=803096912#gid=803096912).
- [`data.db`](draft-pipeline/archive/data-2025/data.db) is the database of collected links, with extracted metadata and classification scores.

The 2025 taxonomy is in [`archive/taxonomy/input/taxonomy-2025.yaml`](archive/taxonomy/input/taxonomy-2025.yaml). See also the [2025 website](https://shallowreview.ai) and the [2025 repository](https://github.com/arb-consulting/shallow-review-2025).

## License

- **Code:** [MIT License](LICENSE).
- **Review text, taxonomy, charts and our annotations:** [CC BY 4.0](LICENSE-CONTENT). Please credit "Shallow Review of Technical AI Safety 2026" and link to the post or website.
- **Third-party material:** paper abstracts, forum posts, Safety Stack data and other work by third parties remain under their original terms. Our licenses don't cover them.
