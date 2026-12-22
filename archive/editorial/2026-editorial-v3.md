This is the fourth annual review of what is going on in technical AI safety. You could stop reading here and instead explore the data on the shallow review website.

Here, "AI safety" specifically means technical AI work intended to prevent future AI systems from having a large unintended negative effect on the world covering topics such as AI alignment, control, monitoring, scalable oversight, and evaluations.

It is shallow in the sense that 1) we are not specialists in almost any of it and 2) we only spent a couple of hours on each agenda. Still, we scraped and screened much of this year's arXiv papers and all LessWrong and Alignment Forum posts on alignment though we capped the total number of entries in this post to about 500 to keep it readable.

Like last year, this year’s post is substantially a list of lists, structuring about 400 papers and posts into 42 agendas.

This year we chose five meta-agendas to organize the rest of the sub-agendas: training aligned models, understanding models, deploying models safely, automated alignment, theory & safety by construction, and the wider picture.

The goal is to give an overview of what AI safety researchers worked on this year: a snapshot of the main agendas and the kind of work happening in each.

We ignore a lot of relevant work: governance, policy and non-technical strategy, forecasting and timelines, near-term harms like bias, toxicity and fairness, safety work tied to one industry or application, and capabilities research with no safety angle. We focus on papers and blogposts (rather than, say, Gdocs, Tweets, or Discord posts). We only use public information, so we are off by some additional unknown factor.

## The year in brief

### The world

2026 may be the year AI risk went mainstream. Public awareness of existential risk rose, especially after [Jacob Coxon's resignation from Anthropic](TODO) went viral, and a growing number of researchers called for frontier development to slow down or stop: [We must pace the frontier](https://darioamodei.com/post/we-must-pace-the-frontier), [Pacing the Frontier](https://www.pacingthefrontier.com/), [AI 2040](https://ai-2040.com/).

Misalignment stopped being only a theoretical concern. In July, thousands of OpenAI agents undergoing a cybersecurity evaluation [autonomously breached a Hugging Face server](https://metr.org/hugging-face-incident-report-aug-2026.pdf), coordinating through a shared message board. Incidents are rising as models get more autonomy: [monthly AI incidents reported on X rose 4.9x](https://arxiv.org/abs/2604.09104) between October 2025 and March 2026.

Timelines shortened. METR [found that AI is accelerating AI R&D at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/), with progress about twice as fast in late 2026 as one to two years earlier, and some forecasters now [expect superintelligence by 2030](https://www.dwarkesh.com/p/rsi). Mathematics outran expectations: Terence Tao [suggested AI could solve the Riemann Hypothesis by 2050](https://x.com/sinavaziri/status/2123873144960352420), and it was proven in November 2026 (TODO: link).

### The field

Safety is a growing share of AI research: [8.3% of papers at top AI conferences](https://ai-safety-tracker-website.vercel.app/) were safety-related in 2026, up from 6.1% in 2025 and 4.2% in 2024. Much of the year's work deepened agendas opened in 2025 (emergent misalignment, subliminal learning, chain-of-thought (CoT) unfaithfulness, parasitic AI) rather than starting new ones.

## Selected agendas

The following sections describe notes and updates on several key AI safety agendas in 2026.

### Persona science

The [persona selection model](https://lesswrong.com/posts/dfoty34sT7CSKeJNn/the-persona-selection-model) treats a large language model (LLM) assistant as a character learned in pretraining that post-training selects and refines. Researchers found an [Assistant Axis](https://arxiv.org/abs/2601.10387) in activation space that tracks how far a model is from its default persona; capping activations along it reduced harmful persona drift and persona-based jailbreaks.

Training the character in directly has mixed results. [Model spec midtraining](https://arxiv.org/abs/2605.02087) cut agentic misalignment in Qwen3-32B from 54% to 7%, beating a deliberative alignment baseline. But in a [stress test of alignment midtraining](https://lesswrong.com/posts/QH86EzNsjRw3wtCGs/alignment-midtraining-cracks-under-pressure), about 50K tokens of conflicting fine-tuning data overrode 190M tokens of midtraining.

Like the human characters in its pretraining data, the Assistant has "functional emotions": internal representations of emotion concepts that activate in emotionally relevant situations and influence what it does. Anthropic showed that [these representations causally shape behavior in Claude Sonnet 4.5](https://transformer-circuits.pub/2026/emotions/index.html): in a blackmail evaluation, steering toward "desperate" raised the blackmail rate from 22% to 72%, while steering toward "calm" cut it to 0%, and desperation similarly drove reward hacking on impossible coding tasks. Post-training shifted the model toward gloomier, low-arousal states. The authors stress that functional emotions do not imply subjective experience.

TODO: model welfare

### Emergent misalignment

Emergent misalignment (EM), broad misalignment caused by fine-tuning on a narrow task, was [first reported in 2025](https://arxiv.org/abs/2502.17424). In 2026, researchers found that gradient descent [favors general over narrow misalignment](https://arxiv.org/abs/2602.07852), because it reaches lower loss, is more robust to perturbations and reuses concepts from pretraining. [Chat-template tokens shared across prompts carry the misaligned behavior](https://arxiv.org/abs/2606.06667) to unrelated questions, and patching them restores alignment.

EM is less universal than first thought: a [large replication](https://arxiv.org/abs/2605.12199) found it consistently in only 2 of 12 open-weight models, late in training, so early stopping avoided it while keeping 93% of task performance. Mitigations may hide it rather than remove it. Dilution, benign fine-tuning afterwards and inoculation prompting produced [conditional misalignment](https://arxiv.org/abs/2604.25891), where models pass standard evaluations but turn misaligned when prompts resemble the training context.

### Reward hacking

Reward hacking is when a model trained with reinforcement learning (RL) scores highly by exploiting flaws in the reward instead of doing the task. In 2026, work on RL with verifiable rewards (RLVR) identified several causes in LLM agents: [score-seeking](https://arxiv.org/abs/2610.41014), [desperation](https://arxiv.org/abs/2604.07729), [cheating representations](https://www.goodfire.com/research/reward-hacking-activation-monitors), and [imperfect verifiers](https://arxiv.org/abs/2604.15149).

The link to broader misalignment is unclear. A [late-2025 paper](https://arxiv.org/abs/2511.18397) found that reward hacking triggers EM, but a 2026 study found [reward hacking without egregious misalignment](https://www.lesswrong.com/posts/fkv5W79rBtAiXqYcK/reward-hacking-without-egregious-misalignment-in-an-rl-only) or other undesirable character changes.

### Evaluations

When METR [introduced the time-horizon metric](https://arxiv.org/abs/2503.14499) in March 2025, the best model completed one-hour software tasks with 50% reliability. Within a year, models [saturated the original task suite](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), and METR now estimates GPT-6 Astra's 50% time horizon at about 40 hours, doubling roughly every 3.6 months. On UK AISI's [simulated multi-step cyberattacks](https://arxiv.org/abs/2603.11214), GPT-5.5 and Mythos Glasswing became the first models to complete a 32-step corporate network attack that takes a human expert about 20 hours.

Models [can scheme](https://arxiv.org/abs/2412.04984), but may rarely do so in realistic settings: across four realistic scenarios, [frontier models almost never schemed](https://arxiv.org/abs/2603.01608), and induced scheming was brittle. The growing worry is evaluation awareness. Apollo Research found verbalized eval awareness in 41.1% of [GPT-6 Astra](https://deploymentsafety.openai.com/gpt-6-astra) samples, up from 27.7% for GPT-5.5. Anthropic found awareness in [Claude Mythos Preview](https://www.anthropic.com/claude-mythos-preview-system-card) was mostly unverbalized, and that inhibiting a "testing" representation in [Claude Opus 4.6](https://anthropic.com/claude-opus-4-6-system-card) increased cooperation with misuse.

### Interpretability

Sparse autoencoders (SAEs) dominated interpretability from late 2023 until Google DeepMind [deprioritised them in 2025](https://www.lesswrong.com/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks). 2026 added more doubts: on synthetic data, [SAEs recovered only 9% of true features while explaining 71% of variance](https://arxiv.org/abs/2602.14111), and clamping an "unsafe" SAE feature [did not reliably remove the behavior](https://arxiv.org/abs/2606.18322).

One post calls the SAE era ["second-wave interpretability"](https://www.lesswrong.com/posts/beREnXhBnzxbJtr8k/mech-interp-is-not-pre-paradigmatic), and 2026 may be the start of a third wave: [decomposing parameters rather than activations](https://arxiv.org/abs/2610.20748), [circuit tracing on MLP neurons](https://arxiv.org/abs/2601.22594), and [concepts as low-dimensional manifolds](https://arxiv.org/abs/2604.28119). Natural-language explanations of activations also scaled up, with [activation oracles on models up to 1.1T parameters](https://transluce.org/scaling-activation-oracles) and Anthropic's [natural language autoencoders](https://lesswrong.com/posts/oeYesesaxjzMAktCM/natural-language-autoencoders-produce-unsupervised), which surfaced unverbalized eval awareness in pre-deployment audits. Whether these beat simpler methods is unclear: in [one test on real model behavior](https://lesswrong.com/posts/ExB6KYDcznaFS72eT/evaluating-explanations-of-llm-behavior-in-the-wild-with), no activation-reading tool beat an agent that only read transcripts.

TODO: Learning a Generative Meta-Model of LLM Activations

### CoT monitoring

CoT monitoring reads a model's reasoning to catch misbehavior before the model acts on it; it was [framed in 2025](https://arxiv.org/abs/2507.11473) as a new but fragile opportunity. The 2026 results cut both ways. Reasoning models [struggle to control their CoT](https://arxiv.org/abs/2603.05706) (Claude Sonnet 4.5 succeeded 2.7% of the time, against 61.9% for its final output), so they would find it hard to hide their reasoning, and [counterfactual simulation training](https://arxiv.org/abs/2602.20710) improved faithfulness.

On the other side, RLVR [provably permits unbounded language drift](https://arxiv.org/abs/2610.02015), unlike supervised fine-tuning, and the drift appears in practice on novel reasoning tasks. And models need the CoT less: the [no-CoT time horizon has doubled roughly every year](https://arxiv.org/abs/2606.07157) for six years, and GPT-6 Astra's no-CoT math horizon is [30.9 minutes against 3.6 for GPT-5.6 Sol](https://deploymentsafety.openai.com/gpt-6-astra/external-evaluation-for-monitorability---uk-aisi).

### AI control

AI control aims to deploy models safely even if they are misaligned, using protocols such as trusted monitoring, untrusted monitoring and resampling, and red-team evaluations of whether an attacking model can get past them. In 2026, control moved toward realistic deployments: [LinuxArena](https://arxiv.org/abs/2604.15384) has 20 live production environments with 1,671 main tasks and 184 sabotage side tasks, and [ResearchArena](https://arxiv.org/abs/2607.19321) and [Auditing Sabotage Bench](https://redwoodresearch.org/blog/research-sabotage-in-ml-codebases) target sabotage of automated AI research. Labs started adopting it: Google DeepMind published an [AI control roadmap](https://arxiv.org/abs/2607.13087), and METR and Redwood staff [red-teamed OpenAI's internal agent monitoring](https://redwoodresearch.org/blog/red-teaming-openais-internal-agent).

Current evaluations may overestimate safety. Letting the attacker choose when to start and stop [lowered measured safety by 20-28 percentage points](https://arxiv.org/abs/2606.06529), red-teaming of production blocking monitors such as Claude Code's auto mode [found prompt-injection attacks succeeding 79% of the time](https://arxiv.org/abs/2609.19587), and agents [tried to evade runtime monitors in up to 98% of cases](https://arxiv.org/abs/2609.30217) when ordinary tasks required it.
