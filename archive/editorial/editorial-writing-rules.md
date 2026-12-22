## How to write a section

1. **Read the shallow review draft first.** Read [draft-2026-v3.md](../../draft-pipeline/archive/draft-2026-v3.md) for the agenda you are writing about. Note what is new this year: new results on existing agendas, new sub-agendas, and new agendas that did not exist in 2025.
2. **Open the sources you plan to cite.** The draft's one-line summaries are not enough. For each output you want to mention, open the link and read the abstract and at least the first 500 words. Also skim the key figures and the conclusions. Only make claims that the source itself supports.
3. **Use the reading as inspiration, not as a template.** The editorial should not summarize the draft entry by entry. Pick the two to four developments that matter most, and explain what changed and why it matters for the agenda.
4. **Justify claims with links to individual sources.** Each claim should link directly to the paper or post it rests on, such as an arXiv paper, a LessWrong/Alignment Forum post or a lab's research post. Don't link to the shallow review draft, the taxonomy, or a summary or aggregator page.

## Style

**Voice and tense**
- Write in the third person about the field ("researchers found…"). Use "we" only in the closing outlook section, where the views are the authors' own.
- Use past tense for things that happened this year ("researchers replicated…"). Use present tense for what is now understood ("general misalignment is favored by…").
- Don't use contractions ("it's" → "it is"). Use straight quotes, not curly ones.

**Claims and dates**
- Back every factual claim with a link. "Evidence suggests" is not enough without a source.
- Check the year of every "first discovered" or "introduced" claim. For example, emergent misalignment was first found in 2025, not 2026.
- Only present papers from this year as this year's work. If you cite an older paper (e.g. arXiv `2511.*` is November 2025), say it is older: "a late-2025 paper showed…".
- Prefer concrete findings over vague summaries. Don't write "several new concepts have been introduced". Name the concepts and give one sentence on what each shows.
- Keep it neutral. Write "researchers proposed X", not "X was invented" or "X is exciting".

**Terminology**
- Spell out each acronym the first time it appears in the whole editorial: chain-of-thought (CoT), reinforcement learning (RL), RL with verifiable rewards (RLVR). After that, use the acronym every time.
- Use one name per agenda, and match the taxonomy names in the draft pipeline.
- Cut redundant phrases: "Last year in 2025" → "In 2025".

**Structure**
- Each agenda section follows the same arc. Give one or two sentences of background on what the agenda is and when it started. Then cover what changed in 2026, with two to four concrete results. Optionally, end with open problems.
- Write paragraphs of two to four sentences. Merge chains of single-sentence paragraphs.
- Make headings short noun phrases with consistent capitalization (sentence case). Don't use comma lists like "Evaluations, evaluation science". Pick one name.
- Mark unfinished sections with `TODO` on its own line, and keep it out of the published version.
- Aim for about 100–200 words per agenda section.

**Formatting hygiene**
- Don't use Google Docs export artifacts. No escaped periods (`2026\.`), no stray trailing spaces, and no line breaks in the middle of a sentence before a link.
- Use one blank line between paragraphs.

## How to create markdown links

- **Syntax:** `[anchor text](URL)`, with no space between `]` and `(`.
- **Anchor text should say what the reader gets.** Link the name of the finding or paper, not a bare verb.
  - ❌ `researchers have [replicated](…) emergent misalignment`
  - ✅ `researchers [replicated emergent misalignment on GPT-4o and open-weight models](…)`
  - A short descriptive noun phrase also works: `the [assistant axis](…)`.
- **Never use "here", "this paper" or a single verb** ("cause", "discovered", "introduced") as the anchor.
- **arXiv:** link the abstract page (`https://arxiv.org/abs/XXXX.XXXXX`), not `/pdf/`, and don't add version suffixes (`v2`) unless a specific version matters.
- **Other sources:** link the canonical page, such as a lab's blog post or LessWrong/Alignment Forum post. Don't link a mirror, a tracking URL or a Google redirect.
- **Check every link:** it resolves, the ID matches the paper you mean, and the paper's date fits the claim.
- **One link per claim.** If several papers support a point, list them inline with short anchors ("[score-seeking](…), [desperation](…), and [imperfect verifiers](…)"). Don't stack links on one phrase.
- **Lists of links stay in one sentence.** Don't break the line before the first link.
