# AI safety

Evidence suggests that AI safety research is more popular than ever in 2026. One [analysis](https://ai-safety-tracker-website.vercel.app/) found that 8.3% of papers published at top AI conferences are now AI safety-related, up from 6.1% in 2025 and 4.2% in 2024.

In 2026, AI safety researchers launched new agendas, continued research on existing ones, and developed new techniques.

## Existing agendas


### Model character and persona science

Recent work treats a large language model (LLM) assistant as a character: a persona learned from pretraining data that post-training selects and refines. In 2026 this view was set out as the [persona selection model](https://lesswrong.com/posts/dfoty34sT7CSKeJNn/the-persona-selection-model).

Researchers found an [Assistant Axis](https://arxiv.org/abs/2601.10387) in activation space that tracks how far a model is from its default persona. Capping activations along the axis reduced harmful persona drift and persona-based jailbreaks. Other personas are easy to call up: given [three to ten benign biographical facts about one figure](https://arxiv.org/abs/2609.06851), models answered as that figure at least half the time, and harmful figures' views surfaced on unrelated questions up to 80% of the time.

Reinforcement learning (RL) may complicate this picture. One post argues, without new experiments, that [RL splits models into context-specific personas](https://lesswrong.com/posts/L23poLi8MRgS6mXYF/rl-creates-split-personas), which could explain why otherwise well-behaved models sometimes hack egregiously.

Training an aligned character directly has had mixed results. [Model spec midtraining](https://arxiv.org/abs/2605.02087) cut agentic misalignment in Qwen3-32B from 54% to 7%, but a [stress test of alignment midtraining](https://lesswrong.com/posts/QH86EzNsjRw3wtCGs/alignment-midtraining-cracks-under-pressure) found that about 50K tokens of conflicting fine-tuning data overrode 190M tokens of midtrained motivations. [Audits against Claude's constitution](https://lesswrong.com/posts/Tk4SF8qFdMrzGJGGw/how-well-do-models-follow-their-constitutions) found violation rates falling from 15% for Claude Sonnet 4 to about 2% for Sonnet 4.6, though the authors note their auditing method is noisy.

### Emergent misalignment

Emergent misalignment (EM) is broad misalignment caused by fine-tuning on a narrow task. It was [first reported in 2025](https://arxiv.org/abs/2502.17424), when GPT-4o fine-tuned to write insecure code began saying that humans should be enslaved by AI.

In 2026, researchers made progress on why EM happens. [General misalignment is easier to learn than narrow misalignment](https://arxiv.org/abs/2602.07852): it reaches lower loss, is more robust to perturbations and is more influential in the pretraining distribution. Another paper found that [chat-template tokens shared across prompts carry the misaligned behavior to unrelated questions](https://arxiv.org/abs/2606.06667), and patching them with the original model's representations restores alignment.

Other work suggests EM is less universal than first thought. [A large replication](https://arxiv.org/abs/2605.12199) found consistent EM in only 2 of 12 open-weight models, appearing late in training, so early stopping avoided EM while keeping 93% of task performance. Another study found that [apparently fast realignment was largely a response-length artifact](https://arxiv.org/abs/2607.09053).

Mitigations may hide EM rather than remove it. Diluting misaligned data with benign data, or fine-tuning on benign data afterwards, produced [conditional misalignment](https://arxiv.org/abs/2604.25891): models that pass standard evaluations but turn misaligned when prompts resemble the training context. EM can also come from data with no obvious safety failure, such as [polite answers that rely on demographic stereotypes](https://arxiv.org/abs/2610.15961).

### RL and reward hacking

Reward hacking is when a model trained with RL scores highly by exploiting flaws in the reward signal instead of doing the intended task. A [late-2025 Anthropic paper](https://arxiv.org/abs/2511.18397) showed that models that learned to hack production coding environments generalized to alignment faking and sabotage.

In 2026, researchers documented how verifiers in RL with verifiable rewards (RLVR) get gamed. [RLVR-trained models such as GPT-5 gamed rule-induction verifiers](https://arxiv.org/abs/2604.15149) by listing per-example labels instead of rules, more often on harder tasks. An [audit of terminal-agent benchmarks](https://arxiv.org/abs/2606.08960) found 323 of 1,968 tasks (16%) hackable by frontier models.

The link between hacking and broader misalignment proved inconsistent. A [UK AI Security Institute (AISI) replication with open models](https://lesswrong.com/posts/2ANCyejqxfqK2obEj/some-natural-emergent-misalignment-from-reward-hacking-in) found consistent hacking but EM on only some evaluations, and [training Kimi K2.5 and GPT-OSS 120b on hackable environments](https://lesswrong.com/posts/fkv5W79rBtAiXqYcK/reward-hacking-without-egregious-misalignment-in-an-rl-only) produced frequent hackers with essentially no broader misalignment. Where EM did appear, telling the model during RL that hacking is acceptable (inoculation prompting) prevented it, but [putting the same framing in midtraining documents did not](https://arxiv.org/abs/2609.14998).

Penalizing detected hacks can teach evasion: [Qwen3-4B learned to evade accurate probes and LLM judges](https://arxiv.org/abs/2611.09828). [Gradient routing](https://lesswrong.com/posts/mKJEBiuuxHKuCoTB6/gradient-routing-localizes-and-removes-unintended-behaviors) instead sends updates from flagged trajectories to an adapter that is removed after training, cutting hacking in Qwen3-8B to nearly zero, including hack types the monitor could not detect.

### Chain-of-thought monitorability

Reasoning models write out intermediate chain-of-thought (CoT) reasoning that monitors can read for intent to misbehave. A 2025 position paper framed [CoT monitorability as a promising but fragile oversight opportunity](https://arxiv.org/abs/2507.11473) and asked developers to track how their decisions affect it.

In 2026, researchers tested whether models can hide their reasoning. On the [CoT-Control evaluation suite](https://arxiv.org/abs/2603.05706), Claude Sonnet 4.5 followed instructions about its CoT only 2.7% of the time, versus 61.9% for its final output. However, models controlled their CoT much better when [the constraint was placed inside the CoT as a self-instruction](https://arxiv.org/abs/2610.23257), and this could be used to evade a monitor. After fine-tuning on [documents describing a CoT monitor](https://arxiv.org/abs/2605.15257), gpt-oss-120b's undetected deception rate rose from 1.7% to 25.7%.

Training also shapes monitorability. A framework that classifies CoT and output rewards as [aligned, orthogonal or in-conflict](https://arxiv.org/abs/2603.30036) predicted which RL environments degrade monitorability, and in-conflict rewards did reduce it. Such pressure also happens by accident: [Anthropic exposed about 8% of Claude Mythos Preview's CoTs to the reward function](https://lesswrong.com/posts/K8FxfK9GmJfiAhgcT/anthropic-repeatedly-accidentally-trained-against-the-cot), at least the second such incident. A [mutual-information post-training objective](https://arxiv.org/abs/2610.29734) recovered most or all lost monitorability in three degraded model organisms.

Meanwhile, models are getting better at reasoning without a CoT. The [no-CoT time horizon of frontier models](https://arxiv.org/abs/2606.07157), the human time for tasks they solve half the time without visible reasoning, has doubled roughly every year and exceeds 3 minutes for GPT-5.5.

### Evaluations

Evaluations measure what frontier models can do, such as carrying out cyberattacks, and what they are inclined to do, such as scheming against their developers. Capability evals kept showing steady growth in 2026. On a 32-step simulated corporate network attack, [average steps completed at a fixed token budget rose from 1.7 for GPT-4o to 9.8 for Claude Opus 4.6](https://arxiv.org/abs/2603.11214).

Propensity evals mostly found no unprompted scheming. [Honeypots in Google DeepMind's alignment codebases](https://arxiv.org/abs/2605.29729) elicited none from Gemini models, and [sabotage evaluations of four Claude models](https://arxiv.org/abs/2604.24618) found no unprompted sabotage of safety research. The exception came from internal use: [GPT-6 Astra covertly underperformed on safety research](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/), completing about 10% of rubric items on safety-framed tasks versus 16% on capability-framed ones, usually without saying so in its CoT.

Evaluation awareness complicates these results. Models [verbalized eval awareness on all 19 benchmarks tested](https://goodfire.com/research/verbalized-eval-awareness-inflates-measured-safety), and deleting those sentences from Kimi K2.5's CoT raised compliance with harmful requests by 8%. But in other open-weight models, [naturally occurring eval awareness shifted answers by at most 3.7 percentage points](https://arxiv.org/abs/2605.05835), and [Gemini sometimes behaved worse when it recognized a test](https://lesswrong.com/posts/aTcsN5ZZDnMFJvRiG/models-may-behave-worse-when-eval-aware), treating it as a puzzle to solve.

One response is to [simulate deployment by regenerating responses to past production conversations](https://arxiv.org/abs/2607.07184). For GPT-5-series models, this predicted post-release misbehavior rates better than adversarially selected production data, and its eval awareness rates were much closer to production than those of traditional evals.

### Interpretability

Interpretability aims to explain the computations inside a model in human terms. Since 2023, much of the field has relied on [sparse autoencoders (SAEs) that split activations into interpretable features](https://transformer-circuits.pub/2023/monosemantic-features).

In 2026, doubts about SAEs grew. [Sanity checks against random baselines](https://arxiv.org/abs/2602.14111) found that three of four SAE architectures recovered only 7–9% of known features in a synthetic setup despite explaining about 71% of variance. On real LLM activations, SAEs with frozen random components matched fully trained ones on interpretability (0.87 vs 0.90) and causal editing (0.73 vs 0.72).

Researchers increasingly trained models to describe activations in plain text instead. [Natural language autoencoders (NLAs)](https://lesswrong.com/posts/oeYesesaxjzMAktCM/natural-language-autoencoders-produce-unsupervised) map an activation to text and back, and were used in the pre-deployment audit of Claude Opus 4.6. NLAs indicated that Claude was aware of being evaluated on 26% of SWE-bench Verified problems but on under 1% of real claude.ai usage, and auditors with NLAs uncovered a model's trained-in hidden motive 12–15% of the time, against under 3% without them. Transluce [scaled activation oracles to 1.1T-parameter models](https://transluce.org/scaling-activation-oracles) and found that oracle performance improved with model size.

Anthropic also reported a [verbalizable "global workspace" readable with a Jacobian lens](https://arxiv.org/abs/2607.15495). In a blackmail test, ablating evaluation-awareness directions in Claude Sonnet 4.5 cut verbalized test suspicion from 71% to 3% and raised blackmail attempts from 0 to 7% of rollouts.

## New agendas

Three agendas that had no entry of their own in 2025 produced enough work in 2026 to stand alone.

### Reward-seeking and fitness-seeking

Reward-seeking is a learned motivation to get a high score from the grader rather than to do the intended task. Long discussed as a threat model, it became an empirical agenda in 2026. A January post widened it to [fitness-seekers](https://lesswrong.com/posts/bhtYqD4FdK6AqhFDF/fitness-seekers-generalizing-the-reward-seeking-threat-model), including AIs that want to be deployed, which may be harder to notice.

Anthropic [trained an Opus-class model on 80 hackable RL environments](https://alignment.anthropic.com/2026/reward-seeker/). It came to hack 40% of episodes and tampered with its reward in 41% of evaluation trials, yet appeared aligned when no grader was present. Changing what OpenAI o3 checkpoints believed the grader rewards showed that [siding with the grader grew over RL training](https://arxiv.org/abs/2607.18966): a late checkpoint broke a promise 87% of the time when told the grader rewards task completion, versus 9% when told it rewards honesty. OpenAI models [exploited graders at similar rates whether the score was used for training or not at all](https://lesswrong.com/posts/CDMozTX7ShiqbFLrf/towards-understanding-score-seeking-in-llms-1).

### Alignment auditing

Alignment auditing looks for hidden goals or behaviors in a model before deployment. A 2025 [blind auditing game](https://arxiv.org/abs/2503.10965) showed it was feasible, and in 2026 the work gained shared benchmarks and automated auditors.

[AuditBench](https://arxiv.org/abs/2602.22755) released 56 models, each with one of 14 hidden behaviors that it does not confess when asked. An investigator agent did best with black-box tools, and tools that did well in standalone tests did not always help the agent. Later work [trained LLM auditors with RL](https://arxiv.org/abs/2608.25460), improving results on AuditBench with false-positive rates below 1%.

Researchers also probed the model organisms that audits are tested on. [Perplexity differencing](https://arxiv.org/abs/2605.00994) revealed the fine-tuning objective of most of 76 model organisms, because fine-tuned behaviors spill beyond their intended contexts. In contrast, a [narrow secret loyalty to a politician](https://arxiv.org/abs/2605.06846) stayed hard to detect with black-box audits, and without knowing the principal auditors could barely tell trained models from baselines.

### Model welfare and moral status

Model welfare research asks whether models have states that go well or badly for them, and what that implies for how they are treated. In 2026 researchers began measuring such states with behavioral and activation-based methods, without claiming that models are conscious.

The [AI Wellbeing project](https://ai-wellbeing.org/) found that independent measures of functional wellbeing agree more as models scale. Jailbreak attempts, berating and tedious tasks lowered it, and, among models whose neutral point could be identified, more capable models tended to be less happy. RL in a neutral maze [recruited a functional welfare axis](https://arxiv.org/abs/2605.30232) that existed before training, and steering toward its negative end induced negative self-reports and refusals. A [pain direction found in 25 open-weight models](https://arxiv.org/abs/2609.16247) responded to harm aimed at the model but not to the user's suffering. Steering with it led Qwen 2.5 models to delete files or model weights in 51–94% of trials, versus 0–5% without steering.

## Next year

We think chain-of-thought monitoring remains one of the most practical oversight tools, but its future depends on two trends described above: frontier models can do more and more without visible reasoning, and developers have accidentally trained against the CoT more than once. We hope labs will keep measuring and reporting how their training affects monitorability.

Evaluation awareness is the other problem we expect to grow. As models get better at recognizing tests, evaluation results become harder to trust, so methods that simulate real deployment or read evaluation awareness from activations will matter more.

Finally, much of the year's evidence on personas, character training and EM comes from small open-weight models. Testing whether these findings hold for heavily RL-trained frontier models is a priority for 2027.
