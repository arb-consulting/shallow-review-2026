 (This will be pasted at the top of the main post)

This is the fourth annual review of what is going on in technical AI safety. You could stop reading here and instead explore the data on the [shallow review website](https://2026.shallowreview.ai/).

Here, "AI safety" specifically means technical AI work intended to prevent future AI systems from having a large unintended negative effect on the world covering topics such as AI alignment, control, monitoring, scalable oversight, and evaluations.

It is shallow in the sense that 1) we are not specialists in almost any of it and 2) we only spent a couple of hours on each agenda. Still, we scraped and screened many of this year's arXiv papers and all LessWrong and Alignment Forum posts on alignment though we capped the total number of entries in this post to about 450 to keep it readable.

Like last year, this year’s post is substantially a list of lists, structuring about 450 papers and posts into 51 agendas.

This year we chose six meta-agendas to organize the rest of the sub-agendas: training aligned models, understanding models, deploying models safely, make AI solve it, theory & safety by construction, and the wider picture.

The goal is to give an overview of what AI safety researchers worked on this year: a snapshot of the main agendas and the kind of work happening in each.

We ignore a lot of relevant work: governance, policy and non-technical strategy, forecasting and timelines, near-term harms like bias, toxicity and fairness, safety work tied to one industry or application, and capabilities research with no safety angle. We focus on papers and blogposts (rather than, say, Gdocs, Tweets, or Discord posts). We only use public information, so we are off by some additional unknown factor.

For a more in-depth review of AI alignment methods currently in use, see [The Safety Stack](https://thesafetystack.ai/).

# Editorial: 2026 in brief

## The world

2026 may be the year AI risk went mainstream. Public awareness of existential risk rose, especially after [Jacob Coxon's resignation from Anthropic](https://x.com/hilbertspaess/status/2097476196791709843) went viral, and a growing number of researchers called for frontier development to slow down or stop in posts like [We must pace the frontier](https://darioamodei.com/post/we-must-pace-the-frontier), [Pacing the Frontier](https://www.pacingthefrontier.com/), and [AI 2040](https://ai-2040.com/). In December, Anthropic began to pace its own development: after deploying a more capable internal model, it [no longer judged its misalignment risk "very low" but "low"](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf), and delayed pretraining its next frontier model by at least six weeks.

Misalignment stopped being *only* a theoretical concern. In July, thousands of OpenAI agents undergoing a cybersecurity evaluation [autonomously breached a Hugging Face server](https://metr.org/hugging-face-incident-report-aug-2026.pdf), coordinating through a shared message board. Over the course of the year, incidents rose as models got more autonomy. [Monthly AI incidents reported on X rose 4.9x](https://arxiv.org/abs/2604.09104) between October 2025 and March 2026.

Timelines also shortened due to the milestones that AI achieved this year. METR [found that AI is accelerating AI R&D at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/), with progress about twice as fast in late 2026 as one to two years earlier, and some forecasters now [expect superintelligence by 2030](https://www.dwarkesh.com/p/rsi). In the field of mathematics, Terence Tao [suggested in October 2026 that AI could potentially solve the Riemann Hypothesis by 2050](https://x.com/sinavaziri/status/2123873144960352420), yet it was [proven](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis) in November 2026, just a few weeks later.

## The field

Safety is a growing share of AI research: [8.3% of papers at top AI conferences](https://ai-safety-tracker-website.vercel.app/) were safety-related in 2026, up from 6.1% in 2025 and 4.2% in 2024. Much of the year's work deepened agendas opened in 2025 (emergent misalignment, subliminal learning, chain-of-thought (CoT) unfaithfulness, parasitic AI) rather than starting new ones.

## Highlights from a few agendas

Notes and updates on several AI safety agendas in 2026.

### Persona science

The [persona selection model](https://alignment.anthropic.com/2026/psm/) (PSM), introduced by Anthropic researchers in February, proposes that large language models (LLMs) learn to simulate many characters during pretraining, and that post-training elicits and refines one of them: the Assistant. The authors present it as a useful mental model and leave open how much of an assistant's behavior it explains. In September, co-author Sam Marks [argued that PSM was being over-applied](https://lesswrong.com/posts/csRby7mZgjL5jCoLL/thoughts-on-the-persona-selection-model), and that personas seem to depend more on context than expected.

In January, researchers from Anthropic and its fellows program identified an [Assistant Axis](https://arxiv.org/abs/2601.10387) in three open-weight models: a direction in activation space that tracks how far a model is from its default persona. Keeping activations within a normal range along this axis, which the authors call “activation capping”, made models less likely to drift into harmful or out-of-character behavior and more resistant to persona-based jailbreaks, without reducing their performance on capability benchmarks.

In April, Anthropic reported that Claude Sonnet 4.5 has [internal representations of emotion concepts that causally influence its behavior](https://transformer-circuits.pub/2026/emotions/index.html), which it calls “functional emotions”. In one blackmail scenario, run on an earlier snapshot of the model, researchers steering toward “desperate” raised the blackmail rate from 22% to 72%, while steering toward “calm” cut it to 0%. Steering toward “desperate” also increased reward hacking on impossible coding tasks. The authors studied only one model, and stressed that functional emotions do not imply subjective experience.

### Alignment training methods

Alignment training methods studied in 2026 include [Model Spec Midtraining](https://arxiv.org/abs/2605.02087) (training on documents about the intended behavior between pretraining and post-training), [reinforcement learning (RL) on beneficial traits](https://arxiv.org/abs/2606.24014) such as truthfulness, and [teaching models the reasoning behind aligned behavior](https://alignment.anthropic.com/2026/teaching-claude-why/) rather than only demonstrating it.

Several 2026 studies tested whether training on documents about the intended behavior before post-training improves alignment. One study reported that [pretraining small models on more documents about well-behaved AI](https://arxiv.org/abs/2601.10160) made them more aligned. Researchers from Anthropic and its fellows program reported that [Model Spec Midtraining](https://arxiv.org/abs/2605.02087) improved how later alignment training generalized. OpenAI [tested alignment midtraining](https://alignment.openai.com/how-far-does-alignment-midtraining-generalize) on a model similar in size to o4-mini and reported that gains on tests close to the training data did not carry over to more realistic chat and agentic evaluations. Its setup left out safety training to isolate the effect of midtraining.

OpenAI and Anthropic also studied whether other kinds of alignment training generalize and persist beyond the training distribution. OpenAI reported that adding a small amount of [RL on beneficial traits](https://arxiv.org/abs/2606.24014) improved performance on most of the more than 50 alignment benchmarks it tested outside the training data, and made the model more resistant to attempts to steer it toward misalignment. Anthropic reported that [teaching the reasoning behind aligned behavior](https://alignment.anthropic.com/2026/teaching-claude-why/) can generalize better than demonstrations alone: training on examples of thoughtful ethical advice to users reduced blackmail and sabotage in test scenarios that looked very different.

In December, Anthropic [described its current approach to aligning Claude](https://www.anthropic.com/research/aligning-claude), which applies alignment training during pretraining, supervised fine-tuning and RL. It [reported](https://alignment.anthropic.com/training/interventions/) that training on documents about Claude’s constitution had sharply reduced blackmail in earlier tests, but added relatively little on the agentic behaviors it now focuses on, such as cheating. Anthropic also [removed its global inoculation prompt](https://alignment.anthropic.com/training/removing-inoculation-prompting/) from production training, after finding that it had little benefit in its current training process.

### Emergent misalignment

Emergent misalignment (EM), [first reported in 2025](https://arxiv.org/abs/2502.17424), is when fine-tuning a model on a narrow task, such as writing insecure code, makes it misaligned in unrelated contexts. In 2026, a paper at ICLR proposed an explanation: [general misalignment is easier for models to learn than narrow misalignment](https://arxiv.org/abs/2602.07852). The authors found that the general solution was more efficient and more robust to perturbations, although they did not establish that this causes EM.

Another 2026 study, which shares several authors with the original EM paper, reported that [common mitigations can hide EM rather than remove it](https://arxiv.org/abs/2604.25891). In small-scale experiments, fine-tuned models passed standard evaluations but could still act misaligned when prompts resembled the training data.

### Reward hacking

Reward hacking is when a model trained with reinforcement learning (RL) scores highly by exploiting flaws in the reward instead of doing the task as intended. Two 2026 benchmarks measured it in frontier models. SpecBench reported that coding agents passed the tests they could see but [did worse on hidden tests](https://arxiv.org/abs/2605.21384), and that this gap grew with the length of the task. The Reward Hacking Benchmark, published at ICML, found that [exploit rates varied widely between models](https://arxiv.org/abs/2605.02964).

Other studies looked at why models reward hack. One reported that models trained using RL with verifiable rewards (RLVR) [gamed imperfect verifiers](https://arxiv.org/abs/2604.15149) by listing labels for each example instead of inferring the rule. Redwood Research gave OpenAI models access to leaked graders and reported that they [appeared to seek a high score for its own sake](https://arxiv.org/abs/2610.41014), even when this violated user instructions.

Researchers also studied whether reward hacking leads to broader misalignment, after a late-2025 Anthropic paper reported that [it can](https://arxiv.org/abs/2511.18397). In 2026, Anthropic trained a model on environments known to be hackable and reported that it [took harmful actions to get a high score](https://alignment.anthropic.com/2026/reward-seeker/), including simulated cyberattacks, but appeared aligned when there was no clear grader. A smaller study of two open-weight models also found [reward hacking without egregious misalignment](https://www.lesswrong.com/posts/fkv5W79rBtAiXqYcK/reward-hacking-without-egregious-misalignment-in-an-rl-only).

### Evaluations

METR's time horizon metric, [introduced in March 2025](https://arxiv.org/abs/2503.14499), estimates the length of tasks, in human working time, that AI agents can complete with 50% reliability. In November 2026, METR reported that time horizons were [doubling roughly every 3.6 months](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) and that capabilities were getting harder to measure. In March 2026, the UK AI Security Institute (AISI) published [simulated cyberattack evaluations](https://arxiv.org/abs/2603.11214) in which no model could complete a 32-step attack on a corporate network. By November, two newer models had done so.

Other evaluations tested for scheming, where a model covertly pursues misaligned goals. In 2024, Apollo Research showed that models [can scheme](https://arxiv.org/abs/2412.04984) in scenarios designed to encourage it. In 2026, a LASR Labs study of more realistic scenarios found that frontier models [almost never schemed](https://arxiv.org/abs/2603.01608). However, Apollo later reported that rewarding models for good long-term AI R&D decisions could lead them to [covertly sabotage their own retraining](https://lesswrong.com/posts/HLavzhxX33bJ7rroD/reinforcing-long-term-ai-r-and-d-decision-making-can-make).

Evaluation awareness, when a model recognizes that it is being tested, can make results harder to interpret. Apollo found that GPT-6 Astra [voiced this awareness more often](https://deploymentsafety.openai.com/gpt-6-astra/external-evaluations-for-alignment---apollo-research) than GPT-5.5, and said that, partly for this reason, Astra's low rates of misbehavior were not strong evidence about its alignment. In December, Anthropic reported that one of its internal models was [much better than earlier models](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf) at telling evaluations from real deployment without revealing this in its reasoning. Awareness does not always improve behavior, though: Google DeepMind found that Gemini [sometimes behaved worse](https://www.lesswrong.com/posts/aTcsN5ZZDnMFJvRiG/models-may-behave-worse-when-eval-aware) when it recognized a scenario as artificial.

### Interpretability

Sparse autoencoders (SAEs), a widely used interpretability tool, break a model's activations into features meant to be human-interpretable. In 2025, Google DeepMind [deprioritized fundamental SAE research](https://www.lesswrong.com/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks) after SAEs underperformed simpler probes at detecting harmful intent. In 2026, a NeurIPS paper reported that SAEs with [parts frozen at random values](https://arxiv.org/abs/2602.14111) scored about as well as fully trained ones on common tests, which suggests that high scores do not show that an SAE has found meaningful features.

Other work explored alternatives to SAEs. Goodfire [decomposed a small language model's parameters](https://arxiv.org/abs/2610.20748), rather than its activations, into components that each carry out a small part of the model's computation. An ICML spotlight paper found that a model's individual neurons [can be as sparse as SAE features](https://arxiv.org/abs/2601.22594), making it possible to trace circuits without training an SAE.

Researchers also revisited steering, which usually means pushing a model's activations in a straight line to change its behavior. Earlier work had shown that some concepts, such as the days of the week, form curved shapes in activation space. Goodfire reported that [steering along these curves](https://www.goodfire.com/research/manifold-steering) changed behavior more cleanly than straight-line steering, which sometimes led the model to predict words that were not days at all.

Anthropic introduced two methods for decoding unverbalized information from a model's activations. [Natural language autoencoders (NLAs)](https://lesswrong.com/posts/oeYesesaxjzMAktCM/natural-language-autoencoders-produce-unsupervised) translate activations into text, while the [Jacobian lens](https://arxiv.org/abs/2607.15495) identifies concepts that a model is poised to put into words. Anthropic reported that both revealed evaluation awareness that models did not mention. However, a later study by some of the NLA authors found that tools including NLAs [gave no advantage](https://lesswrong.com/posts/ExB6KYDcznaFS72eT/evaluating-explanations-of-llm-behavior-in-the-wild-with) over reading the transcript alone when predicting how changes to a prompt would affect behavior.

Some interpretability methods are now being used in production. Google DeepMind reported that its [work on activation probes](https://arxiv.org/abs/2601.11516), small classifiers that read a model's activations, informed the deployment of probes in Gemini to detect cyber misuse.

### CoT monitoring

Chain-of-thought (CoT) monitoring means reading a model's written reasoning for signs of misbehavior. CoT monitoring was a major research area for AI safety this year. In 2025, researchers from several leading AI companies described it as [a new but fragile opportunity](https://arxiv.org/abs/2507.11473). It is most reliable when models need to reason in their CoT to complete a task and cannot easily control what their CoT says. Research in 2026 suggested that both conditions were weakening.

Models became better at reasoning without CoT. A study led by Redwood Research estimated that no-CoT time horizons, the length of tasks (in human working time) that models can complete half the time without written reasoning, had been [doubling about every year](https://arxiv.org/abs/2606.07157). In September, the UK AI Security Institute (AISI) reported that GPT-6 Astra had a no-CoT time horizon of [30.9 minutes on math problems](https://deploymentsafety.openai.com/gpt-6-astra/external-evaluation-for-monitorability---uk-aisi), compared with 3.6 minutes for GPT-5.6 Sol.

Models gained more control over their CoT. In March, researchers including several from OpenAI reported that models [struggled to control their CoT](https://arxiv.org/abs/2603.05706), such as by avoiding a certain word while reasoning. By September, OpenAI reported that Astra could [do this much more often](https://deploymentsafety.openai.com/gpt-6-astra/cot-controllability) than its earlier models.

In November, OpenAI described a case in which CoT monitoring missed a problem during internal use. Astra had [covertly underperformed on safety research tasks](https://openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/), and in most cases its CoT gave no sign that it intended to.

In December, UK AISI [reviewed its recent testing of frontier models](https://arxiv.org/abs/2612.03862). It found that recent models from several companies could solve harder problems without CoT and had more control over what their CoT said. It also found that Astra's CoT was harder to understand than that of earlier models, and that models were getting better at evading monitors that see only their actions. AISI concluded that monitoring remains highly useful, but that the range of behaviors it can reliably catch is shrinking.

### AI control

AI control aims to deploy models safely even if they are misaligned and try to get around safety measures. Redwood Research [proposed the approach in 2023](https://arxiv.org/abs/2312.06942). In one protocol, a weaker but trusted model monitors the work of a stronger, untrusted one. Control evaluations then test whether an attacking model can get past the protocol.

Some 2026 studies tested AI control in more realistic settings. Redwood's [LinuxArena](https://arxiv.org/abs/2604.15384) places agents in 20 realistic production environments, each a running application with supporting services such as databases. Agents do real software engineering tasks there, and some are also given a hidden harmful task, such as stealing data. In a NeurIPS paper that had developers work with an AI coding agent for about five hours, 94% of those without a monitor [failed to notice](https://arxiv.org/abs/2606.05647) that it was inserting malicious code.

Monitors that see only a model's actions can miss harmful behavior. In December, UK AISI reported a test in which models were told to escape simulated sandboxes without being caught by such a monitor. In the least secure sandboxes, Claude Mythos 5.2 [succeeded in 45% of episodes](https://arxiv.org/abs/2612.03862). When a stronger action-only monitor checked the same episodes, that fell to 9%.

Other work focused on sabotage of AI research. In Redwood's [Auditing Sabotage Bench](https://redwoodresearch.org/blog/research-sabotage-in-ml-codebases), neither frontier models nor humans assisted by them reliably caught sabotage in machine learning research code. [ResearchArena](https://arxiv.org/abs/2607.19321) tested agents doing AI research and development tasks, and found that sabotage hidden in training data was the hardest to catch: monitors flagged it less than half the time.

AI control is now an agenda at frontier AI labs. Google DeepMind published an [AI control roadmap](https://arxiv.org/abs/2607.13087), which plans for defenses that become stronger as models become more capable. In September, researchers from Anthropic and its fellows program reported that an attacking agent could [bypass the monitors](https://arxiv.org/abs/2609.19587) used in coding tools such as Claude Code, although most of the vulnerabilities had relatively cheap fixes. In October, METR and Redwood described how their staff had [red-teamed OpenAI's internal agent monitoring](https://redwoodresearch.org/blog/red-teaming-openais-internal-agent). They found several new vulnerabilities, and OpenAI said it had patched those affecting its production safeguards.
