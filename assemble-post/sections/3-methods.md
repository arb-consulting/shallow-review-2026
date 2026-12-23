# Methods

## Structure

Like last year, the post is a tree: 6 parts, 14 areas and 51 agendas. Papers and people can appear under more than one agenda, so it is not a strict partition.

The unit of analysis is the research agenda: a line of work defined by a shared question or method, spanning several papers and organizations. Each agenda has a one-sentence summary, a theory of change, related agendas, a general approach, a target case, some names, critiques and its outputs from this year.

This year the taxonomy was built partly from the data. We tried six ways of grouping the year's sources (an LLM proposing a taxonomy directly, Leiden clustering on LLM and embedding nearest-neighbour graphs, a semantic map, and two hand-written taxonomies) and scored them against each other. The final taxonomy combines a hand-written draft, which supplied most of the area and agenda names, with a data-driven draft, which supplied the top-level grouping by stage: training models, understanding them, deploying them, and the wider picture. Agendas that several methods found independently were kept; weak ones were merged or moved to the graveyard.

## Scope

Sources from 1st January to 21st December 2026.

We cover technical AI safety: work intended to prevent future AI systems from having large unintended negative effects. We ignore governance, policy and non-technical strategy, forecasting and timelines, near-term harms such as bias and fairness, safety work tied to one industry, and capabilities research with no safety angle.

We only use public information: papers and posts, not Google Docs, tweets or Discord. A paper first published before the window (for example on arXiv in 2025) is not counted as this year's work, even if a journal version appeared in 2026.

## Paper sources

* **arXiv:** every cs.AI, cs.LG, cs.CL and cs.CR paper submitted in 2026 that matches one of 68 safety keywords (such as "ai alignment", "reward hacking", "sparse autoencoder" and "jailbreak"). That is 15,778 papers.

* **LessWrong and the Alignment Forum:** all 7,419 posts from 1st January to 21st December 2026, including event listings. The LessWrong scrape includes every Alignment Forum post.

* **Organizations' research pages:** 80 links from the research pages of 15 AI safety organizations.

* **[The Safety Stack](https://huggingface.co/datasets/thesafetystack/the-safety-stack):** 42 documents from this dataset that none of the other sources had.

* **Hand-picked:** 131 links added by hand, mostly for agendas the scrapes had not sufficiently covered.

## Processing

* **Filtering.** Claude Haiku rated every arXiv paper and forum post from 1 to 5 for relevance to technical AI safety. It kept 2,017 papers and 1,603 posts.

* **Shortlisting.** Claude Opus compared each month's filtered items side by side and kept the most important: 395 papers and 192 posts.

* **Classification.** Each of the 811 candidates was scraped and sent to Claude Sonnet with the whole taxonomy in the prompt. Claude Sonnet returned one to three agendas, each with a fit score, along with the title, authors, date and a one-sentence summary.

* **Scoring.** Claude Sonnet rated each item's importance from 0 to 1, mainly on significance, rigor and novelty. The authors' reputation and the attention the work received (citations or karma per month) counted as minor factors.

* **Selection.** For each agenda we kept the items with importance of at least 0.5, at most 10 of them, and at least 3 per agenda. We then edited the lists by hand, adding missed work, removing out-of-scope items and moving misfiled ones. We also dropped duplicates, keeping the paper when a blog or forum post covered the same work. In a final update on 21 December we picked eight more items by hand from the December shortlists, without the classification and scoring steps. The post has 452 links.

* **Agenda fields.** Claude drafted each agenda's summary, theory of change, list of names and critiques from its items, and we edited them. Where we found no published critique, we wrote "Not found".

* **Agendas without outputs.** We started from last year's list of inactive organizations and agendas. For each one, we searched the year's scrapes and the web for activity and outputs, and moved the inactive ones to the graveyard.

* **Editorial.** We wrote the initial draft of the editorial ourselves. Claude helped rewrite the highlights, fact-check them and suggest high-quality sources, and we approved the final text.

### Explanation of post fields

* **[General approach](https://www.lesswrong.com/posts/FogmcDHA6AdMGukum/alignment-engineering-vs-misalignment-science):** what kind of work the agenda mainly does, following Edward James Young's split.
  * Alignment engineering: building methods that make models safer.
  * Misalignment science: understanding how and why models become misaligned.

* **[Target case](https://www.lesswrong.com/posts/67fNBeHrjdrZZNDDK/defining-alignment-research#A_better_definition_of_alignment_research):** the part of the distribution over alignment difficulty the agenda aims to help with.
  * Average case
  * Pessimistic case
  * Worst case
