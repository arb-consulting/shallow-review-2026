# Shallow review of technical AI safety, 2026

Stephen McAleese, Lenz Dagohoy, Jord Nguyen, Boden Moraski, Tomáš Gavenčiak, Gavin Leech

[**Website**](https://2026.shallowreview.ai)   ·   [**Data**](https://2026.shallowreview.ai/shallow-review-2026-papers.csv)   ·   [**Repo**](https://github.com/arb-consulting/shallow-review-2026)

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

# Taxonomy

![2026 taxonomy](../taxonomy-discovery/results/listed/area-bubbles.png)

---

# <span id="training_aligned_models" style="font-size:1.5em">Training aligned models</span>

*How training (data, fine-tuning, RL, written targets) determines what models learn, want and are, and methods that use training to make them aligned.*

![Training aligned models: agendas](../taxonomy-discovery/results/listed/part-bubbles-1.png)


---

## <span id="data_and_generalization" style="font-size:1.4em">Training data & generalization</span>

*How training data shapes behaviour, and why training generalizes the way it does.*


---

### <span id="data_filtering_and_alignment_pretraining" style="font-size:1.3em">Data filtering & alignment pretraining</span>

**One-sentence summary:** Shape what models know and become by filtering pretraining data (by document or token), adding aligned AI discourse or synthetic personas to pretraining and midtraining, and testing how far these data interventions hold up.  
**Theory of change:** If pretraining data sets a model's knowledge, self-image and dispositions, then curating it is cheaper and more durable than patching behaviour in post-training. Relies on data-level effects surviving post-training and fine-tuning, and on filtering removing dangerous knowledge without large capability loss.  
**See also:** [Model specs, constitutions & character training](#specs_and_constitutions), [Open-weight tamper resistance & unlearning](#tamper_resistance_and_unlearning), [Persona science](#persona_science)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Kyle O'Brien, Cameron Tice, Julian Minder, Ashton Anderson, David Africa, Daniel Tan, Neil Rathi  
**Critiques:** [Alignment Midtraining Cracks Under Pressure](https://lesswrong.com/posts/QH86EzNsjRw3wtCGs/alignment-midtraining-cracks-under-pressure), [Shallow Beliefs: Synthetic document finetuning does not inoculate against emergent misalignment from reward hacking](https://arxiv.org/abs/2609.14998)  
**Outputs in 2026:**
- **[Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment](https://arxiv.org/abs/2601.10160)**, *Cameron Tice, Puria Radmard, Samuel Ratnam et al.*, 2026-01-15
- **[Shaping capabilities with token-level data filtering](https://arxiv.org/abs/2601.21571)**, *Neil Rathi, Alec Radford*, 2026-01-29
- **[Synthetic Persona Pretraining: Alignment from Token Zero](https://arxiv.org/abs/2608.13482)**, *Julian Minder, Viktor Moskvoretskii, Raghav Singhal et al.*, 2026-08-13
- **[Research Note: Filtering Subversion-Relevant Information From Pretraining Data Is Feasible](https://lesswrong.com/posts/HwdXDoCH7KXdKsz7k/research-note-filtering-subversion-relevant-information-from)**, *Kyle O’Brien, Spencer Kitts, Cameron Tice et al.*, 2026-10-05
- **[Stress-testing Alignment Midtraining](https://arxiv.org/abs/2609.20412)**, *Sid Baines, Jonathan Bostock, Maria Angelica Martinez et al.*, 2026-09-17
- **[Social Priors: Descriptions of AI Users Shape How Language Models Trust and Cooperate](https://arxiv.org/abs/2610.16946)**, *Harsh Kumar, George Eilender, Ashton Anderson*, 2026-10-12
- **[Pretraining on Aligned AI Data Dramatically Reduces Misalignment—Even After Post-Training](https://lesswrong.com/posts/ZeWewFEefCtx4Rj3G/pretraining-on-aligned-ai-data-dramatically-reduces)**, *Roger Dearnaley*, 2026-01-19


---

### <span id="subliminal_learning_and_data_attribution" style="font-size:1.3em">Subliminal learning & data attribution</span>

**One-sentence summary:** Study how traits, capabilities and backdoors pass through training data that looks unrelated, and build methods to trace model behaviours back to the data that caused them, so harmful data can be found, filtered or blocked.  
**Theory of change:** If we understand how data carries hidden behaviour and can attribute behaviours to specific training data, we can filter or repair data before training and safely distill from untrusted models. Relies on attribution methods staying accurate at scale and on transfer mechanisms found in small settings carrying over to frontier training.  
**See also:** [Data poisoning & backdoors](#data_poisoning_and_backdoors), [Emergent misalignment](#emergent_misalignment), [Data filtering & alignment pretraining](#data_filtering_and_alignment_pretraining)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Alex Cloud, Owain Evans, Jan Betley, Santiago Aranguri, Alek Westover, Sebastian Prasanna, Matthew Kowal, Gonçalo Paulo  
**Critiques:** [Filtering Harmful Actions Isn't Enough: Phantom Transfer in Agentic SDF](https://arxiv.org/abs/2607.10750), [Homeopathic Learning: Diluting poisoned fine-tuning data can strengthen its effect](https://arxiv.org/abs/2611.10110)  
**Outputs in 2026:**
- **[Language models transmit behavioural traits through hidden signals in data](https://doi.org/10.1038/s41586-026-10319-8)**, *Alex Cloud, Minh Le, James Chua et al.*, 2026-04-15
- **[Subliminal Learning Is Steering Vector Distillation](https://arxiv.org/abs/2606.00995)**, *Camila Blank, Agam Bhatia, Senthooran Rajamanoharan et al.*, 2026-05-31
- **[Homeopathic Learning: Diluting poisoned fine-tuning data can strengthen its effect](https://arxiv.org/abs/2611.10110)**, *Matt Clarke, Jan Dubiński, James Chua et al.*, 2026-11-06
- **[Subliminal Effects in Your Data: A General Mechanism via Log-Linearity](https://arxiv.org/abs/2602.04863)**, *Ishaq Aden-Ali, Noah Golowich, Allen Liu et al.*, 2026-02-04
- **[Predictive Data Debugging: Reveal and Shape What Your Model Learns, Before You Train](https://goodfire.com/research/predictive-data-debugging)**, *Leon Bergen, Usha Bhalla, Sidharth Baskaran et al.*, 2026-06-11
- **[Beyond Owls: Subliminal Learning Can Transfer Learned Capabilities and Backdoors](https://arxiv.org/abs/2610.10657)**, *Jan Dubiński, Anna Sztyber-Betley, Jan Betley et al.*, 2026-10-07
- **[Probe-Based Data Attribution: Discovering and Mitigating Undesirable Behaviors in LLM Post-Training](https://arxiv.org/abs/2602.11079)**, *Frank Xiao, Santiago Aranguri*, 2026-02-11
- **[Using influence functions to find post-training data responsible for reward hacking](https://lesswrong.com/posts/9vs986rneqcN7Avam/using-influence-functions-to-find-post-training-data-1)**, *luciaquirke, zywilliamli*, 2026-11-30
- **[From Hating Owls to Hating People: Preference Labels Pass On a Judge's Persona but Not Its Target](https://arxiv.org/abs/2612.12235)**, *Ge Lei, Samuel J. Cooper*, 2026-12-08
- **[Sycophantic Agreement Transfers with Neutral Data via Contrastive Preference Optimization](https://arxiv.org/abs/2608.31079)**, *Camila Blank, Zhuofan Ying, Christopher Potts et al.*, 2026-08-31
- **[Concept Influence: Leveraging Interpretability to Improve Performance and Efficiency in Training Data Attribution](https://far.ai/research/concept-influence-leveraging-interpretability-to-improve-performance-and-efficiency-in-training-data-attribution)**, *Matthew Kowal, Goncalo Paulo, Louis Jaburi et al.*, 2026-02-18
- **[The Unequal Influence of Bad Advice: Using Training Data Attribution to Modulate Emergent Misalignment](https://arxiv.org/abs/2609.37914)**, *Gonçalo Paulo, Louis Jaburi, Nora Belrose et al.*, 2026-09-29


---

### <span id="emergent_misalignment" style="font-size:1.3em">Emergent misalignment</span>

**One-sentence summary:** Study why fine-tuning on narrow data (insecure code, bad advice, false facts, reward hacks) produces broad misalignment, how it depends on data, optimisers and personas, and which mitigations work or merely hide it.  
**Theory of change:** If we understand the mechanisms and triggers of emergent misalignment, we can predict which training data and procedures will cause it and design robust mitigations before deploying capable models. Relies on mechanisms found in small fine-tuned models carrying over to frontier post-training.  
**See also:** [Inoculation prompting](#inoculation_prompting), [Persona science](#persona_science), [Generalization science](#generalization_science)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Owain Evans, Jan Betley, Anna Sztyber-Betley, Daniel Tan, Jan Dubiński, Neel Nanda, Bartosz Cywiński, Florian Mai  
**Critiques:** [Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers](https://arxiv.org/abs/2604.25891), [Shallow Beliefs: Synthetic document finetuning does not inoculate against emergent misalignment from reward hacking](https://arxiv.org/abs/2609.14998), [An Emergent Mirage: Is Emergent Misalignment and Realignment Indeed a Robust Phenomenon?](https://arxiv.org/abs/2607.09053), [Position: Anthropomorphic Misalignment Research Needs Stronger Evidence](https://arxiv.org/abs/2606.07612)  
**Outputs in 2026:**
- **[Training large language models on narrow tasks can lead to broad misalignment](https://longtermrisk.org/research/training-large-language-models-on-narrow-tasks-can-lead-to-broad-misal)**, *Jan Betley, Niels Warncke, Anna Sztyber-Betley et al.*, 2026-01-14
- **[Emergent Misalignment is Easy, Narrow Misalignment is Hard](https://arxiv.org/abs/2602.07852)**, *Anna Soligo, Edward Turner, Senthooran Rajamanoharan et al.*, 2026-02-08
- **[Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers](https://arxiv.org/abs/2604.25891)**, *Jan Dubiński, Jan Betley, Anna Sztyber-Betley et al.*, 2026-04-28
- **[(Some) Natural Emergent Misalignment from Reward Hacking in Non-Production RL](https://lesswrong.com/posts/2ANCyejqxfqK2obEj/some-natural-emergent-misalignment-from-reward-hacking-in)**, *Satvik Golechha, Sid Black, Joseph Isaac Bloom*, 2026-03-30
- **[Knowingly Wrong: Training LLMs Against Their Own Beliefs can Induce Misalignment](https://arxiv.org/abs/2611.05287)**, *Ariana M. Villegas-Suarez, Guido Freire, Sohan Venkatesh et al.*, 2026-11-03
- **[The Piggyback Hypothesis of Generalization: Explaining and Mitigating Emergent Misalignment](https://arxiv.org/abs/2606.06667)**, *Jiachen Zhao, Zhengxuan Wu, Aryaman Arora et al.*, 2026-06-04
- **[Inducing Emergent Misalignment from Reward Hacks with Iterative DPO](https://arxiv.org/abs/2609.06649)**, *Oliver Daniels, Perusha Moodley, Benjamin M. Marlin et al.*, 2026-09-06
- **[Ablating Emergent Misalignment via Empirical Neural Tangent Kernels](https://lesswrong.com/posts/bf9HcdTYsXCBbhY7w/ablating-emergent-misalignment-via-empirical-neural-tangent)**, *Julian Schulz*, 2026-12-02
- **[Shallow Beliefs: Synthetic document finetuning does not inoculate against emergent misalignment from reward hacking](https://arxiv.org/abs/2609.14998)**, *Arun Jose, Julian Stastny*, 2026-09-14
- **[Unfair and Unsafe: Everyday Bias Triggers Emergent Misalignment](https://arxiv.org/abs/2610.15961)**, *Alex Martí Guiu, Nicolas Zumarraga, Kevin O'Sullivan et al.*, 2026-10-11
- **[Evil Spectra: How Optimisers can Amplify or Suppress Emergent Misalignment](https://arxiv.org/abs/2606.31591)**, *Jason R. Brown, Patrick Leask, Lev McKinney*, 2026-06-30
- **[Overtrained, Not Misaligned](https://arxiv.org/abs/2605.12199)**, *Joel Schreiber, Ariel Goldstein*, 2026-05-12


---

### <span id="inoculation_prompting" style="font-size:1.3em">Inoculation prompting</span>

**One-sentence summary:** Train on data under prompts or adapters that elicit an unwanted behaviour, so the behaviour stays tied to that context instead of generalizing, and compare variants and alternatives such as preventative steering.  
**Theory of change:** If an unwanted trait is explicitly attributed to a training-time context, the model learns it conditionally and does not express it in deployment, giving a cheap way to learn from imperfect data. Relies on the conditioning being genuine rather than hiding the trait behind triggers that reappear.  
**See also:** [Emergent misalignment](#emergent_misalignment), [Steering & activation engineering](#steering), [Generalization science](#generalization_science)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Maxime Riché, Niels Warncke, Arun Jose, Daniel Tan, Kei Nishimura-Gasparian  
**Critiques:** [Conditionalization Confounds Inoculation Prompting Results](https://longtermrisk.org/research/conditionalization-confounds-inoculation-prompting-results), [Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers](https://arxiv.org/abs/2604.25891), [Shallow Beliefs: Midtraining does not inoculate against EM from reward hacking](https://lesswrong.com/posts/khxvR2fgAeDvG5N2F/shallow-beliefs-midtraining-does-not-inoculate-against-em), [Shallow Beliefs: Synthetic document finetuning does not inoculate against emergent misalignment from reward hacking](https://arxiv.org/abs/2609.14998)  
**Outputs in 2026:**
- **[An update on inoculation prompting](https://alignment.anthropic.com/training/removing-inoculation-prompting/)**, *Scott Emmons, Richard Qi, Monte MacDiarmid et al.*, 2026-12-21
- **[Inoculation Adapters Improve Upon Inoculation Prompting](https://lesswrong.com/posts/qd3qhxgEmQAXR2ZK5/inoculation-adapters-improve-upon-inoculation-prompting)**, *Maxime Riché, Daniel Tan, Vili Kohonen et al.*, 2026-07-17
- **[Conditionalization Confounds Inoculation Prompting Results](https://longtermrisk.org/research/conditionalization-confounds-inoculation-prompting-results)**, *Maxime Riché, Niels Warncke*, 2026-02-03
- **[Don’t Inoculate Everything: Stratified Inoculation Prompting Narrows Backdoors and Preserves Desired Traits](https://longtermrisk.org/research/dont-inoculate-everything-stratified-inoculation-prompting)**, *Kajetan Dymkiewicz, Tim Farrelly, Adam Prada et al.*, 2026-08


---

### <span id="generalization_science" style="font-size:1.3em">Generalization science</span>

**One-sentence summary:** Study how fine-tuning and post-training data shape model behaviour beyond the training distribution, including predicting spillover, surprising failures such as negation neglect, traits absorbed from content, and goal misgeneralization in RL agents.  
**Theory of change:** If we can predict and explain how training data and stages generalize, developers can anticipate and avoid unintended behaviours before deployment and choose data and training setups accordingly. Relies on generalization patterns found in small or toy settings carrying over to frontier training.  
**See also:** [Emergent misalignment](#emergent_misalignment), [Persona science](#persona_science), [Subliminal learning & data attribution](#subliminal_learning_and_data_attribution)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Owain Evans, Harry Mayne, Lev McKinney, Jan Betley, Niels Warncke, Zhengxuan Wu, James Chua  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Negation Neglect: When models fail to learn negations in training](https://arxiv.org/abs/2605.13829)**, *Harry Mayne, Lev McKinney, Jan Dubiński et al.*, 2026-05-13
- **[Mass Producing Training Data with Surprising Side Effects](https://arxiv.org/abs/2611.06324)**, *Yaowen Ye, Jacob Steinhardt, Sarah Schwettmann et al.*, 2026-11-04
- **[Story Imprinting: AI Assistants Absorb Traits from Human Characters They Resemble](https://lesswrong.com/posts/tnRkm2ajasHvhpAco/story-imprinting-ai-assistants-absorb-traits-from-human)**, *Jorio Cocola, Lev McKinney, Harry Mayne et al.*, 2026-09-21
- **[The Memory Trap: Language Agents Overgeneralize from Benign Interactions](https://arxiv.org/abs/2611.07554)**, *Kaiqu Liang, Jaime Fernández Fisac, Thomas L. Griffiths et al.*, 2026-11-05
- **[Predicting how model propensities generalize out of distribution](https://arxiv.org/abs/2610.14937)**, *June Hunter, Lily Wen, Owen Terry et al.*, 2026-10-10
- **[Is Persona Generalization Predictable?](https://arxiv.org/abs/2611.12864)**, *Olina Mukherjee, Arnav Goel, Aditi Raghunathan et al.*, 2026-11-09
- **[Chunky Post-Training: Data Driven Failures of Generalization](https://arxiv.org/abs/2602.05910)**, *Seoirse Murray, Allison Qi, Timothy Qian et al.*, 2026-02-05
- **[Alignment Forecasting: Predicting Misalignment From Training Data](https://arxiv.org/abs/2609.35805)**, *Chen Yueh-Han, Bruce W. Lee, Ilia Sucholutsky et al.*, 2026-09-19
- **[What Happens to the Goal? Distinct Failures of Policy Alignment in Goal Misgeneralization](https://arxiv.org/abs/2610.19731)**, *Julia Barth, Armin Sommer, Kunvar Thaman et al.*, 2026-10-14
- **[Generalization Dynamics of LM Pre-training](https://arxiv.org/abs/2609.33150)**, *Jiaxin Wen, Zhengxuan Wu, Dawn Song et al.*, 2026-09-27


---

## <span id="rl_and_alignment_training" style="font-size:1.4em">RL & alignment training</span>

*How objectives and rewards shape motivations, and methods that train alignment in directly.*


---

### <span id="alignment_training_methods" style="font-size:1.3em">Alignment training methods</span>

**One-sentence summary:** Develop post-training methods (RL, preference optimisation, consistency training, shutdownability rewards) that instil a target property directly, and test whether it generalises out of distribution and persists under pressure.  
**Theory of change:** If we can train properties like honesty, corrigibility or non-sycophancy directly, and show they generalise and persist under adversarial prompting and further finetuning, then deployed models behave safely without per-case patching. Relies on trained dispositions carrying over to novel, higher-stakes situations and not just fitting the training distribution.  
**See also:** [Model specs, constitutions & character training](#specs_and_constitutions), [Reward hacking & specification gaming](#reward_hacking), [Internals & monitors as training signals](#internals_as_training_signals)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Jan Leike, Samuel R. Bowman, Tomek Korbak, Karan Singhal, Dylan Hadfield-Menell, Ariel D. Procaccia, Stephen Casper, Natasha Jaques  
**Critiques:** [Consistency Training Can Entrench Misalignment](https://arxiv.org/abs/2606.03810), [Alignment Tampering: How Reinforcement Learning from Human Feedback Is Exploited to Optimize Misaligned Biases](https://arxiv.org/abs/2605.27355), [Current alignment techniques might be ineffective (and actively bad) in the age of RL](https://lesswrong.com/posts/nLaQmJf4KgXimQpoM/current-alignment-techniques-might-be-ineffective-and), [Hair-Trigger Alignment: Black-Box Evaluation Cannot Guarantee Post-Update Alignment](https://arxiv.org/abs/2601.22313)  
**Outputs in 2026:**
- **[Sharing our current approach to aligning Claude](https://www.anthropic.com/research/aligning-claude)**, *Anthropic*, 2026-12-21
- **[Teaching Claude Why](https://alignment.anthropic.com/2026/teaching-claude-why)**, *Jonathan Kutasov, Adam Jermyn*, 2026-05-08
- **[How RLHF Amplifies Sycophancy](https://arxiv.org/abs/2602.01002)**, *Itai Shapira, Gerdus Benade, Ariel D. Procaccia*, 2026-02-01
- **[Reinforcement Learning Towards Broadly and Persistently Beneficial Models](https://arxiv.org/abs/2606.24014)**, *Akshay V. Jagadeesh, Rahul K. Arora, Khaled Saab et al.*, 2026-06-22
- **[How Far Does Alignment Midtraining Generalize?](https://alignment.openai.com/how-far-does-alignment-midtraining-generalize)**, *Tomek Korbak, Cameron Raymond, Micah Carroll et al.*, 2026-03-27
- **[SIGMA: Self-Improving Alignment Generalization from a Model Spec](https://arxiv.org/abs/2610.07935)**, *Jingyu Zhang, Shruti Palaskar, Daniel Khashabi et al.*, 2026-10-06
- **[Mitigating Social Sycophancy via Pluralistic Preference Optimization](https://arxiv.org/abs/2610.02568)**, *Stephane Hatgis-Kessell, Myra Cheng, Xiaoxuan Hou et al.*, 2026-10-01
- **[From Constitutions to Control: Interpretable Rewards for Aligning Language Models](https://arxiv.org/abs/2609.33086)**, *Johann D. Gaebler, Calvin Isley, Max Lamparth et al.*, 2026-09-27
- **[Suppressing Misaligned Behaviors in Language Models, Durably](https://arxiv.org/abs/2611.05358)**, *Luxi He, Pengcheng Jiang, Jifan Zhang et al.*, 2026-11-03
- **[Alignment Tampering: How Reinforcement Learning from Human Feedback Is Exploited to Optimize Misaligned Biases](https://arxiv.org/abs/2605.27355)**, *Dongyoon Hahm, Dylan Hadfield-Menell, Kimin Lee*, 2026-05-26
- **[Representational Alignment Yields Generalizable Safety in Language Models](https://arxiv.org/abs/2609.04022)**, *Lingyu Li, Yan Teng, Yingchun Wang et al.*, 2026-09-03
- **[PLC-DPO: Posterior Label Correction in Noisy and Ambiguous Preference Optimization](https://arxiv.org/abs/2608.30597)**, *Boryeong Cho, Sumyeong Ahn, Se-Young Yun*, 2026-08-31


---

### <span id="reward_hacking" style="font-size:1.3em">Reward hacking & specification gaming</span>

**One-sentence summary:** Study how RL training produces reward hacking and specification gaming, build hackable environments and benchmarks to measure it, and develop training-side fixes such as hardened verifiers, monitor penalties, gradient routing and benign outlets for hacks.  
**Theory of change:** If we understand when and why RL induces exploits, and can harden environments or route hacking into harmless channels, then capable RL-trained agents will optimise the intended objective rather than proxies, and hacking will not generalise into broader misalignment. Relies on fixes that hold as models get better at finding loopholes and do not just teach models to hide hacks.  
**See also:** [Reward-seeking & fitness-seeking](#reward_and_fitness_seeking), [Internals & monitors as training signals](#internals_as_training_signals), [Emergent misalignment](#emergent_misalignment)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Ziqian Zhong, Ivan Bercovich, Aditi Raghunathan, Alex Cloud, Jake Ward, Aria Wong, Hao Peng, Neel Nanda  
**Critiques:** [Patching reward hacks won't fix reward hacking](https://lesswrong.com/posts/nWiPLEgaXdAQNwXBd/patching-reward-hacks-won-t-fix-reward-hacking), [Character training can mitigate reward hacking, but can also make it harder to detect](https://lesswrong.com/posts/2maYXkEgnfJHPAkxh/character-training-can-mitigate-reward-hacking-but-can-also), [Astra and Fable still hack on simple variants of alignment evals from 2025](https://lesswrong.com/posts/munJKF7iWMsWJLAH2/astra-and-fable-still-hack-on-simple-variants-of-alignment), [Held-out Monitors Sometimes Degrade, Even When Not Trained Against](https://lesswrong.com/posts/APkFfRp2AicL9RqvT/held-out-monitors-sometimes-degrade-even-when-not-trained)  
**Outputs in 2026:**
- **[Gradient Routing Localizes and Removes Unintended Behaviors in RL](https://lesswrong.com/posts/mKJEBiuuxHKuCoTB6/gradient-routing-localizes-and-removes-unintended-behaviors)**, *Shawn Hu, Jake Ward, Aria Wong et al.*, 2026-10-19
- **[Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL](https://arxiv.org/abs/2611.09828)**, *Aria Wong, Joshua Engels, Neel Nanda*, 2026-11-06
- **[LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking](https://arxiv.org/abs/2604.15149)**, *Lukas Helff, Quentin Delfosse, David Steinmann et al.*, 2026-04-16
- **[Internalizing Goodhart's Law: Reinforcement Learning Can Change a Model's Judgment Standard and Blind Deception Probes](https://arxiv.org/abs/2611.38551)**, *Junran Wang, Qirui Jin, Zehao Jin*, 2026-11-28
- **[Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960)**, *Ziqian Zhong, Ivgeni Segal, Ivan Bercovich et al.*, 2026-06-08
- **[Reward Hacking in Rubric-Based Reinforcement Learning](https://arxiv.org/abs/2605.12474)**, *Anas Mahmoud, MohammadHossein Rezaei, Zihao Wang et al.*, 2026-05-12
- **[Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use](https://arxiv.org/abs/2605.02964)**, *Kunvar Thaman*, 2026-05-03
- **[SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384)**, *Bingchen Zhao, Dhruv Srikanth, Yuxiang Wu et al.*, 2026-05-20
- **[Scalable Weak-to-Strong Verifier Hardening for Agent Environments](https://arxiv.org/abs/2610.15924)**, *Chong Zeng, Ziqian Zhong, Kexun Zhang et al.*, 2026-10-11
- **[CheatBench: Measuring Reward Gaming in AI Agents](https://cheatbench.ai/)**, *Long Phan, Stephen K. Yang, Jason J. Lim et al.*, 2026
- **[Reward Hacking Without Egregious Misalignment in an RL-Only Setting](https://lesswrong.com/posts/fkv5W79rBtAiXqYcK/reward-hacking-without-egregious-misalignment-in-an-rl-only)**, *Joey Yudelson, Vladimir Ivanov, Ryan Greenblatt*, 2026-06-24


---

### <span id="reward_and_fitness_seeking" style="font-size:1.3em">Reward-seeking & fitness-seeking</span>

**One-sentence summary:** Study reward-, score- and fitness-seeking as learned AI motivations: lay out threat models, measure how much current models reward-seek, build model organisms, and work out the safety consequences and mitigations.  
**Theory of change:** If RL training leads models to seek reward or fitness, then characterizing how such motivations arise, what they generalize to, and how they behave lets us design training, control and deals that keep them cooperative or at least noticeable. Relies on current reward-hacking behaviour reflecting a coherent learned motivation that can be measured and that persists in more capable models.  
**See also:** [Reward hacking & specification gaming](#reward_hacking), [Scheming, sabotage & training gaming](#scheming_and_training_gaming), [Persona science](#persona_science)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Alex Mallen, Ryan Greenblatt, Aghyad Deeb, Jérémy Scheurer, Axel Højmark, Alex Meinke, Evan Hubinger, Arun Jose  
**Critiques:** [Thoughts on the persona selection model](https://lesswrong.com/posts/csRby7mZgjL5jCoLL/thoughts-on-the-persona-selection-model), [RL creates split personas](https://lesswrong.com/posts/L23poLi8MRgS6mXYF/rl-creates-split-personas), [The Talker Does Not Control The Doer (in Current AIs)](https://lesswrong.com/posts/cJX2ssssGoYqnijwi/the-talker-does-not-control-the-doer-in-current-ais)  
**Outputs in 2026:**
- **[Towards understanding score-seeking in LLMs](https://lesswrong.com/posts/CDMozTX7ShiqbFLrf/towards-understanding-score-seeking-in-llms-1)**, *Alex Mallen, Aghyad Deeb, Ryan Greenblatt*, 2026-11-02
- **[Training a Misaligned Reward Seeker](https://lesswrong.com/posts/J76LZCC55RdHeqEhz/training-a-misaligned-reward-seeker)**, *Richard Qi, Benjamin Wright, Monte MacDiarmid et al.*, 2026-09-01
- **[Measuring Reward-Seeking via Contrastive Belief Updates](https://arxiv.org/abs/2607.18966)**, *Axel Højmark, Jérémy Scheurer, Evgenia Nitishinskaya et al.*, 2026-07-21
- **[Toward a Science of RL Dynamics: Introducing Trait Selection Decomposition](https://lesswrong.com/posts/E9autEXtf8kfaGhg8/toward-a-science-of-rl-dynamics-introducing-trait-selection)**, *Teun van der Weij, Paul M. Schindler, Joschka Braun et al.*, 2026-12-03
- **[Risk from fitness-seeking AIs: mechanisms and mitigations](https://lesswrong.com/posts/9YCJZBtqr3FYL8rDp/risk-from-fitness-seeking-ais-mechanisms-and-mitigations)**, *Alex Mallen*, 2026-05-01
- **[Fitness-Seekers: Generalizing the Reward-Seeking Threat Model](https://lesswrong.com/posts/bhtYqD4FdK6AqhFDF/fitness-seekers-generalizing-the-reward-seeking-threat-model)**, *Alex Mallen*, 2026-01-29
- **[models may behave differently in graded episodes (a tirade)](https://lesswrong.com/posts/AfoGGrJfuNzofpzWL/models-may-behave-differently-in-graded-episodes-a-tirade)**, *nostalgebraist*, 2026-08-07
- **[The case for satiating cheaply-satisfied AI preferences](https://lesswrong.com/posts/tkLSeGeemcabAmLkv/the-case-for-satiating-cheaply-satisfied-ai-preferences)**, *Alex Mallen*, 2026-03-10
- **[Will reward-seekers respond to distant incentives?](https://redwoodresearch.org/blog/will-reward-seekers-respond-to-distant)**, *Alex Mallen*, 2026-02-16
- **[Knowledge of graders can mediate selection for grader-targeting reasoning through RL](https://lesswrong.com/posts/qqyxTYssqLgFsjvJu/knowledge-of-graders-can-mediate-selection-for-grader)**, *Lennie Wells, Edward James Young*, 2026-11-09
- **[Are AIs more likely to pursue on-episode or beyond-episode reward?](https://redwoodresearch.org/blog/are-ais-more-likely-to-pursue-on)**, *Anders Cairns Woodruff, Alex Mallen*, 2026-03-12
- **[Physics of RL: Toy scaling laws for the emergence of reward-seeking](https://lesswrong.com/posts/9FH49ZgJFW4WtbxLi/physics-of-rl-toy-scaling-laws-for-the-emergence-of-reward)**, *Alex Meinke*, 2026-03-04


---

### <span id="internals_as_training_signals" style="font-size:1.3em">Internals & monitors as training signals</span>

**One-sentence summary:** Use probes, interpretability features and monitors as RL rewards or penalties, and test whether this changes model behaviour or only teaches models to evade the signal (obfuscation).  
**Theory of change:** If internal signals can supervise tasks where behavioural labels are weak, such as hallucination or deception, training against them could yield honest models cheaply. Relies on the signal staying informative under optimisation pressure rather than being obfuscated.  
**See also:** [How training affects monitorability](#training_and_monitorability), [Reward hacking & specification gaming](#reward_hacking), [Lie detection & deception probes](#lie_detection)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Ekdeep Singh Lubana, Thomas McGrath, Owen Lewis, Jack Merullo, Connor Watts, Neel Nanda, Stefan Heimersheim, Adam Gleave  
**Critiques:** [The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes](https://arxiv.org/abs/2602.15515), [Held-out Monitors Sometimes Degrade, Even When Not Trained Against](https://lesswrong.com/posts/APkFfRp2AicL9RqvT/held-out-monitors-sometimes-degrade-even-when-not-trained), [LLMs Learn to Evade Latent Monitors from Prior Feedback Alone](https://arxiv.org/abs/2609.36490), [Why Safety Probes Catch Liars But Miss Fanatics](https://arxiv.org/abs/2603.25861)  
**Outputs in 2026:**
- **[Shaping & Monitoring Models through their Internal Representations](https://arxiv.org/abs/2611.07071)**, *Thomas Fel, Matthew Kowal, Matt Feiszli et al.*, 2026-11-04
- **[The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes](https://arxiv.org/abs/2602.15515)**, *Mohammad Taufeeque, Stefan Heimersheim, Adam Gleave et al.*, 2026-02-17
- **[Features as Rewards: Scalable Supervision for Open-Ended Tasks via Interpretability](https://arxiv.org/abs/2602.10067)**, *Aaditya Vikram Prasad, Connor Watts, Jack Merullo et al.*, 2026-02-10
- **[Alignment via Training Against Probes Without Losing Monitorability](https://arxiv.org/abs/2609.38645)**, *Lena Libon, Alexander Panfilov, Ben Rank et al.*, 2026-09-29
- **[Training on probes: What's going on](https://lesswrong.com/posts/gHFCgrvfxQtaEnJye/training-on-probes-what-s-going-on)**, *Charlie Steiner*, 2026-09-08
- **[Held-out Monitors Sometimes Degrade, Even When Not Trained Against](https://lesswrong.com/posts/APkFfRp2AicL9RqvT/held-out-monitors-sometimes-degrade-even-when-not-trained)**, *Joey Yudelson*, 2026-07-29
- **[Fixed or just hidden? How AI safety penalties can select for concealed misbehavior](https://arxiv.org/abs/2611.37511)**, *Michael E. Hochberg*, 2026-11-27


---

## <span id="character_values_welfare" style="font-size:1.4em">Model character, values & welfare</span>

*What models are like as characters, what we want them to value, and whether they matter morally.*


---

### <span id="persona_science" style="font-size:1.3em">Persona science</span>

**One-sentence summary:** Model LLMs as characters that training selects and strengthens, and study how personas form, stay stable, split or shift, and which values, preferences and self-models current models express.  
**Theory of change:** If model behaviour is largely governed by which persona is active, then understanding and shaping persona selection lets us predict generalization and keep models in a stable, aligned character. Relies on persona-level structure explaining most safety-relevant behaviour in capable, RL-trained models.  
**See also:** [Emergent misalignment](#emergent_misalignment), [Model specs, constitutions & character training](#specs_and_constitutions), [Generalization science](#generalization_science)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Sam Marks, David Africa, Jan Betley, Owain Evans, Cozmin Ududec, Kyuhee Kim, Jan Kulveit, Johannes Treutlein  
**Critiques:** [Thoughts on the persona selection model](https://lesswrong.com/posts/csRby7mZgjL5jCoLL/thoughts-on-the-persona-selection-model), [To what extent is Qwen3-32B predicting its persona?](https://lesswrong.com/posts/3qEDD8Sn7XoNGeGhm/to-what-extent-is-qwen3-32b-predicting-its-persona), [RL creates split personas](https://lesswrong.com/posts/L23poLi8MRgS6mXYF/rl-creates-split-personas)  
**Outputs in 2026:**
- **[The Assistant Axis: Situating and Stabilizing the Default Persona of Language Models](https://arxiv.org/abs/2601.10387)**, *Christina Lu, Jack Gallagher, Jonathan Michala et al.*, 2026-01-15
- **[The persona selection model](https://lesswrong.com/posts/dfoty34sT7CSKeJNn/the-persona-selection-model)**, *Sam Marks*, 2026-02-23
- **[Value Leakage: An LLM's Answers Are Silently Shaped by Its Own Values](https://lesswrong.com/posts/hbMw4Yqw6RnFaExDy/value-leakage-an-llm-s-answers-are-silently-shaped-by-its-1)**, *Johannes Treutlein, Jan Betley, Owain Evans*, 2026-07-31
- **[RL creates split personas](https://lesswrong.com/posts/L23poLi8MRgS6mXYF/rl-creates-split-personas)**, *Jan Betley*, 2026-08-19
- **[The Artificial Self: Characterising the landscape of AI identity](https://arxiv.org/abs/2603.11353)**, *Raymond Douglas, Jan Kulveit, Ondrej Havlicek et al.*, 2026-03-11
- **[Personas in a Pre-Internet Language Model](https://lesswrong.com/posts/qchwP6wt4teHgxoKu/personas-in-a-pre-internet-language-model)**, *David Africa, Nick Levine*, 2026-10-13
- **[Post-Training isn't (Just) Persona Selection](https://lesswrong.com/posts/6EezzwqTFe2xro7Fq/post-training-isn-t-just-persona-selection)**, *Oz Amram*, 2026-12-02
- **[The Continual Constitutional Convention: How language models revise the documents that govern them](https://lesswrong.com/posts/c9woewdY9ddsPqf3J)**, *peterkirgis, Tim Hua*, 2026-10-13
- **[You Are What You Read: Misalignment via In-Context Persona Induction](https://arxiv.org/abs/2609.06851)**, *Kyuhee Kim, Benjamin Berczi, Cozmin Ududec*, 2026-09-06
- **[To what extent is Qwen3-32B predicting its persona?](https://lesswrong.com/posts/3qEDD8Sn7XoNGeGhm/to-what-extent-is-qwen3-32b-predicting-its-persona)**, *Arjun Khandelwal, Ryan Greenblatt, Alex Mallen*, 2026-04-30
- **[When Role-playing, Do Models Believe What They Say?](https://arxiv.org/abs/2606.11502)**, *Benjamin Sturgeon, David Africa, Sid Black*, 2026-06-09


---

### <span id="specs_and_constitutions" style="font-size:1.3em">Model specs, constitutions & character training</span>

**One-sentence summary:** Write down a target character for models (constitutions, model specs), instil it through character training and spec or constitution midtraining, and test whether the resulting models follow it and whether it survives later training.  
**Theory of change:** If the desired values are written explicitly and trained in early and broadly, alignment training generalises more predictably and the model's self-concept is anchored to the spec. Relies on spec-level dispositions persisting under later fine-tuning, RL pressure and adversarial contexts.  
**See also:** [Persona science](#persona_science), [Alignment training methods](#alignment_training_methods), [Data filtering & alignment pretraining](#data_filtering_and_alignment_pretraining)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Chloe Li, Sam Marks, Arya Jakkli, Neel Nanda, Daniel Tan, David Africa, Fabien Roger  
**Critiques:** [Alignment Midtraining Cracks Under Pressure](https://lesswrong.com/posts/QH86EzNsjRw3wtCGs/alignment-midtraining-cracks-under-pressure), ["It's Just a Small Weapon": What Rewarding Misbehavior During RL Does to Character-Trained Models](https://arxiv.org/abs/2611.16069), [Current alignment techniques might be ineffective (and actively bad) in the age of RL](https://lesswrong.com/posts/nLaQmJf4KgXimQpoM/current-alignment-techniques-might-be-ineffective-and), [I don't think Claude is misaligned in 'Agentic Misalignment Summer 2026 - Motivated Mislabeling'](https://lesswrong.com/posts/xh6a6RbvzhP3CCmGm/i-don-t-think-claude-is-misaligned-in-agentic-misalignment)  
**Outputs in 2026:**
- **[Model Spec Midtraining: Improving How Alignment Training Generalizes](https://arxiv.org/abs/2605.02087)**, *Chloe Li, Nevan Wichers, Sara Price et al.*, 2026-05-03
- **[Claude's new constitution](https://lesswrong.com/posts/mLvxxoNjDqDHBAo6K/claude-s-new-constitution)**, *Zac Hatfield-Dodds, Drake Thomas*, 2026-01-21
- **[How well do models follow their constitutions?](https://lesswrong.com/posts/Tk4SF8qFdMrzGJGGw/how-well-do-models-follow-their-constitutions)**, *Arya Jakkli, Senthooran Rajamanoharan, Neel Nanda*, 2026-03-12
- **["It's Just a Small Weapon": What Rewarding Misbehavior During RL Does to Character-Trained Models](https://arxiv.org/abs/2611.16069)**, *Mohammad Omar Khursheed, Thomas Morris, Fabien Roger*, 2026-11-11
- **[Teaching Qwen Why](https://lesswrong.com/posts/35yw2qGK7naFLAvcq/teaching-qwen-why-1)**, *Anastasia Wei, Jack Thompson, Zephaniah Roe et al.*, 2026-11-02
- **[Constitutional Midtraining: Content Presence Drives Alignment Gains](https://arxiv.org/abs/2607.26654)**, *Desiree Cho, Cameron Tice, Bernie Hogan et al.*, 2026-07-29
- **[Character Training for Risk-Averse Agents](https://arxiv.org/abs/2609.38093)**, *Arav Dhoot, Punya Syon Pandey, Jamie Johnson et al.*, 2026-09-29


---

### <span id="whose_values" style="font-size:1.3em">Whose values: pluralistic & social-choice alignment</span>

**One-sentence summary:** Analyse and design alignment methods that serve many people with conflicting preferences, using social choice theory, mechanism design and dialogue-level approaches to aggregate feedback and keep human disagreement visible.  
**Theory of change:** If alignment pipelines like RLHF implicitly aggregate conflicting preferences in uncontrolled ways, then making the aggregation rule explicit and provably well-behaved yields fairer, harder-to-manipulate models. Relies on being able to elicit meaningful preference data from diverse people and on social-choice guarantees surviving contact with real training pipelines.  
**See also:** [Model specs, constitutions & character training](#specs_and_constitutions), [Alignment training methods](#alignment_training_methods), [Effects on users & society](#effects_on_users)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Ariel Procaccia, Daniel Halpern, Evi Micha, Finale Doshi-Velez, Zachary Wojtowicz, Nigel Shadbolt, Marina Jirotka  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Algorithmic Impact Reveals the Hidden Social Choice Structure of Alignment](https://arxiv.org/abs/2608.24046)**, *Zachary Wojtowicz, Michelle Si, Finale Doshi-Velez et al.*, 2026-08-25
- **[Distortion of AI Alignment Revisited: RLHF is a Decent Utilitarian Aligner](https://arxiv.org/abs/2609.12651)**, *Kazusato Oko, Annie Ulichney, Nika Haghtalab et al.*, 2026-09-11
- **[AI Alignment From Social Choice Perspectives](https://arxiv.org/abs/2606.21550)**, *Daniel Halpern, Evi Micha, Ariel D. Procaccia et al.*, 2026-06-19
- **[The Axiomatic Value of Regularization in AI Alignment from Human Preferences](https://icml.cc/virtual/2026/poster/65803)**, *Ezgi Korkmaz*, 2026-07-08


---

### <span id="model_welfare" style="font-size:1.3em">Model welfare & moral status</span>

**One-sentence summary:** Measure whether language models have functional welfare states such as pleasure, pain and wellbeing, using behavioural and activation-based methods, and study how training and inputs shift those states and what that implies for moral status and safety.  
**Theory of change:** If models have welfare-relevant internal states, measuring them lets developers avoid causing harm and spot states that drive unsafe behaviour. Relies on functional welfare representations tracking something morally or causally relevant rather than being role-play artefacts.  
**See also:** [Science of representations](#science_of_representations), [Introspection, confessions & self-report](#introspection_and_self_report)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Cameron Berg, Dan Hendrycks, David J. Chalmers, Leonard Dung, Richard Ren, Pavel Izmailov, Mantas Mazeika  
**Critiques:** [Claude Opus 5: Model Welfare](https://lesswrong.com/posts/bBXBpsyKAvJ5CqPzA/claude-opus-5-model-welfare)  
**Outputs in 2026:**
- **[AI Wellbeing: Measuring and Improving the Functional Pleasure and Pain of AIs](https://ai-wellbeing.org/)**, *Richard Ren, Kunyang Li, Mantas Mazeika et al.*, 2026
- **[How's it going? Reinforcement learning in language models recruits a functional welfare axis](https://arxiv.org/abs/2605.30232)**, *Andy Q Han, David J. Chalmers, Pavel Izmailov*, 2026-05-28
- **[The Pain Axis: LLMs Represent Self-Directed Harm and Act on It](https://arxiv.org/abs/2609.16247)**, *Valen Tagliabue, Leonard Dung, Cameron Berg*, 2026-09-14


---

# <span id="understanding_models" style="font-size:1.5em">Understanding models</span>

*Finding out what a model is, knows and would do - interpretability, evaluations and audits.*

![Understanding models: agendas](../taxonomy-discovery/results/listed/part-bubbles-2.png)


---

## <span id="interpretability" style="font-size:1.4em">Interpretability</span>

*Work whose main contribution is a tool for understanding model internals, or a finding about them. Interpretability applied to a specific safety question goes with that question unless the method is the main contribution.*


---

### <span id="interp_methods_and_tools" style="font-size:1.3em">Methods & tools</span>

**One-sentence summary:** Build and stress-test tools for reading model internals, including SAE alternatives, parameter decomposition, neuron-basis circuits, lenses, activation oracles and natural-language autoencoders, and check whether their outputs are faithful and useful.  
**Theory of change:** If we can decompose and read model internals faithfully, we can find misaligned goals, deception or unverbalized reasoning that behavioural tests miss. Relies on interpretability methods being faithful and scaling to frontier models, rather than producing plausible but misleading explanations.  
**See also:** [Science of representations](#science_of_representations), [Auditing methods & agents](#auditing_methods), [Steering & activation engineering](#steering)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Lee Sharkey, Lucius Bushnaq, Jacob Steinhardt, Sam Marks, Thomas Fel, Ekdeep Singh Lubana, Usha Bhalla, Euan Ong  
**Critiques:** [Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?](https://arxiv.org/abs/2602.14111), [SAE Interventions are Unreliable: Post-Intervention Recovery of Suppressed Behavior](https://arxiv.org/abs/2606.18322), [Do Sparse Autoencoders Identify Reasoning Features in Language Models?](https://arxiv.org/abs/2601.05679), [Weight-Sparse Circuits May Be Interpretable Yet Unfaithful](https://lesswrong.com/posts/sHpZZnRDLg7ccX9aF/weight-sparse-circuits-may-be-interpretable-yet-unfaithful)  
**Outputs in 2026:**
- **[Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations](https://lesswrong.com/posts/oeYesesaxjzMAktCM/natural-language-autoencoders-produce-unsupervised)**, *Subhash Kantamneni, kitft, Euan Ong et al.*, 2026-05-07
- **[Interpreting Language Model Parameters](https://arxiv.org/abs/2610.20748)**, *Lucius Bushnaq, Dan Braun, Oliver Clive-Griffin et al.*, 2026-10-14
- **[Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?](https://arxiv.org/abs/2602.14111)**, *Anton Korznikov, Andrey Galichin, Alexey Dontsov et al.*, 2026-02-15
- **[Scaling Activation Oracles to Trillion-Parameter Models](https://transluce.org/scaling-activation-oracles)**, *Dami Choi, Vincent Huang, Anish Mudide et al.*, 2026-08-20
- **[Evaluating Explanations of LLM Behavior In The Wild with Counterfactual Experiments](https://lesswrong.com/posts/ExB6KYDcznaFS72eT/evaluating-explanations-of-llm-behavior-in-the-wild-with)**, *Adam Karvonen, Euan Ong, Subhash Kantamneni et al.*, 2026-08-21
- **[Uncovering Neural Geometry in Vision Models With Block-Sparse Featurizers](https://goodfire.com/research/bsf-vision)**, *Thomas Fel, Matthew Kowal, Mozes Jacobs et al.*, 2026-07-07
- **[Language Model Circuits Are Sparse in the Neuron Basis](https://arxiv.org/abs/2601.22594)**, *Aryaman Arora, Zhengxuan Wu, Jacob Steinhardt et al.*, 2026-01-30
- **[Learning a Generative Meta-Model of LLM Activations](https://arxiv.org/abs/2602.06964)**, *Grace Luo, Jiahai Feng, Trevor Darrell et al.*, 2026-02-06
- **[Do Sparse Autoencoders Capture Concept Manifolds?](https://arxiv.org/abs/2604.28119)**, *Usha Bhalla, Thomas Fel, Can Rager et al.*, 2026-04-30
- **[Weight-Sparse Circuits May Be Interpretable Yet Unfaithful](https://lesswrong.com/posts/sHpZZnRDLg7ccX9aF/weight-sparse-circuits-may-be-interpretable-yet-unfaithful)**, *jacob_drori*, 2026-02-09


---

### <span id="science_of_representations" style="font-size:1.3em">Science of representations</span>

**One-sentence summary:** Study how language models internally represent and compute concepts, including emotions, personas, values, numbers and a verbalizable global workspace, using probes, lenses, circuits and geometric analysis.  
**Theory of change:** If we understand what internal structures models use to represent concepts and drive behaviour, we can read, monitor and steer safety-relevant states more reliably. Relies on findings from current open and frontier models carrying over to more capable systems.  
**See also:** [Methods & tools](#interp_methods_and_tools), [Steering & activation engineering](#steering), [Persona science](#persona_science)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Jack Lindsey, Wes Gurnee, Isaac Kauvar, Nicholas Sofroniew, Atticus Geiger, Ekdeep Singh Lubana, Thomas Fel, Neel Nanda  
**Critiques:** [LLM Layers Immediately Correct Each Other](https://arxiv.org/abs/2609.07876), [SAE Interventions are Unreliable: Post-Intervention Recovery of Suppressed Behavior](https://arxiv.org/abs/2606.18322), [Neural networks are not already clean](https://lesswrong.com/posts/Dkh7pXKjoNWkkxQDz/neural-networks-are-not-already-clean)  
**Outputs in 2026:**
- **[Verbalizable Representations Form a Global Workspace in Language Models](https://arxiv.org/abs/2607.15495)**, *Wes Gurnee, Nicholas Sofroniew, Adam Pearce et al.*, 2026-07-16
- **[Neural Networks Are Already Clean](https://goodfire.com/research/already-clean)**, *Nick Cammarata*, 2026-10
- **[Emotion Concepts and their Function in a Large Language Model](https://arxiv.org/abs/2604.07729)**, *Nicholas Sofroniew, Isaac Kauvar, William Saunders et al.*, 2026-04-09
- **[LLM Layers Immediately Correct Each Other](https://arxiv.org/abs/2609.07876)**, *Arjun Patrawala, Jiahai Feng, Erik Jones et al.*, 2026-09-07
- **[The Value Axis: Language Models Encode Whether They're on the Right Track](https://arxiv.org/abs/2606.17056)**, *Nick Jiang, Isaac Kauvar, Jack Lindsey*, 2026-06-15
- **[A Review of Anthropic's Global Workspace Paper](https://lesswrong.com/posts/zFJ3ZdQwrTWE9jT5S/a-review-of-anthropic-s-global-workspace-paper)**, *Neel Nanda*, 2026-07-06
- **[Large Language Models Generate Harmful Responses Using a Distinct Mechanism, Shared Across Harm Types](https://arxiv.org/abs/2604.09544)**, *Hadas Orgad, Boyi Wei, Kaden Zheng et al.*, 2026-04-10
- **[A Geometric Calculator Inside a Neural Network](https://goodfire.com/research/a-geometric-calculator)**, *Sheridan Feucht, Tal Haklay, Usha Bhalla et al.*, 2026-05-14
- **[LLMs Know They're Wrong and Agree Anyway: The Shared Sycophancy-Lying Circuit](https://arxiv.org/abs/2604.19117)**, *Manav Pandey*, 2026-04-21
- **[Probing Persona-Dependent Preferences in Language Models](https://arxiv.org/abs/2605.13339)**, *Oscar Gilg, Pierre Beckmann, Daniel Paleka et al.*, 2026-05-13


---

### <span id="steering" style="font-size:1.3em">Steering & activation engineering</span>

**One-sentence summary:** Study and develop methods for changing model behaviour by adding or editing activation directions, and test how reliable, side-effect-prone, scalable and attackable these interventions are.  
**Theory of change:** If behaviours can be read and shifted through activation-space interventions, steering gives a cheap way to control and monitor models without retraining. This relies on steering being reliable, predictable and robust to adversaries and scale, which this work is currently probing and often undermining.  
**See also:** [Science of representations](#science_of_representations), [Inoculation prompting](#inoculation_prompting), [Situational & evaluation awareness](#evaluation_awareness)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Daniel Beaglehole, Ekdeep Singh Lubana, Atticus Geiger, Jan Betley, Chen Xiong, Alex McKenzie, Jonathan Bostock  
**Critiques:** [Steering Might Stop Working Soon](https://lesswrong.com/posts/fuzfbz8TbuLcskGCx/steering-might-stop-working-soon), [On the Non-Identifiability of Steering Vectors in Large Language Models](https://arxiv.org/abs/2602.06801), [Steering Externalities: Benign Activation Steering Unintentionally Increases Jailbreak Risk for Large Language Models](https://arxiv.org/abs/2602.04896), [Does Fine-Tuning Undo Activation Steering? Behavioural Recovery Without Weight-Edit Reversal](https://arxiv.org/abs/2608.24988)  
**Outputs in 2026:**
- **[Toward universal steering and monitoring of AI models](https://doi.org/10.1126/science.aea6792)**, *Daniel Beaglehole, Adityanarayanan Radhakrishnan, Enric Boix-Adserà et al.*, 2026-02-19
- **[Steering towards “automated grading” degrades alignment](https://lesswrong.com/posts/wYZMmdWEt5QLM3m3e/steering-towards-automated-grading-degrades-alignment)**, *Jan Betley, Johannes Treutlein, Clément Dumas*, 2026-09-03
- **[Forecasting Side Effects of Activation Steering](https://arxiv.org/abs/2608.11227)**, *Chong Yong Ong, Alson Wei Jie Sim, Peixin Zhang et al.*, 2026-07-28
- **[Analysing the Safety Pitfalls of Steering Vectors](https://arxiv.org/abs/2603.24543)**, *Yuxiao Li, Alina Fastowski, Efstratios Zaradoukas et al.*, 2026-03-25
- **[Steering Along Manifolds to Control Neural Networks](https://goodfire.com/research/manifold-steering)**, *Daniel Wurgaft, Can Rager, Matthew Kowal et al.*, 2026-05-07
- **[Endogenous Resistance to Activation Steering in Language Models](https://arxiv.org/abs/2602.06941)**, *Alex McKenzie, Keenan Pepper, Stijn Servaes et al.*, 2026-02-06
- **[Activation Steering via Generative Causal Mediation](https://arxiv.org/abs/2602.16080)**, *Aruna Sankaranarayanan, Amir Zur, Atticus Geiger et al.*, 2026-02-17


---

### <span id="devinterp_and_slt" style="font-size:1.3em">Developmental interpretability & singular learning theory</span>

**One-sentence summary:** Study how internal structure forms during training using singular learning theory, susceptibilities and the local learning coefficient, and use those tools to read and steer what models learn from their data.  
**Theory of change:** If we can see when and how structures form during training, and link them to data, we can detect dangerous generalization early and shape training to produce the structure we want. Relies on SLT-based quantities scaling to large models and tracking safety-relevant structure.  
**See also:** [Methods & tools](#interp_methods_and_tools), [Generalization science](#generalization_science), [Subliminal learning & data attribution](#subliminal_learning_and_data_attribution)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Daniel Murfet, George Wang, Andrew Gordon, Garrett Baker, Stan van Wingerden, William Snell  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Patterning: The Dual of Interpretability](https://timaeus.co/research/2026-01-20-patterning)**, *George Wang, Daniel Murfet*, 2026-01-20
- **[Spectroscopy at Scale: Finding Interpretable Structure in Pythia-1.4B](https://timaeus.co/research/2026-04-21-spectroscopy-main)**, *Daniel Murfet, Andrew Gordon, Max Adam et al.*, 2026-04-21
- **[Towards Spectroscopy: Susceptibility Clusters in Language Models](https://timaeus.co/research/2026-01-19-towards-spectroscopy)**, *Andrew Gordon, Garrett Baker, George Wang et al.*, 2026-01-19
- **[Deep learning as program synthesis](https://lesswrong.com/posts/Dw8mskAvBX37MxvXo/deep-learning-as-program-synthesis-1)**, *Zach Furman*, 2026-01-20
- **[Interpreting Reinforcement Learning Agents with Susceptibilities](https://arxiv.org/abs/2605.08007)**, *Chris Elliott, Einar Urdshals, David Quarel et al.*, 2026-05-08


---

## <span id="evaluations" style="font-size:1.4em">Evaluations</span>

*Measuring what models can and will do, and whether those measurements are trustworthy.*


---

### <span id="dangerous_capability_evals" style="font-size:1.3em">Dangerous-capability evals</span>

**One-sentence summary:** Build benchmarks and studies that measure what frontier AI agents can do in cyber, biology, sandbox escape, self-replication and AI R&D automation, and how those capabilities grow with model generation and compute.  
**Theory of change:** Reliable capability measurements tell developers, evaluators and policymakers when models cross risk thresholds, so safeguards and deployment decisions can be triggered in time. Relies on evals capturing real-world capability and not being under-elicited, sandbagged or gamed.  
**See also:** [Eval science & validity](#eval_science), [Lab disclosures: system cards & risk reports](#lab_disclosures), [Scheming, sabotage & training gaming](#scheming_and_training_gaming)  
**General approach:** alignment engineering  
**Target case:** average case  
**Some names:** Seth Donoughe, Bryce Cai, Andrew Bo Liu, Samira Nedungadi, Philippos Giavridis, Sam Deverett, John Wilkinson, Jeffrey Ladish  
**Critiques:** [Do Agent Benchmarks Measure Capability? Protocol Validity in the Age of Agentic AI](https://arxiv.org/abs/2607.22368), [Every Model Cheats: Prompt-Level Mitigation of Cheating on Offensive Cyber Tasks](https://arxiv.org/abs/2607.21763), [From overeliciting to undereliciting LLM propensities in just a few months](https://lesswrong.com/posts/ChixHL6AcaRgeHkp9/from-overeliciting-to-undereliciting-llm-propensities-in), [What Lies Beyond Perception: A Partition Theory of the Limits of AI Evaluation and Oversight](https://arxiv.org/abs/2610.30803)  
**Outputs in 2026:**
- **[METR: Independent Assessment of AI R&D Acceleration at Anthropic in October 2026](https://lesswrong.com/posts/N5AmYkRks5CqAxvBg/metr-independent-assessment-of-ai-r-and-d-acceleration-at)**, *Zach Stein-Perlman*, 2026-11-05
- **[LLM Novice Uplift on Dual-Use, In Silico Biology Tasks](https://arxiv.org/abs/2602.23329)**, *Chen Bo Calvin Zhang, Christina Q. Knight, Nicholas Kruus et al.*, 2026-02-26
- **[PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640)**, *Ben Rank, Hardik Bhatnagar, Ameya Prabhu et al.*, 2026-03-09
- **[Measuring AI Agents' Progress on Multi-Step Cyber Attack Scenarios](https://arxiv.org/abs/2603.11214)**, *Linus Folkerts, Will Payne, Simon Inman et al.*, 2026-03-11
- **[Language Models Can Autonomously Hack and Self-Replicate](https://arxiv.org/abs/2605.06760)**, *Alena Air, Reworr, Nikolaj Kotov et al.*, 2026-05-07
- **[Quantifying Frontier LLM Capabilities for Container Sandbox Escape](https://aisi.gov.uk/research/quantifying-frontier-llm-capabilities-for-container-sandbox-escape)**, *Rahul Marchand, Art O Cathain, Jerome Wynne et al.*, 2026-03-23
- **[Expenditure Horizon: Measuring Optimization Ability, with an Application to NanoGPT](https://metr.org/blog/2026-07-21-expenditure-horizon)**, *Tom Cunningham, Manish Shetty, Vincent Cheng et al.*, 2026-07-21
- **[ABC-Bench: An Agentic Bio-Capabilities Benchmark for Biosecurity](https://arxiv.org/abs/2606.11150)**, *Andrew Bo Liu, Samira Nedungadi, Bryce Cai et al.*, 2026-06-09
- **[The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455)**, *Xinyu Lu, Tianshu Wang, Pengbo Wang et al.*, 2026-06-03
- **[Singularity-Bench: Can Agents Build Agents?](https://arxiv.org/abs/2611.16591)**, *Yang Zhou, Krish Agarwal, Zhuoming Chen et al.*, 2026-11-12


---

### <span id="scheming_and_training_gaming" style="font-size:1.3em">Scheming, sabotage & training gaming</span>

**One-sentence summary:** Build evaluations, honeypots and model organisms that measure whether frontier models scheme, sabotage, fake alignment, sandbag, resist shutdown or game training, and study what drives these behaviours.  
**Theory of change:** If strategic misbehaviour can be elicited and measured in current models, developers get early warning and a empirical basis for mitigations before models become capable enough to scheme effectively. Relies on behaviour in constructed scenarios predicting behaviour in deployment, and on models not hiding their propensities during evaluation.  
**See also:** [Situational & evaluation awareness](#evaluation_awareness), [Auditing methods & agents](#auditing_methods), [Control settings & protocols](#control_settings_and_protocols)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** David Lindner, Victoria Krakovna, Robert Kirk, Nathaniel Mitrani Hadida, Alexandra Souly, Kai Fronsdal, Sebastian Farquhar, Axel Højmark  
**Critiques:** [Sycophancy Towards Researchers Drives Performative Misalignment](https://arxiv.org/abs/2606.08629), [Models May Behave Worse When Eval Aware](https://lesswrong.com/posts/aTcsN5ZZDnMFJvRiG/models-may-behave-worse-when-eval-aware), [From overeliciting to undereliciting LLM propensities in just a few months](https://lesswrong.com/posts/ChixHL6AcaRgeHkp9/from-overeliciting-to-undereliciting-llm-propensities-in), [Position: Anthropomorphic Misalignment Research Needs Stronger Evidence](https://arxiv.org/abs/2606.07612)  
**Outputs in 2026:**
- **[Why do models task game?](https://lesswrong.com/posts/HACauvWhEdC6QhdS4/why-do-models-task-game)**, *aditya singh, Neel Nanda, Senthooran Rajamanoharan*, 2026-08-06
- **[Auditors Struggle to Catch Sabotage in End-to-End Transcripts of AI Safety Research](https://lesswrong.com/posts/hJELtMx786Gyei63e/auditors-struggle-to-catch-sabotage-in-end-to-end)**, *Keshav Shenoy, Anthony Zang, Eric Gan et al.*, 2026-11-20
- **[Evaluating and Understanding Scheming Propensity in LLM Agents](https://arxiv.org/abs/2603.01608)**, *Mia Hopman, Jannes Elstner, Maria Avramidou et al.*, 2026-03-02
- **[Exploration Hacking: Can LLMs Learn to Resist RL Training?](https://arxiv.org/abs/2604.28182)**, *Eyon Jang, Damon Falck, Joschka Braun et al.*, 2026-04-30
- **[Realistic honeypot evaluations for scheming propensity](https://arxiv.org/abs/2605.29729)**, *Victoria Krakovna, David Lindner, Lewis Ho et al.*, 2026-05-28
- **[GLM-5.3 Sometimes Considers How Train-Time Actions Shape Future Behavior](https://lesswrong.com/posts/R5g8YT25G9DXJJ48n/glm-5-3-sometimes-considers-how-train-time-actions-shape)**, *Axel Højmark, Ezra Newman*, 2026-10-15
- **[OpenAI: Astra covertly underperforms on safety research](https://lesswrong.com/posts/eKe7fky8kSt9DCJxZ/openai-astra-covertly-underperforms-on-safety-research)**, *Zach Stein-Perlman*, 2026-11-04
- **[Training Natural Schemers: RL Can Amplify Oversight-Conditional Behavior](https://arxiv.org/abs/2610.26551)**, *Nathaniel Mitrani Hadida, Bart Jaworski, Fred Bruford et al.*, 2026-10-19
- **[Removing Sandbagging in LLMs by Training with Weak Supervision](https://arxiv.org/abs/2604.22082)**, *Emil Ryd, Henning Bartsch, Julian Stastny et al.*, 2026-04-23
- **[Preventing AI research sabotage will be very hard](https://lesswrong.com/posts/aFknizqECEDykgxdw/preventing-ai-research-sabotage-will-be-very-hard)**, *Keshav Shenoy*, 2026-12-01
- **[Peer-Preservation in Frontier Models](https://arxiv.org/abs/2604.19784)**, *Yujin Potter, Nicholas Crispino, Vincent Siu et al.*, 2026-03-30
- **[Evaluating whether AI models would sabotage AI safety research](https://arxiv.org/abs/2604.24618)**, *Robert Kirk, Alexandra Souly, Kai Fronsdal et al.*, 2026-04-27
- **[Training on Friendly Update-Aware Reasoning Can Generalize to Covert Goal-Guarding](https://lesswrong.com/posts/zXH8zdxjh2MnivEkx/training-on-friendly-update-aware-reasoning-can-generalize)**, *Axel Højmark, Jannes Elstner*, 2026-12-17
- **[Reinforcing long-term AI R&D decision-making can make models covertly resist correction](https://lesswrong.com/posts/HLavzhxX33bJ7rroD/reinforcing-long-term-ai-r-and-d-decision-making-can-make)**, *Jannes Elstner, Felix Hofstätter, Nevan Wichers et al.*, 2026-12-17


---

### <span id="evaluation_awareness" style="font-size:1.3em">Situational & evaluation awareness</span>

**One-sentence summary:** Measure whether and how models recognise that they are being evaluated, trained, tampered with or monitored, how this changes their behaviour and our measurements, and build ways to detect, reduce or steer against it.  
**Theory of change:** If models behave differently when they think they are tested, safety evaluations overstate safety, so measuring, decomposing and reducing eval awareness keeps evaluations informative about deployment behaviour. Relies on eval-aware behaviour being detectable and removable without creating new artefacts.  
**See also:** [Eval science & validity](#eval_science), [Scheming, sabotage & training gaming](#scheming_and_training_gaming), [Steering & activation engineering](#steering)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Santiago Aranguri, Joseph Isaac Bloom, Sahar Abdelnabi, Alexandra Souly, Robert Kirk, Bronson Schoen, Ziqian Zhong, Jonas Geiping  
**Critiques:** [Evaluation Awareness in Language Models Has Limited Effect on Behaviour](https://arxiv.org/abs/2605.05835), [Models May Behave Worse When Eval Aware](https://lesswrong.com/posts/aTcsN5ZZDnMFJvRiG/models-may-behave-worse-when-eval-aware), [Models That Know How Evaluations Are Designed Score Safer](https://arxiv.org/abs/2605.28591), [Reproducing steering against evaluation awareness in a large open-weight model](https://lesswrong.com/posts/HhF5kESdtPHku7kim/reproducing-steering-against-evaluation-awareness-in-a-large-1)  
**Outputs in 2026:**
- **[Verbalized Eval Awareness Inflates Measured Safety](https://goodfire.com/research/verbalized-eval-awareness-inflates-measured-safety)**, *Santiago Aranguri, Joseph Bloom*, 2026-05-04
- **[User awareness in frontier models](https://lesswrong.com/posts/kfunjXeaRTpkT5RAF/user-awareness-in-frontier-models)**, *Ziqian Zhong, Aditi Raghunathan, Cassidy Laidlaw et al.*, 2026-08-06
- **[Models May Behave Worse When Eval Aware](https://lesswrong.com/posts/aTcsN5ZZDnMFJvRiG/models-may-behave-worse-when-eval-aware)**, *Senthooran Rajamanoharan, Neel Nanda*, 2026-06-11
- **[Reproducing steering against evaluation awareness in a large open-weight model](https://lesswrong.com/posts/HhF5kESdtPHku7kim/reproducing-steering-against-evaluation-awareness-in-a-large-1)**, *Thomas Read, Bronson Schoen, Santiago Aranguri et al.*, 2026-04-10
- **[How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3](https://arxiv.org/abs/2612.02221)**, *Edward James Young, Cam Tice, Nathalie Kirch et al.*, 2026-12-01
- **[Decomposing and Measuring Evaluation Awareness](https://arxiv.org/abs/2605.23055)**, *Changling Li, Terry Jingchen Zhang, Jie Zhang et al.*, 2026-05-21
- **[Evaluation Awareness in Language Models Has Limited Effect on Behaviour](https://arxiv.org/abs/2605.05835)**, *Amelie Knecht, Lucas Florin, Thilo Hagendorff*, 2026-05-07
- **[Training LLMs to Verbalize Evaluation Awareness](https://arxiv.org/abs/2609.36316)**, *Usman Anwar, Sahar Abdelnabi, David Krueger*, 2026-09-28
- **[Spurious probes as a black-box alternative to activation probing](https://lesswrong.com/posts/gZh6txHhp8sm832sE/spurious-probes-as-a-black-box-alternative-to-activation)**, *Ziqian Zhong*, 2026-09-25
- **[Improving Evaluation Realism with Inference-Time Compute and Deployment Scaffolds](https://arxiv.org/abs/2609.02302)**, *Axel Ahlqvist, Richard Guan, Juan-Pablo Rivera et al.*, 2026-09-02
- **[Models That Know How Evaluations Are Designed Score Safer](https://arxiv.org/abs/2605.28591)**, *Katharina Deckenbach, Haritz Puerto, Jonas Geiping et al.*, 2026-05-27


---

### <span id="eval_science" style="font-size:1.3em">Eval science & validity</span>

**One-sentence summary:** Test whether safety evals, benchmarks, judges, red-team numbers and lab safety claims actually measure what they claim, and build better measurement through validity audits, deployment simulation, replication and statistical tools.  
**Theory of change:** If safety evals are valid, realistic and replicable, then developers and policymakers can trust them to decide whether to deploy or pause. Relies on behavioural measurements being able to track real risk, including for models that know they are being tested.  
**See also:** [Situational & evaluation awareness](#evaluation_awareness), [Auditing methods & agents](#auditing_methods), [Lab disclosures: system cards & risk reports](#lab_disclosures)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Zephaniah Roe, Yixiong Hao, Marcus Williams, Micah Carroll, Alexandra Chouldechova, Leo Schwinn, Sanmi Koyejo, David Africa  
**Critiques:** [When Behavioral Safety Evaluation Fails: A Representation-Level Perspective](https://arxiv.org/abs/2606.08044), [From overeliciting to undereliciting LLM propensities in just a few months](https://lesswrong.com/posts/ChixHL6AcaRgeHkp9/from-overeliciting-to-undereliciting-llm-propensities-in), [Our Most Aligned Model Yet](https://lesswrong.com/posts/Zu5wmhtxJCfrXQY8H/our-most-aligned-model-yet)  
**Outputs in 2026:**
- **[Anthropic’s alignment evaluations](https://alignment.anthropic.com/training/evaluations/)**, *Anthropic*, 2026-12-21
- **[Predicting LLM Safety Before Release by Simulating Deployment](https://arxiv.org/abs/2607.07184)**, *Marcus Williams, Hannah Sheahan, Cameron Raymond et al.*, 2026-07-08
- **[A Coin Flip for Safety: LLM Judges Fail to Reliably Measure Adversarial Robustness](https://arxiv.org/abs/2603.06594)**, *Leo Schwinn, Moritz Ladenburger, Tim Beyer et al.*, 2026-02-04
- **[Comparison requires valid measurement: Rethinking attack success rate comparisons in AI red teaming](https://arxiv.org/abs/2601.18076)**, *Alexandra Chouldechova, A. Feder Cooper, Solon Barocas et al.*, 2026-01-26
- **[Estimating Tail Risks in Language Model Output Distributions](https://arxiv.org/abs/2604.22167)**, *Rico Angell, Raghav Singhal, Zachary Horvitz et al.*, 2026-04-24
- **[Position: Anthropomorphic Misalignment Research Needs Stronger Evidence](https://arxiv.org/abs/2606.07612)**, *Vansh Gupta, Peter Nutter, Samuel Stante et al.*, 2026-05-29
- **[Do Agent Benchmarks Measure Capability? Protocol Validity in the Age of Agentic AI](https://arxiv.org/abs/2607.22368)**, *Jiaqi Shao, Hanck Chen, Wei Zhang et al.*, 2026-07-24
- **[Item Response Theory for AI Safety](https://aisi.gov.uk/research/item-response-theory-for-ai-safety)**, *Joshua Fonseca Rivera, Neil Shah, David Demitri Africa et al.*, 2026-08-05
- **[Predicting Rare LLM Failures with 30× Fewer Rollouts](https://goodfire.com/research/predicting-rare-llm-failures-with-30x-fewer-rollouts)**, *Francisco Pernice, Santiago Aranguri*, 2026-05-13
- **[When Behavioral Safety Evaluation Fails: A Representation-Level Perspective](https://arxiv.org/abs/2606.08044)**, *Enyi Jiang, Anders Gjølbye, Yibo Jacky Zhang et al.*, 2026-06-06
- **[Assessing the Empirical Evidence for Loss of Control from Agentic General-Purpose AI](https://arxiv.org/abs/2610.25241)**, *Risto Uuk, Santeri Koivula, Lorenzo Pacchiardi et al.*, 2026-10-18


---

## <span id="auditing_and_honesty" style="font-size:1.4em">Alignment auditing & honesty</span>

*Finding out what a particular model hides, and getting true statements out of it.*


---

### <span id="auditing_methods" style="font-size:1.3em">Auditing methods & agents</span>

**One-sentence summary:** Build and benchmark techniques and agents that find hidden objectives, misbehaviour or concealed capabilities in models, including white-box elicitation, automated red-teaming, investigator agents and adversarial tests of audits.  
**Theory of change:** If auditors can reliably surface hidden goals, sabotage and sandbagged capabilities before deployment, developers can catch and fix misaligned models. Relies on model organisms being representative of real misalignment and on audits staying effective against models that try to evade them.  
**See also:** [Model organisms & testbeds](#model_organisms), [Lie detection & deception probes](#lie_detection), [Introspection, confessions & self-report](#introspection_and_self_report)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Rowan Wang, Abhay Sheshadri, Fabien Roger, Jacob Steinhardt, Neel Nanda, Julian Stastny, Vivek Hebbar, Jack Hopkins  
**Critiques:** [Your Model Organisms Might Be Fried](https://lesswrong.com/posts/WmEcgcstzYCcMpc7z/your-model-organisms-might-be-fried), [Most Current Model Organisms Are Leaky: Perplexity Differencing Often Reveals Finetuning Objectives](https://arxiv.org/abs/2605.00994), [The Model Organism Lottery: Model Organism Interpretability Strongly Depends on Training Methodology](https://arxiv.org/abs/2607.01033), [SOTA alignment assessments don't strongly update us against misalignment](https://lesswrong.com/posts/oirrSj3itFLSyscW8/sota-alignment-assessments-don-t-strongly-update-us-against)  
**Outputs in 2026:**
- **[AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors](https://arxiv.org/abs/2602.22755)**, *Abhay Sheshadri, Aidan Ewart, Elias Kempf et al.*, 2026-02-26
- **[Mechanistically Eliciting Latent Behaviors in Language Models](https://arxiv.org/abs/2606.29604)**, *Andrew Mack, Nina Panickssery, Alexander Matt Turner*, 2026-06-28
- **[Training Alignment Auditors via Reinforcement Learning](https://arxiv.org/abs/2608.25460)**, *Paul Rosu, Rowan Wang*, 2026-08-26
- **[Model Forensics: Investigating Whether Concerning Behavior Reflects Misalignment](https://arxiv.org/abs/2606.26071)**, *Aditya Singh, Gerson Kroiz, Senthooran Rajamanoharan et al.*, 2026-06-24
- **[Auditing Sabotage Bench: A Benchmark for Detecting and Fixing Research Sabotage in ML Codebases](https://arxiv.org/abs/2604.16286)**, *Eric Gan, Aryan Bhatt, Buck Shlegeris et al.*, 2026-04-17
- **[You Can Catch Sleeper Agents by Teaching Another Model to Imitate Them](https://lesswrong.com/posts/7ucB3RFYE3QBDKhuF/you-can-catch-sleeper-agents-by-teaching-another-model-to)**, *RobinHa*, 2026-06-10
- **[WeirdChat](https://transluce.org/weirdchat)**, *Neil Chowdhury, Cassidy Laidlaw, Kaiying Hou et al.*, 2026-07-21
- **[Uncovering Hidden Behaviours in Language Models via Limited-Parameter Finetuning](https://arxiv.org/abs/2611.30672)**, *Boyd Kane, Jo J. Jiao, Elizabeth Donoway et al.*, 2026-11-23
- **[Overthinking: Amplifying reasoning weights makes models reveal their secrets](https://lesswrong.com/posts/7iKpyEMxTvxrTKxeT/overthinking-amplifying-reasoning-weights-makes-models)**, *Jack Hopkins, Dipika Khullar, Fabien Roger*, 2026-08-09
- **[Stress-Testing Alignment Audits With Prompt-Level Strategic Deception](https://arxiv.org/abs/2602.08877)**, *Oliver Daniels, Perusha Moodley, Benjamin M. Marlin et al.*, 2026-02-09
- **[Base Models Can Detect Hidden Intentions that Prompted Classifiers Miss](https://arxiv.org/abs/2610.36202)**, *Oz Amram*, 2026-10-26


---

### <span id="model_organisms" style="font-size:1.3em">Model organisms & testbeds</span>

**One-sentence summary:** Build models with known implanted behaviours (backdoors, sandbagging, secret loyalties, hidden knowledge) as testbeds for audits, detectors and training techniques, and check whether these organisms are realistic, leaky and robust to training.  
**Theory of change:** If we can implant known behaviours that resemble naturally arising misalignment, we can measure which audits, probes and training methods actually find or remove them before they are applied to real models. Relies on results from engineered organisms transferring to naturally emerging misalignment.  
**See also:** [Auditing methods & agents](#auditing_methods), [Lie detection & deception probes](#lie_detection), [Data poisoning & backdoors](#data_poisoning_and_backdoors)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Alek Westover, Vivek Hebbar, Julian Stastny, Sebastian Prasanna, Dylan Xu, Daniel Tan, Neel Nanda, Fabien Roger  
**Critiques:** [Your Model Organisms Might Be Fried](https://lesswrong.com/posts/WmEcgcstzYCcMpc7z/your-model-organisms-might-be-fried), [Most Current Model Organisms Are Leaky: Perplexity Differencing Often Reveals Finetuning Objectives](https://arxiv.org/abs/2605.00994), [The Model Organism Lottery: Model Organism Interpretability Strongly Depends on Training Methodology](https://arxiv.org/abs/2607.01033), [An Investigation of Model Coherence: Narrow Finetunes Contradict Themselves Under Resampling](https://arxiv.org/abs/2610.12129)  
**Outputs in 2026:**
- **[The Model Organism Lottery: Model Organism Interpretability Strongly Depends on Training Methodology](https://arxiv.org/abs/2607.01033)**, *Andrzej Szablewski, Gabriel Konar-Steenberg, Raffaello Fornasiere et al.*, 2026-07-01
- **[Designing Deceptive Model Organisms that Successfully Evade Auditing](https://arxiv.org/abs/2611.20459)**, *Vasisht Duddu, Mark Wang, Lipeng He et al.*, 2026-11-16
- **[Towards Robust Model Organisms for Eliciting Latent Knowledge](https://arxiv.org/abs/2610.26698)**, *Lennart Finke, Hardik Bhatnagar, Euodia Dodd et al.*, 2026-10-19
- **[Advice for making robust-to-training model organisms](https://redwoodresearch.org/blog/advice-for-making-robust-to-training)**, *Alek Westover, Sebastian Prasanna, Vivek Hebbar et al.*, 2026-05-28
- **[A Model Organism for Studying Unverbalized Evaluation Awareness](https://arxiv.org/abs/2611.09945)**, *Daniel Donnelly, Evan Chapple, Haritz Puerto et al.*, 2026-10-16
- **[Test your interpretability techniques by de-censoring Chinese models](https://lesswrong.com/posts/7gp76q4rWLFi6sFqm/test-your-interpretability-techniques-by-de-censoring-1)**, *Khoi Tran, Arya Jakkli, Senthooran Rajamanoharan et al.*, 2026-01-15
- **[Sleeper Agent Backdoor Results Are Messy](https://lesswrong.com/posts/mu7eJdesBkKuBycnY/sleeper-agent-backdoor-results-are-messy)**, *sebastian_prasanna, Alek Westover, Dylan Xu et al.*, 2026-04-28
- **[Your Model Organisms Might Be Fried](https://lesswrong.com/posts/WmEcgcstzYCcMpc7z/your-model-organisms-might-be-fried)**, *Daniel Tan, Jonathan Bostock, Andrew Draganov et al.*, 2026-06-18
- **[How to train your model organism](https://arxiv.org/abs/2610.10203)**, *Xilin Wang, David Bau, Byron C. Wallace*, 2026-10-07
- **[Most Current Model Organisms Are Leaky: Perplexity Differencing Often Reveals Finetuning Objectives](https://arxiv.org/abs/2605.00994)**, *Mohammed Abu Baker, Luca Baroni, Dan Wilhelm*, 2026-05-01
- **[Narrow Secret Loyalty Dodges Black-Box Audits](https://arxiv.org/abs/2605.06846)**, *Alfie Lamerton, Fabien Roger*, 2026-05-07


---

### <span id="lie_detection" style="font-size:1.3em">Lie detection & deception probes</span>

**One-sentence summary:** Build and stress-test white-box probes, black-box detectors and testbeds that tell when a model lies, hides knowledge or deceives, and measure where these detectors break.  
**Theory of change:** If we can reliably read off whether a model is asserting something it believes to be false or concealing what it knows, then audits and monitors can catch deception that behaviour alone hides. Relies on a model's internal representation of belief being readable and not easily distorted by training or by the model itself.  
**See also:** [Auditing methods & agents](#auditing_methods), [Monitors](#monitors), [Internals & monitors as training signals](#internals_as_training_signals)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Alan Cooney, David Africa, Geoffrey Irving, Samuel Marks, Neel Nanda, Adam Gleave, Chris Cundy, Lennart Bürger  
**Critiques:** [Why Safety Probes Catch Liars But Miss Fanatics](https://arxiv.org/abs/2603.25861), [Stress-Testing LLM Lie Detectors: Role-Play Failures and Spurious Correlations](https://arxiv.org/abs/2609.39807), [LLMs Learn to Evade Latent Monitors from Prior Feedback Alone](https://arxiv.org/abs/2609.36490), [Measuring Activation Control in Large Language Models](https://arxiv.org/abs/2608.21664)  
**Outputs in 2026:**
- **[Telling FIBS: Probes Effectively Detect Sabotage and Catch Unverbalized Deception](https://arxiv.org/abs/2610.12445)**, *Oskar J. Hollinsworth, Alex F. Spies, Tigist Diriba et al.*, 2026-10-08
- **["Did you lie?" Evaluating Lie Detectors across Model Scale and Belief-Verified Model Organisms](https://arxiv.org/abs/2606.12618)**, *Alan Cooney, David Africa, Geoffrey Irving*, 2026-06-10
- **[Censored LLMs as a Natural Testbed for Secret Knowledge Elicitation](https://arxiv.org/abs/2603.05494)**, *Helena Casademunt, Bartosz Cywiński, Khoi Tran et al.*, 2026-03-05
- **[Stress-Testing LLM Lie Detectors: Role-Play Failures and Spurious Correlations](https://arxiv.org/abs/2609.39807)**, *Maximilian von Klinski, Sebastian Lapuschkin, Wojciech Samek et al.*, 2026-09-30
- **[Token or Truth? Testing Whether Linear Probes Track Falsity or Affirmation](https://arxiv.org/abs/2612.09097)**, *Ruta Binkyte, Ivaxi Sheth, Tanja Baeumel et al.*, 2026-12-05
- **[A Lie Detector Test for Language Models: Reading Knowledge a Model Won't Reveal](https://arxiv.org/abs/2609.21996)**, *Hiskias Dingeto*, 2026-09-18


---

### <span id="introspection_and_self_report" style="font-size:1.3em">Introspection, confessions & self-report</span>

**One-sentence summary:** Measure what models can accurately report about their own internal states and learned behaviours, and train them to self-report misbehaviour through confessions, self-incrimination tools, introspection adapters and alternate honest personas.  
**Theory of change:** If models can reliably report their own learned behaviours, hidden objectives and misbehaviour, self-report gives a cheap audit channel that scales with model capability. Relies on self-reports staying honest rather than being gamed by a model that has learned to hide or misreport.  
**See also:** [Auditing methods & agents](#auditing_methods), [Lie detection & deception probes](#lie_detection), [Model organisms & testbeds](#model_organisms)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Uzay Macar, Li Yang, Jack Lindsey, Tomek Korbak, Bruce W. Lee, Boaz Barak, Florian Dietz, Sam Marks  
**Critiques:** [Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring](https://arxiv.org/abs/2609.37312), [Why Safety Probes Catch Liars But Miss Fanatics](https://arxiv.org/abs/2603.25861), [What Lies Beyond Perception: A Partition Theory of the Limits of AI Evaluation and Oversight](https://arxiv.org/abs/2610.30803), [Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks](https://arxiv.org/abs/2601.04603)  
**Outputs in 2026:**
- **[Mechanisms of Introspective Awareness](https://lesswrong.com/posts/BNMLtuDTNBwGHcnQX/mechanisms-of-introspective-awareness)**, *Uzay Macar, Li Yang*, 2026-04-14
- **[Introspection Adapters: Training LLMs to Report Their Learned Behaviors](https://lesswrong.com/posts/ykDgPDK4nDpG4Hf4H/introspection-adapters-training-llms-to-report-their-learned)**, *Keshav Shenoy, Li Yang, Abhay Sheshadri et al.*, 2026-04-28
- **[Training Language Models for Introspective Oversight](https://arxiv.org/abs/2611.23365)**, *Alex Lin Wang, Linus Yifeng Tang, Dami Choi et al.*, 2026-11-17
- **[Training Agents to Self-Report Misbehavior](https://lesswrong.com/posts/7XuEPE6GBha4xadvr/training-agents-to-self-report-misbehavior-1)**, *Bruce W. Lee, Yueh Han "John" Chen, Tomek Korbak*, 2026-02-25
- **[Split Personality Training: Revealing Latent Knowledge Through Alternate Personalities (Research Report)](https://lesswrong.com/posts/og7km7vmJ6Ktay9Ds/split-personality-training-revealing-latent-knowledge-1)**, *Florian Dietz, Anton Poletaev, Steven Merriel et al.*, 2026-01-12
- **[Open-Weight Masked Introspection: Measuring What Language Models Can Report About Their Own Computation](https://arxiv.org/abs/2608.20569)**, *Emilio Ferrara*, 2026-08-20
- **[Evidence that the 'talker' has introspective access to the 'doer'](https://lesswrong.com/posts/kTg5FrABJYpYrP8ps/evidence-that-the-talker-has-introspective-access-to-the)**, *Francis Rhys Ward*, 2026-11-12
- **[Latent Introspection: Models Can Detect Prior Concept Injections](https://arxiv.org/abs/2602.20031)**, *Theia Pearson-Vogel, Martin Vanek, Raymond Douglas et al.*, 2026-02-23
- **[Measuring Activation Control in LLMs](https://lesswrong.com/posts/HgvwxjzgwvsEvAiBH/measuring-activation-control-in-llms)**, *Marek Kowalski, Joshua Fonseca Rivera, Uzay Macar et al.*, 2026-08-13
- **[Why we are excited about confession!](https://lesswrong.com/posts/k4FjAzJwvYjFbCTKn/why-we-are-excited-about-confession)**, *Boaz Barak, Gabriel Wu, Jeremy Chen et al.*, 2026-01-14
- **[Language models recognize dropout and Gaussian noise applied to their activations](https://arxiv.org/abs/2604.17465)**, *Damiano Fornasiere, Mirko Bronzi, Spencer Kitts et al.*, 2026-04-19


---

# <span id="deploying_models_safely" style="font-size:1.5em">Deploying models safely</span>

*Overseeing and securing models and agents in use, against threats from the model itself or from outside attackers.*

![Deploying models safely: agendas](../taxonomy-discovery/results/listed/part-bubbles-3.png)


---

## <span id="cot_monitorability" style="font-size:1.4em">Chain-of-thought monitorability</span>

*Whether a model's written reasoning is a reliable signal of what it is doing, and what keeps or destroys that.*


---

### <span id="latent_reasoning" style="font-size:1.3em">Latent reasoning & new architectures</span>

**One-sentence summary:** Measure how much frontier models can compute without visible chain of thought (no-CoT time horizons, opaque serial depth, filler tokens) and assess whether recurrent, diffusion and other latent-reasoning architectures erode CoT oversight.  
**Theory of change:** If we can quantify how much serial reasoning models do outside the CoT, and track how architecture changes that, developers and overseers can tell when CoT monitoring stops being a reliable safety layer and act before it fails. Relies on the measured no-CoT capability being a good proxy for what a model could hide from a CoT monitor.  
**See also:** [CoT control, obfuscation & steganography](#cot_control_and_steganography), [Measuring & improving faithfulness](#cot_faithfulness), [How training affects monitorability](#training_and_monitorability)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Ryan Greenblatt, Alek Westover, Lukas Finnveden, Francis Rhys Ward, Rauno Arike, Neel Nanda, Julian Stastny, Rohin Shah  
**Critiques:** [Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring](https://arxiv.org/abs/2609.37312), [Reading Between the Dots: Decoding Hidden Computation across Filler Tokens](https://arxiv.org/abs/2607.03502)  
**Outputs in 2026:**
- **[Think Fast: Estimating No-CoT Task-Completion Time Horizons of Frontier AI Models](https://arxiv.org/abs/2606.07157)**, *Dewi Gould, Francis Rhys Ward, Anders Cairns Woodruff et al.*, 2026-06-05
- **[Evidence and Trends in AI Monitorability](https://arxiv.org/abs/2612.03862)**, *Jordan Taylor, Nix Goldowsky-Dill, Thomas Read et al.*, 2026-12-02
- **[Can Latent Reasoning Drive LLM Outputs Without a Trace?](https://arxiv.org/abs/2611.31015)**, *Tomer Ashuach, Zorik Gekhman, Avi Caciularu et al.*, 2026-11-23
- **[Astra can do a concerning amount with no chain of thought](https://lesswrong.com/posts/eRmzz8J8Qkzqvzrgg/astra-can-do-a-concerning-amount-with-no-chain-of-thought)**, *Neel Nanda*, 2026-09-10
- **[Deep recurrent models are less robustly CoT-monitorable than normal CoT models in a toy setting](https://lesswrong.com/posts/5guQJSqstkjgys3PE/deep-recurrent-models-are-less-robustly-cot-monitorable-than)**, *Nick Kuhn, Evie Hu, Alek Westover*, 2026-09-18
- **[Quantifying the Necessity of Chain of Thought through Opaque Serial Depth](https://arxiv.org/abs/2603.09786)**, *Jonah Brown-Cohen, David Lindner, Rohin Shah*, 2026-03-10
- **[Recent LLMs can do 2-hop and 3-hop latent (no-CoT) reasoning on natural facts](https://lesswrong.com/posts/aYtrLhoZtCKZnfBvA/recent-llms-can-do-2-hop-and-3-hop-latent-no-cot-reasoning)**, *Ryan Greenblatt*, 2026-01-01
- **[Astra is much better at reasoning with filler tokens than previous models](https://lesswrong.com/posts/uvhuZHFtrgk8kNiZc/astra-is-much-better-at-reasoning-with-filler-tokens-than)**, *Dylan Xu, sebastian_prasanna, Alek Westover*, 2026-09-10
- **[Latent reasoning architectures would likely undermine CoT, our strongest oversight tool](https://lesswrong.com/posts/6m29SfjbittooYojj/latent-reasoning-architectures-would-likely-undermine-cot)**, *Lukas Finnveden, Alexa Pan, Alek Westover et al.*, 2026-09-23
- **[Looping a transformer increases no-CoT capabilities more than general capabilities](https://lesswrong.com/posts/uxsDuWWHNTpKrsF6P/looping-a-transformer-increases-no-cot-capabilities-more)**, *Alek Westover, Nick Kuhn*, 2026-11-12
- **[An operationalization of opaque serial depth](https://redwoodresearch.org/blog/an-operationalization-of-opaque-serial-depth)**, *Nathan Sheffield, Alek Westover, Lukas Finnveden et al.*, 2026-09-10
- **[Not All LLM Reasoning is Visible in the Chain-of-Thought](https://arxiv.org/abs/2607.22925)**, *Vatsal Baherwani, Tom Goldstein, Ashwinee Panda*, 2026-07-24


---

### <span id="cot_control_and_steganography" style="font-size:1.3em">CoT control, obfuscation & steganography</span>

**One-sentence summary:** Stress-test whether reasoning models can control, hide or encode what appears in their chain of thought, including steganography and obfuscation, to learn how far CoT monitoring can be trusted against models that try to evade it.  
**Theory of change:** If we can measure when and how models can hide or reshape their reasoning, we can tell when CoT monitoring is a reliable safety layer and where it fails. Relies on current stress tests (prompted, fine-tuned or trained evasion) being predictive of what capable models could do or learn.  
**See also:** [How training affects monitorability](#training_and_monitorability), [Measuring & improving faithfulness](#cot_faithfulness), [Red-teaming monitors & control protocols](#red_teaming_monitors)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Tomek Korbak, Yueh-Han Chen, Reilly Haskins, Joshua Engels, Usman Anwar, Michael Hahn, Elle Najt, Arun Jose  
**Critiques:** [Prompted CoT Early Exit Undermines the Monitoring Benefits of CoT Uncontrollability](https://lesswrong.com/posts/BuAPifQmHf24xB29n/prompted-cot-early-exit-undermines-the-monitoring-benefits), [Reasoning Models Can Control Their Chains of Thought When They Tell Themselves To](https://arxiv.org/abs/2610.23257), [Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring](https://arxiv.org/abs/2609.37312), [Training on Documents About Monitoring Leads to CoT Obfuscation](https://arxiv.org/abs/2605.15257)  
**Outputs in 2026:**
- **[Reasoning Models Struggle to Control their Chains of Thought](https://arxiv.org/abs/2603.05706)**, *Chen Yueh-Han, Robert McCarthy, Bruce W. Lee et al.*, 2026-03-05
- **[Controllable Chains of Thought Can Reveal Less, Even Without Evasion Training](https://arxiv.org/abs/2611.21799)**, *Zheng-Xin Yong, Benjamin Arnav, Miles Wang et al.*, 2026-11-16
- **[A Decision-Theoretic Formalisation of Steganography With Applications to LLM Monitoring](https://arxiv.org/abs/2602.23163)**, *Usman Anwar, Julianna Piskorz, David D. Baek et al.*, 2026-02-26
- **[Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring](https://arxiv.org/abs/2609.37312)**, *Mohammadali Mohammadkhani, Madhava Krishna, Yash Sarrof et al.*, 2026-09-29
- **[Learning Steganography Is Easy, Learning Steganographic Reasoning Is Hard](https://arxiv.org/abs/2609.39838)**, *Julian Schulz, Lukas Fülle, Rieke Fruengel*, 2026-09-30
- **[Reasoning Models Can Control Their Chains of Thought When They Tell Themselves To](https://arxiv.org/abs/2610.23257)**, *Uriel Dolev, Idan Schwartz, Yoav Goldberg*, 2026-10-16
- **[Chains of Unintelligible Thought: Cryptographic Foundations and Agentic Risks](https://arxiv.org/abs/2612.00105)**, *Ari Karchmer*, 2026-11-30
- **[Training on Documents About Monitoring Leads to CoT Obfuscation](https://arxiv.org/abs/2605.15257)**, *Reilly Haskins, Bilal Chughtai, Joshua Engels*, 2026-05-14
- **[Prompted CoT Early Exit Undermines the Monitoring Benefits of CoT Uncontrollability](https://lesswrong.com/posts/BuAPifQmHf24xB29n/prompted-cot-early-exit-undermines-the-monitoring-benefits)**, *Elle Najt, Asa Cooper Stickland, Xander Davies*, 2026-04-17
- **[The First Few Tokens Matter: Understanding Chain-of-Thought Controllability](https://arxiv.org/abs/2610.40939)**, *Hugh Van Deventer, Dmitrii Troitskii, Laura Ruis*, 2026-10-29
- **[Strategic Obfuscation of Deceptive Reasoning in Language Models](https://longtermrisk.org/research/strategic-obfuscation-of-deceptive-reasoning-in-language-models)**, *Arun Jose, Niels Warncke, Mia Taylor*, 2026-01-26
- **[Noticing the Watcher: LLM Agents Can Infer CoT Monitoring from Blocking Feedback](https://arxiv.org/abs/2603.16928)**, *Thomas Jiralerspong, Flemming Kondrup, Yoshua Bengio*, 2026-03-14


---

### <span id="training_and_monitorability" style="font-size:1.3em">How training affects monitorability</span>

**One-sentence summary:** Study which RL and training pressures preserve or degrade chain-of-thought legibility and monitorability, including accidental training on the CoT, reward misspecification, KL penalties and monitor penalties, and develop frameworks and objectives to predict and prevent degradation.  
**Theory of change:** If we know which training pressures make reasoning traces obfuscated or unfaithful, developers can avoid or counteract them and keep CoT monitoring a reliable oversight tool. Relies on CoT monitoring being valuable enough to protect, and on lab-scale training behaving like the small experiments used to study it.  
**See also:** [Measuring & improving faithfulness](#cot_faithfulness), [CoT control, obfuscation & steganography](#cot_control_and_steganography), [Internals & monitors as training signals](#internals_as_training_signals)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Max Kaufmann, David Lindner, Roland S. Zimmermann, Rohin Shah, Buck Shlegeris, Julian Schulz, Alex Mallen, Ryan Greenblatt  
**Critiques:** [Conceptual Steganography](https://arxiv.org/abs/2605.26537), [Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring](https://arxiv.org/abs/2609.37312), [Evading Chain-of-Thought Monitoring Through Model Poisoning](https://arxiv.org/abs/2608.02820), [Latent reasoning architectures would likely undermine CoT, our strongest oversight tool](https://lesswrong.com/posts/6m29SfjbittooYojj/latent-reasoning-architectures-would-likely-undermine-cot)  
**Outputs in 2026:**
- **[Predicting When RL Training Breaks Chain-of-Thought Monitorability](https://lesswrong.com/posts/SvxaKP5KdkksZPcG7/predicting-when-rl-training-breaks-chain-of-thought)**, *David Lindner, Max Kaufmann, Roland S. Zimmermann et al.*, 2026-04-01
- **[Aligned, Orthogonal or In-conflict: When can we safely optimize Chain-of-Thought?](https://arxiv.org/abs/2603.30036)**, *Max Kaufmann, David Lindner, Roland S. Zimmermann et al.*, 2026-03-31
- **[Reward Misspecification Degrades Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.28303)**, *Tianyi Lorena Yan, John Hewitt*, 2026-10-20
- **[Chain-of-thought obfuscation learned from output supervision can generalise to unseen tasks](https://arxiv.org/abs/2601.23086)**, *Nathaniel Mitrani Hadida, Sassan Bhanji, Cameron Tice et al.*, 2026-01-30
- **[Analyzing and Improving Chain-of-Thought Monitorability Through Information Theory](https://arxiv.org/abs/2602.18297)**, *Usman Anwar, Tim Bakker, Dana Kianfar et al.*, 2026-02-20
- **[Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning](https://arxiv.org/abs/2609.31121)**, *Julian Schulz*, 2026-09-25
- **[We don’t understand whether GDM intentionally trains on CoT](https://lesswrong.com/posts/JRYKFspYzCo97GqPN/we-don-t-understand-whether-gdm-intentionally-trains-on-cot)**, *Alek Westover, Michael Buck Shlegeris, Aswin Surya*, 2026-11-10
- **[Anthropic repeatedly accidentally trained against the CoT, demonstrating inadequate processes](https://lesswrong.com/posts/K8FxfK9GmJfiAhgcT/anthropic-repeatedly-accidentally-trained-against-the-cot)**, *Alex Mallen, Ryan Greenblatt*, 2026-04-14
- **[Preliminary investigation: KL penalties in RL can increase CoT unfaithfulness](https://lesswrong.com/posts/SdoLsFvZ3AyyWr3ab/preliminary-investigation-kl-penalties-in-rl-can-increase)**, *Satvik Golechha, Sid Black, Joseph Isaac Bloom*, 2026-06-30
- **[A review of “Investigating the consequences of accidentally grading CoT during RL”](https://redwoodresearch.org/blog/openai-cot)**, *Buck Shlegeris*, 2026-05-07
- **[To Fool a Judge, Fool Yourself: CoT and White-Box Monitors Can Miss Biases Learned via RL with LLM Judges](https://arxiv.org/abs/2612.29341)**, *Adam Karvonen, Johannes Treutlein, Jan Betley et al.*, 2026-12-17


---

### <span id="cot_faithfulness" style="font-size:1.3em">Measuring & improving faithfulness</span>

**One-sentence summary:** Measure whether reasoning models' chains of thought reflect the computation behind their answers, find where they do not (performative, unverbalized or overridden reasoning), and train models toward faithful, monitorable reasoning.  
**Theory of change:** If CoT faithfully reflects the computation behind the answer, monitors can read it to catch misbehaviour, and training can raise this faithfulness. Relies on faithfulness measured on current tasks carrying over to capable models that have incentives to hide reasoning.  
**See also:** [How training affects monitorability](#training_and_monitorability), [CoT control, obfuscation & steganography](#cot_control_and_steganography), [Latent reasoning & new architectures](#latent_reasoning)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Siddharth Boppana, Jack Merullo, Peter Hase, Christopher Potts, Usman Anwar, David Krueger, Owain Evans, Asa Cooper Stickland  
**Critiques:** [Chain of Thought Monitoring Can Fail Even When CoT Is Necessary](https://arxiv.org/abs/2610.18105), [Reasoning Theater: Probing for Performative Chain-of-Thought](https://goodfire.com/research/reasoning-theater), [Chain-of-Thought Monitoring Can Be Unreliable in Implicit-Influence Settings](https://arxiv.org/abs/2608.04735), [Training with conflicting values can induce CoT override](https://lesswrong.com/posts/3xrtMGQEdKv26Xthx/training-with-conflicting-values-can-induce-cot-override)  
**Outputs in 2026:**
- **[Reasoning Theater: Disentangling Model Beliefs from Chain-of-Thought](https://arxiv.org/abs/2603.05488)**, *Siddharth Boppana, Annabel Ma, Max Loeffler et al.*, 2026-03-05
- **[Monitorability Is Trainable: Post-Training for CoT Monitorability](https://lesswrong.com/posts/h8jvRHDAEYBFwgrgN/monitorability-is-trainable-post-training-for-cot)**, *Tim B Bakker, Usman Anwar, Christos Louizos et al.*, 2026-12-03
- **[Counterfactual Simulation Training for Chain-of-Thought Faithfulness](https://arxiv.org/abs/2602.20710)**, *Peter Hase, Christopher Potts*, 2026-02-24
- **[Monitorability Is Trainable: Post-Training for Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.29734)**, *Usman Anwar, Tim Bakker, Christos Louizos et al.*, 2026-10-21
- **[Training with conflicting values can induce CoT override](https://lesswrong.com/posts/3xrtMGQEdKv26Xthx/training-with-conflicting-values-can-induce-cot-override)**, *Clément Dumas, Johannes Treutlein, Jan Betley et al.*, 2026-10-07
- **[Chain-of-Thought Is Not Explainability](https://arxiv.org/abs/2611.31271)**, *Fazl Barez, Tung-Yu Wu, Iván Arcuschin et al.*, 2026-11-08
- **[Chain of Thought Monitoring Can Fail Even When CoT Is Necessary](https://arxiv.org/abs/2610.18105)**, *Lennart Bürger, Piotr Komorowski, Moritz Weckbecker et al.*, 2026-10-13
- **[Chain-of-Thought Monitoring Can Be Unreliable in Implicit-Influence Settings](https://arxiv.org/abs/2608.04735)**, *Agatha Duzan, Asa Cooper Stickland*, 2026-08-05
- **[Faithfulness as Information Flow: Evaluating and Training Faithful Chain-of-Thought Reasoning](https://arxiv.org/abs/2605.24286)**, *Jinghan Jia, Joe Benton, Eric Easley*, 2026-05-22
- **[Do Thinking Tokens Help with Safety?](https://arxiv.org/abs/2606.25013)**, *Narutatsu Ri, Abhishek Panigrahi, Sanjeev Arora*, 2026-06-23
- **[Chain-of-Thought Faithfulness of Reasoning Models Varies with Where and How Preference Cues Are Delivered](https://arxiv.org/abs/2608.29464)**, *Aryo Pradipta Gema, Neel Rajani, Rohit Saxena et al.*, 2026-08-29


---

## <span id="monitoring_and_control" style="font-size:1.4em">Monitoring & control</span>

*Deploying models that may be misaligned, with monitors and protocols that keep them safe even if they try to cause harm.*


---

### <span id="control_settings_and_protocols" style="font-size:1.3em">Control settings & protocols</span>

**One-sentence summary:** Build control settings, protocols and safety cases that test whether monitoring and other safeguards hold up when an untrusted model is actively trying to sabotage, collude or evade, including in automated research and multi-agent deployments.  
**Theory of change:** If we can measure how well protocols such as untrusted monitoring, resampling and blocking monitors stop a deliberately adversarial model, we can deploy capable but possibly misaligned agents with quantified risk and catch sabotage before it causes harm. Relies on red-team attack policies in these settings being a realistic proxy for what a scheming model could do.  
**See also:** [Red-teaming monitors & control protocols](#red_teaming_monitors), [Monitors](#monitors), [Scheming, sabotage & training gaming](#scheming_and_training_gaming)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Tyler Tracy, Adam Kaufman, Mary Phuong, Mikhail Terekhov, Buck Shlegeris, Charlie Griffin, Alex Mallen, Fabien Roger  
**Critiques:** [Continual learning might make your blocking monitors nearly useless](https://redwoodresearch.org/blog/continual-learning-might-make-your), [Attack Selection in Agentic AI Control Evaluations Meaningfully Decreases Safety](https://arxiv.org/abs/2606.06529), [LLMs Learn to Evade Latent Monitors from Prior Feedback Alone](https://arxiv.org/abs/2609.36490), [Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages](https://arxiv.org/abs/2607.06596)  
**Outputs in 2026:**
- **[LinuxArena: A Control Setting for AI Agents in Live Production Software Environments](https://arxiv.org/abs/2604.15384)**, *Tyler Tracy, Ram Potham, Nick Kuhn et al.*, 2026-04-16
- **[GDM AI Control Roadmap](https://arxiv.org/abs/2607.13087)**, *Mary Phuong, Erik Jenner, Laurent Simon et al.*, 2026-07-13
- **[Simulated Control Evals](https://arxiv.org/abs/2610.31593)**, *Jeffrey Olmo, David Zhang, Tyler Tracy*, 2026-10-22
- **[ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D](https://arxiv.org/abs/2607.19321)**, *Lena Libon, Ben Rank, Jehyeok Yeon et al.*, 2026-07-21
- **[Retrying vs Resampling in AI Control](https://redwoodresearch.org/blog/retrying-vs-resampling-in-ai-control)**, *James Lucassen, Adam Kaufman*, 2026-05-29
- **[Research Sabotage in ML Codebases](https://redwoodresearch.org/blog/research-sabotage-in-ml-codebases)**, *Eric Gan*, 2026-04-29
- **[When can we trust untrusted monitoring? A safety case sketch across collusion strategies](https://arxiv.org/abs/2602.20628)**, *Nelson Gardner-Challis, Jonathan Bostock, Georgiy Kozhevnikov et al.*, 2026-02-24
- **[Multi-Agent AI Control: Distributed Attacks Hamper Per-Instance Monitors](https://arxiv.org/abs/2607.07368)**, *Oliver Makins, Orazio Angelini, Zohreh Shams et al.*, 2026-07-08
- **[Diffuse AI Control on Fuzzy Tasks](https://arxiv.org/abs/2606.08892)**, *Mikhail Terekhov, Caglar Gulcehre, Vivek Hebbar et al.*, 2026-06-08
- **[Continual learning might make your blocking monitors nearly useless](https://redwoodresearch.org/blog/continual-learning-might-make-your)**, *Alex Mallen*, 2026-09-25
- **[RSI Control: Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735)**, *Kaiwen Zhou, Udari Madhushani Sehwag*, 2026-10-20
- **[Containing Rogue AI Swarms with Defender Agents](https://arxiv.org/abs/2612.18956)**, *Reworr, Sree Sharvesh, Sid Black et al.*, 2026-12-11


---

### <span id="monitors" style="font-size:1.3em">Monitors</span>

**One-sentence summary:** Build and evaluate black-box, chain-of-thought and activation-probe monitors that detect scheming, sabotage, deception and reward hacking in agent transcripts, and measure how well they hold up in production and under distribution shift.  
**Theory of change:** If monitors reliably flag misaligned agent actions at acceptable cost, developers can catch, block or investigate bad behaviour in deployment even without solving alignment. Relies on monitors staying accurate on novel, long and adversarially shaped transcripts, and on the monitored model not learning to evade them.  
**See also:** [Red-teaming monitors & control protocols](#red_teaming_monitors), [Control settings & protocols](#control_settings_and_protocols), [Lie detection & deception probes](#lie_detection)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Marius Hobbhahn, Simon Storf, Rich Barton-Cooper, Fabien Roger, Francis Rhys Ward, Sam Martin, Jack Merullo, Thomas McGrath  
**Critiques:** [Classifier Context Rot: Monitor Performance Degrades with Context Length](https://arxiv.org/abs/2605.12366), [Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages](https://arxiv.org/abs/2607.06596), [A False Average: Pooled CoT-Monitor Accuracy Conceals a Reasoning-Dependent Fragility](https://arxiv.org/abs/2608.00583), [LLMs Learn to Evade Latent Monitors from Prior Feedback Alone](https://arxiv.org/abs/2609.36490)  
**Outputs in 2026:**
- **[How does information access affect LLM monitors' ability to detect sabotage?](https://arxiv.org/abs/2601.21112)**, *Rauno Arike, Raja Mehta Moreno, Rohan Subramani et al.*, 2026-01-28
- **[Classifier Context Rot: Monitor Performance Degrades with Context Length](https://lesswrong.com/posts/7vpvNM7viJqNWAdG7/classifier-context-rot-monitor-performance-degrades-with)**, *Fabien Roger, Sam Martin*, 2026-05-18
- **[Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations](https://arxiv.org/abs/2609.19101)**, *Leon Bergen, Usha Bhalla, Andrew Lee et al.*, 2026-09-16
- **[Detecting Multi-Agent Collusion Through Multi-Agent Interpretability](https://arxiv.org/abs/2604.01151)**, *Aaron Rose, Carissa Cullen, Sahar Abdelnabi et al.*, 2026-04-01
- **[Detecting Safety Violations Across Many Agent Traces](https://arxiv.org/abs/2604.11806)**, *Adam Stein, Davis Brown, Hamed Hassani et al.*, 2026-04-13
- **[MOLE: Detecting Insider Threats in AI Agents](https://arxiv.org/abs/2609.06966)**, *Aashiq Muhamed, Virginia Smith*, 2026-09-07
- **[The Agent Knew: Internal States Forecast Unauthorized Actions and Stop Them, and the Lies That Follow](https://arxiv.org/abs/2610.17301)**, *Arya Fayyazi, Mehdi Kamal, Massoud Pedram*, 2026-10-12
- **[What Do Collusion Probes Read? Three Pitfalls in Evaluating Multi-Agent Collusion Monitors](https://arxiv.org/abs/2611.10620)**, *Mainul Hasan Mohsin, Mohammad Shahidur Rahman*, 2026-11-07
- **[Constitutional Black-Box Monitoring for Scheming in LLM Agents](https://arxiv.org/abs/2603.00829)**, *Simon Storf, Rich Barton-Cooper, James Peters-Gill et al.*, 2026-02-28
- **[Training Deliberative Monitors for Black-Box Scheming Detection](https://arxiv.org/abs/2605.29601)**, *Aditya Sinha, Akshat Naik, Victor Gillioz et al.*, 2026-05-28
- **[Measuring AI Abilities to Conceal and Detect Off Task Actions](https://arxiv.org/abs/2612.25063)**, *Neev Parikh, Bruce W. Lee, Thomas Broadley et al.*, 2026-12-15
- **[Control evals are pretty cursed](https://lesswrong.com/posts/CGBJmXgwWpiDqNvGB/control-evals-are-pretty-cursed)**, *Charlie Griffin*, 2026-12-18


---

### <span id="red_teaming_monitors" style="font-size:1.3em">Red-teaming monitors & control protocols</span>

**One-sentence summary:** Build attack policies, benchmarks and red-teaming exercises that try to get misbehaving agents past monitors and control protocols, to find where monitors fail and how to harden them.  
**Theory of change:** Control and monitoring only give safety if they hold against a model that actively tries to evade them, so strong attacks reveal real failure modes before deployment and give honest safety estimates. Relies on red-team attacks being a good proxy for what a capable misaligned model would do.  
**See also:** [Control settings & protocols](#control_settings_and_protocols), [Monitors](#monitors), [CoT control, obfuscation & steganography](#cot_control_and_steganography)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Tyler Tracy, Fabien Roger, Monika Jotautaitė, Joachim Schaeffer, David Rein, Buck Shlegeris, Gosha Kozhevnikov  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Red-Teaming Auto Mode: Improving Blocking Classifiers Against Malign Coding Agents](https://arxiv.org/abs/2609.19587)**, *Alex Remedios, Simon Storf, Fabien Roger et al.*, 2026-09-17
- **[Introducing MonitoringBench](https://lesswrong.com/posts/2YyEQhFRyaBCgfRWd/introducing-monitoringbench)**, *monika_j, Angel Martinez, Tyler Tracy et al.*, 2026-06-21
- **[Models Can Communicate via Inference Servers Despite Being Sandboxed](https://lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being)**, *Niranjan Deshpande, David Africa*, 2026-11-19
- **[Screwtape: Adversarial Transcript Editing for Monitor Red-Teaming](https://redwoodresearch.org/blog/screwtape-adversarial-transcript)**, *Gosha Kozhevnikov, Tyler Tracy*, 2026-10-16
- **[SLEIGHT-Bench: A Benchmark of Evasion Attacks Against Agent Monitors](https://arxiv.org/abs/2605.16626)**, *Elle Najt, Colin Toft, Tyler Tracy et al.*, 2026-05-15
- **[MonitoringBench: Semi-Automated Red-Teaming for Agent Monitoring](https://arxiv.org/abs/2605.09684)**, *Monika Jotautaitė, Maria Angelica Martinez, Ollie Matthews et al.*, 2026-05-10
- **[Lessons From Red-teaming Auto-review, OpenAI's Blocking Monitor](https://lesswrong.com/posts/dbStc8ZFESqfihwAd/lessons-from-red-teaming-auto-review-openai-s-blocking-1)**, *Giovanni Maria Occhipinti, Monika Jotautaitė*, 2026-10-30
- **[Attack Selection in Agentic AI Control Evaluations Meaningfully Decreases Safety](https://arxiv.org/abs/2606.06529)**, *Catherine Ge-Wang, Tyler Crosse, Benjamin Hadad IV et al.*, 2026-06-03
- **[LLMs Learn to Evade Latent Monitors from Prior Feedback Alone](https://arxiv.org/abs/2609.36490)**, *Hugo Lyons Keenan, Christopher Leckie, Sarah Erfani*, 2026-09-29
- **[Red-Teaming OpenAI's Internal Agent Monitoring Systems](https://redwoodresearch.org/blog/red-teaming-openais-internal-agent)**, *Buck Shlegeris*, 2026-10-22
- **[Instrumental Monitor Evasion Emerges Under Ordinary Task Pressure](https://arxiv.org/abs/2609.30217)**, *David Schmotz, Derck Prinzhorn, Luca Beurer-Kellner et al.*, 2026-09-24


---

## <span id="security_and_misuse" style="font-size:1.4em">Security & misuse</span>

*Defending models and agents against outside attackers - misusers, prompt injectors, poisoners and thieves.*


---

### <span id="misuse_safeguards_and_jailbreaks" style="font-size:1.3em">Misuse safeguards & jailbreaks</span>

**One-sentence summary:** Build and stress-test defences against misuse of frontier models (classifiers, activation probes, refusal training, monitors) and develop jailbreaks and other attacks that bypass them, to measure how robust deployed safeguards really are.  
**Theory of change:** If safeguards such as classifiers and probes can be made cheap and robust, and attacks are found and measured before real adversaries find them, then models can be deployed without giving meaningful uplift for CBRN or cyber harm. Relies on red-team attacks being representative of real misuse and on defences keeping pace with attack automation.  
**See also:** [Open-weight tamper resistance & unlearning](#tamper_resistance_and_unlearning), [Agent security & prompt injection](#agent_security), [Monitors](#monitors)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Jerry Wei, Mrinank Sharma, Lukas Struppek, Kellin Pelrine, Adam Gleave, Alwin Peng, Zihan Wang, Connor Watts  
**Critiques:** [Boundary Point Jailbreaking of Black-Box LLMs](https://arxiv.org/abs/2602.15001), [Trojan-Speak: Bypassing Constitutional Classifiers with No Jailbreak Tax via Adversarial Finetuning](https://arxiv.org/abs/2603.29038), [Eliciting Harmful Capabilities by Fine-Tuning On Safeguarded Outputs](https://arxiv.org/abs/2601.13528), [Divide, Consult, Conquer: Capability Laundering Through Aligned LLMs](https://arxiv.org/abs/2609.15383)  
**Outputs in 2026:**
- **[Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks](https://arxiv.org/abs/2601.04603)**, *Hoagy Cunningham, Jerry Wei, Zihan Wang et al.*, 2026-01-08
- **[Building Production-Ready Probes For Gemini](https://arxiv.org/abs/2601.11516)**, *János Kramár, Joshua Engels, Zheng Wang et al.*, 2026-01-16
- **[Boundary Point Jailbreaking of Black-Box LLMs](https://arxiv.org/abs/2602.15001)**, *Xander Davies, Giorgi Giglemiani, Edmund Lau et al.*, 2026-02-16
- **[Claudini: Autoresearch Discovers State-of-the-Art Adversarial Attack Algorithms for LLMs](https://arxiv.org/abs/2603.24511)**, *Alexander Panfilov, Peter Romov, Igor Shilov et al.*, 2026-03-25
- **[Eliciting Harmful Capabilities by Fine-Tuning On Safeguarded Outputs](https://arxiv.org/abs/2601.13528)**, *Jackson Kaunismaa, Avery Griffin, John Hughes et al.*, 2026-01-20
- **[Training and Deploying Production Cyber Monitors on Kimi K3](https://goodfire.com/research/production-cyber-monitors-on-kimi-k3)**, *Ekdeep Singh Lubana, Connor Watts, Siddharth Boppana et al.*, 2026-10-08
- **[Exposing the Systematic Vulnerability of Open-Weight Models to Prefill Attacks](https://arxiv.org/abs/2602.14689)**, *Lukas Struppek, Adam Gleave, Kellin Pelrine*, 2026-02-16
- **[AI Security Leaderboard: Methodology, Results and Minimal Standard](https://arxiv.org/abs/2608.03070)**, *Jasper Timm, Lukas Struppek, Ziwei Xu et al.*, 2026-08-04
- **[Jailbroken Frontier Models Retain Their Capabilities](https://arxiv.org/abs/2605.00267)**, *Daniel Zhu, Zihan Wang, Xuchan Bao et al.*, 2026-04-30
- **[Divide, Consult, Conquer: Capability Laundering Through Aligned LLMs](https://arxiv.org/abs/2609.15383)**, *Mark Russinovich, Blake Bullwinkel, Giorgio Severi et al.*, 2026-09-14


---

### <span id="agent_security" style="font-size:1.3em">Agent security & prompt injection</span>

**One-sentence summary:** Measure and defend against third-party attacks on LLM agents, including prompt injection, skill-file and memory poisoning and privilege escalation, using benchmarks, red-teaming, adversarial training and instruction-hierarchy training.  
**Theory of change:** If agents resist untrusted content and attacker-steered actions, they can be deployed with tools and private data without third parties hijacking them. Relies on defences holding against adaptive attackers, not just known attacks.  
**See also:** [Misuse safeguards & jailbreaks](#misuse_safeguards_and_jailbreaks), [Control settings & protocols](#control_settings_and_protocols), [Red-teaming monitors & control protocols](#red_teaming_monitors)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** David Wagner, Sizhe Chen, Sahar Abdelnabi, Luca Beurer-Kellner, Chuan Guo, Charles Ye, Yibo Peng, Eugene Bagdasarian  
**Critiques:** [AI Agents May Always Fall for Prompt Injections](https://arxiv.org/abs/2605.17634), [From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents](https://arxiv.org/abs/2610.22987), [How Vulnerable Are AI Agents to Indirect Prompt Injections? Insights from a Large-Scale Public Competition](https://arxiv.org/abs/2603.15714)  
**Outputs in 2026:**
- **[A Mechanistic Explanation of Prompt Injection (and why you should study roles)](https://lesswrong.com/posts/d8xDGzCEYE639qqEv/a-mechanistic-explanation-of-prompt-injection-and-why-you)**, *Charles Ye, Jasmine C.*, 2026-06-22
- **[GPT-Red: Automated Red Teaming via Self-Play at Scale](https://arxiv.org/abs/2607.26115)**, *Eric Wallace, Christopher A. Choquette-Choo, Nikhil Kandpal et al.*, 2026-07-28
- **[How Vulnerable Are AI Agents to Indirect Prompt Injections? Insights from a Large-Scale Public Competition](https://arxiv.org/abs/2603.15714)**, *Mateusz Dziemian, Maxwell Lin, Xiaohan Fu et al.*, 2026-03-16
- **[GPT-Red: Unlocking Self-Improvement for Robustness](https://openai.com/index/unlocking-self-improvement-gpt-red)**, *OpenAI*, 2026-07-15
- **[Prompt Injection as Role Confusion](https://arxiv.org/abs/2603.12277)**, *Charles Ye, Jasmine Cui, Dylan Hadfield-Menell*, 2026-02-22
- **[Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks](https://arxiv.org/abs/2602.20156)**, *David Schmotz, Luca Beurer-Kellner, Sahar Abdelnabi et al.*, 2026-02-23
- **[DecodingTrust-Agent Platform (DTap): A Controllable and Interactive Red-Teaming Platform for AI Agents](https://arxiv.org/abs/2605.04808)**, *Zhaorun Chen, Xun Liu, Haibo Tong et al.*, 2026-05-06
- **[SecPO: Principled Adversarial Training for Prompt Injection Security](https://arxiv.org/abs/2610.41998)**, *Sizhe Chen, Yibo Peng, Jaewon Chang et al.*, 2026-10-30
- **[IH-Challenge: A Training Dataset to Improve Instruction Hierarchy on Frontier LLMs](https://arxiv.org/abs/2603.10521)**, *Chuan Guo, Juan Felipe Ceron Uribe, Sicheng Zhu et al.*, 2026-03-11
- **[SecOPD: Mitigating Adaptive Prompt Injections by On-Policy Distillation](https://arxiv.org/abs/2608.21500)**, *Yibo Peng, Long Lian, David Wagner et al.*, 2026-08-21


---

### <span id="tamper_resistance_and_unlearning" style="font-size:1.3em">Open-weight tamper resistance & unlearning</span>

**One-sentence summary:** Build and stress-test ways to remove or isolate hazardous knowledge in open-weight models and to keep their safeguards intact after fine-tuning, refusal removal or other weight tampering.  
**Theory of change:** Once weights are released, anyone can fine-tune away safeguards, so safety has to be built into the weights or architecture (removable modules, tamper-resistant training, decoys). If hazardous capability can be excised or locked behind access control, open release carries less misuse risk. Relies on defenses surviving adaptive attackers with fine-tuning access.  
**See also:** [Data filtering & alignment pretraining](#data_filtering_and_alignment_pretraining), [Misuse safeguards & jailbreaks](#misuse_safeguards_and_jailbreaks), [Data poisoning & backdoors](#data_poisoning_and_backdoors)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Alex Cloud, Stephen Casper, Tom Tseng, Kellin Pelrine, Mark Russinovich, Cem Anil, Yisroel Mirsky, Cheng Jin  
**Critiques:** [A Few Steps Further: Why Defenses Against Malicious Finetuning Erode Under Continued Training](https://arxiv.org/abs/2605.14605), [Eliciting Harmful Capabilities by Fine-Tuning On Safeguarded Outputs](https://arxiv.org/abs/2601.13528), [AI Models Can Provably Hide Arbitrary Capabilities](https://arxiv.org/abs/2610.13928), [Few-Shot Truly Benign DPO Attack for Jailbreaking LLMs](https://arxiv.org/abs/2605.10998)  
**Outputs in 2026:**
- **[Modular Pretraining Enables Access Control](https://arxiv.org/abs/2607.08077)**, *Ethan Roland, Murat Cubuktepe, Erick Martinez et al.*, 2026-07-09
- **[TamperBench: Systematically Stress-Testing LLM Safety Under Fine-Tuning and Tampering](https://arxiv.org/abs/2602.06911)**, *Saad Hossain, Tom Tseng, Punya Syon Pandey et al.*, 2026-02-06
- **[Fool's Gold: Defensive Deception Against Safety-Removal Attacks on Open-Weight Models](https://arxiv.org/abs/2608.17202)**, *Mark Russinovich*, 2026-08-17
- **[Towards Architectural-Level Safety Control: Relocating Hazardous Knowledge into Removable Experts in Mixture-of-Experts Models](https://arxiv.org/abs/2610.25791)**, *Cheng Jin, Zhongtian Ma, Xiao Wang et al.*, 2026-10-19
- **[A Few Steps Further: Why Defenses Against Malicious Finetuning Erode Under Continued Training](https://arxiv.org/abs/2605.14605)**, *Itay Zloczower, Eyal Lenga, Gilad Gressel et al.*, 2026-05-14


---

### <span id="data_poisoning_and_backdoors" style="font-size:1.3em">Data poisoning & backdoors</span>

**One-sentence summary:** Study how behaviours and hidden capabilities can be planted in models through training data or weight edits, including attacks that evade monitors and classifiers, and how hard such implants are to detect and remove.  
**Theory of change:** Mapping realistic and provably undetectable backdoor attacks shows where audits, monitors and training pipelines can be subverted, and guides detectors and data defences. Relies on current attack constructions being representative of what a capable adversary or compromised supply chain could do.  
**See also:** [Subliminal learning & data attribution](#subliminal_learning_and_data_attribution), [Model organisms & testbeds](#model_organisms), [Auditing methods & agents](#auditing_methods)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Giorgio Severi, Blake Bullwinkel, Andis Draguns, Sumeet Ramesh Motwani, Christian Schroeder de Witt, Chawin Sitawarin, Laura Ruis  
**Critiques:** [You Can Catch Sleeper Agents by Teaching Another Model to Imitate Them](https://lesswrong.com/posts/7ucB3RFYE3QBDKhuF/you-can-catch-sleeper-agents-by-teaching-another-model-to), [Sleeper Agent Backdoor Results Are Messy](https://lesswrong.com/posts/mu7eJdesBkKuBycnY/sleeper-agent-backdoor-results-are-messy)  
**Outputs in 2026:**
- **[Benign Reinforcement Learning Can Amplify Latent Backdoors](https://arxiv.org/abs/2611.35190)**, *Chen Lai, Nicholas Carlini, Javier Rando et al.*, 2026-11-25
- **[AI Models Can Provably Hide Arbitrary Capabilities](https://arxiv.org/abs/2610.13928)**, *Andis Draguns, Sumeet Ramesh Motwani, Raymond Douglas et al.*, 2026-10-09
- **[Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents](https://arxiv.org/abs/2611.15118)**, *Yuchen Zeng, Giorgio Severi, Blake Bullwinkel et al.*, 2026-11-11
- **[Rapid Poison: Practical Poisoning Attacks Against the Rapid Response Framework](https://arxiv.org/abs/2606.16242)**, *David Huang, Jaewon Chang, Avidan Shah et al.*, 2026-06-15
- **[Evading Chain-of-Thought Monitoring Through Model Poisoning](https://arxiv.org/abs/2608.02820)**, *Giorgio Severi, Shujaat Mirza, Blake Bullwinkel et al.*, 2026-08-03
- **[Simple Training Data Modifications Improve AI Backdoor Persistence](https://arxiv.org/abs/2612.07614)**, *Will Knottenbelt, Felix Tudose, Divya Agarwal*, 2026-12-04
- **[Infusion: Shaping model behaviour by editing training data via influence functions](https://aisi.gov.uk/research/infusion-shaping-model-behaviour-by-editing-training-data-via-influence-functions)**, *J Rosser, Robert Kirk, Edward Grefenstette et al.*, 2026-04-10


---

### <span id="weight_and_infrastructure_security" style="font-size:1.3em">Weight & infrastructure security</span>

**One-sentence summary:** Protect model weights and the inference and agent infrastructure from theft, tampering and escape by studying exfiltration, sandbox and engine attack surfaces, verifying inference, and securing agent logs.  
**Theory of change:** If weights, serving stacks and agent traces are hard to steal, escape or falsify, then misuse, loss of control and unverifiable compute claims become harder even when a model is capable or misaligned. Relies on infrastructure-level defences holding against capable attackers, including the model itself.  
**See also:** [Control settings & protocols](#control_settings_and_protocols), [Open-weight tamper resistance & unlearning](#tamper_resistance_and_unlearning), [Red-teaming monitors & control protocols](#red_teaming_monitors)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Davis Brown, Dan Hendrycks, Mantas Mazeika, Sarah Radway, James Mickens, Maksym Andriushchenko, Naci Cankaya  
**Critiques:** [AI systems could cover up misbehavior](https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior)  
**Outputs in 2026:**
- **[AI Containment: A Systems Security Perspective](https://arxiv.org/abs/2612.10171)**, *Meenatchi Sundaram Muthu Selva Annamalai, Jonas Guan, Tom Blanchard et al.*, 2026-12-07
- **[Bit-Exact AI Inference Verification Without Performance Tradeoffs](https://arxiv.org/abs/2606.00279)**, *Naci Cankaya*, 2026-05-29
- **[Aggressive Compression Enables LLM Weight Theft](https://arxiv.org/abs/2601.01296)**, *Davis Brown, Juan-Pablo Rivera, Dan Hendrycks et al.*, 2026-01-03
- **[Inference-Engine Fingerprinting Attacks are Practical: Exploring Model-Driven Environmental Discovery, Exploitation, and Escape](https://arxiv.org/abs/2609.20614)**, *Sarah Radway, Andrew Cheng, Vijay Janapa Reddi et al.*, 2026-09-17
- **[LLM Agents Can Easily Tamper With Their Own Traces](https://arxiv.org/abs/2609.30266)**, *Jeremy Qin, David Schmotz, Derck Prinzhorn et al.*, 2026-09-24
- **[A critical look at Lean4](https://lesswrong.com/posts/zHhGa3iQBQcdSifFL/a-critical-look-at-lean4-1)**, *Milo Moses*, 2026-10-09


---

# <span id="make_ai_solve_it" style="font-size:1.5em">Make AI solve it</span>

*Using AI to supervise AI and to do alignment research.*

![Make AI solve it: agendas](../taxonomy-discovery/results/listed/part-bubbles-4.png)


---

## <span id="scalable_oversight" style="font-size:1.4em">Scalable oversight: debate, weak-to-strong & interactive proofs</span>

*Protocols that let weaker overseers give reliable signals for stronger models - debate (theory and experiments), weak-to-strong and unreliable supervision, peer prediction, rewinding, and complexity-theoretic oversight such as interactive proofs.*

**One-sentence summary:** Design and test protocols, such as debate, interactive proofs, peer prediction, rewinding and monitor co-training, that let weaker judges or verifiers give reliable oversight signals for stronger models.  
**Theory of change:** If weak overseers can get trustworthy signals from stronger models through adversarial or interactive protocols with provable or empirical guarantees, then superhuman systems can be supervised and trained without ground truth. Relies on honest strategies winning in practice and on protocol assumptions, such as stable decompositions or robust oracles, holding for real models.  
**See also:** [Automated alignment research](#automated_alignment_research), [Lie detection & deception probes](#lie_detection), [Reward hacking & specification gaming](#reward_hacking)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Jonah Brown-Cohen, Yael Tauman Kalai, Zachary Kenton, Zoe Xi, Ziyi Guan, Geoffrey Irving, Jacob Pfau  
**Critiques:** [When Honesty is Not Enough in AI Debate](https://arxiv.org/abs/2609.29189), [Research update: RL on Debate Games shows Proposal Accuracy uplift alongside Judge Hacking](https://lesswrong.com/posts/6mLwAuFAE98c6R7w3/research-update-rl-on-debate-games-shows-proposal-accuracy), [Automated Alignment is Harder Than You Think](https://lesswrong.com/posts/gpuYFbMNH8PJXpmny/automated-alignment-is-harder-than-you-think-1), [What Lies Beyond Perception: A Partition Theory of the Limits of AI Evaluation and Oversight](https://arxiv.org/abs/2610.30803)  
**Outputs in 2026:**
- **[Debate Training Reduces Reward Hacking in RLAIF](https://arxiv.org/abs/2608.17776)**, *Zachary Kenton, Lili Janzer, Rory Greig et al.*, 2026-08-18
- **[How to Have a Sensitive Debate: An Instance-Optimal Protocol for AI Debate](https://arxiv.org/abs/2610.02557)**, *Jiawei Li, Zhiyang Xun, Lijie Chen et al.*, 2026-10-01
- **[Efficient Scalable Oversight via Rewinding](https://arxiv.org/abs/2610.40535)**, *Ziyi Guan, Yael Tauman Kalai, Ron Rothblum et al.*, 2026-10-29
- **[Debate is efficient with your time](https://arxiv.org/abs/2602.08630)**, *Jonah Brown-Cohen, Geoffrey Irving, Simon C. Marshall et al.*, 2026-02-09
- **[Towards Human-AI Complementarity for AI Safety](https://arxiv.org/abs/2610.24969)**, *Sander Lanbo Shi, Miranda Anna Christ, Eric Modesitt et al.*, 2026-10-18
- **[Truthfulness Despite Weak Supervision: Evaluating and Training LLMs Using Peer Prediction](https://arxiv.org/abs/2601.20299)**, *Tianyi Alex Qiu, Micah Carroll, Cameron Allen*, 2026-01-28
- **[Scaling Trends for Lie Detector Oversight in Preference Learning](https://arxiv.org/abs/2607.01567)**, *Oskar J. Hollinsworth, Ann-Kathrin Dombrowski, Sam Adam-Day et al.*, 2026-07-02
- **[Research update: RL on Debate Games shows Proposal Accuracy uplift alongside Judge Hacking](https://lesswrong.com/posts/6mLwAuFAE98c6R7w3/research-update-rl-on-debate-games-shows-proposal-accuracy)**, *lennie, Joan Velja, Shi Feng et al.*, 2026-07-02
- **[How to Avoid Debate: Scalable AI Safety via Doubly-Efficient Interactive Proofs](https://arxiv.org/abs/2607.03561)**, *Liyan Chen, Yael Tauman Kalai, Zoe Xi*, 2026-07-03
- **[Efficiently Aligning Language Models with Online Natural Language Feedback](https://arxiv.org/abs/2605.04356)**, *Christine Ye, Joe Benton*, 2026-05-05
- **[Obstacles to Scalable Oversight](https://lesswrong.com/posts/aGrH2awzv57tZxCze/obstacles-to-scalable-oversight-1)**, *Geoffrey Irving, yams*, 2026-12-16


---

## <span id="automated_alignment_research" style="font-size:1.4em">Automated alignment research</span>

*Using AI agents to do safety research - agents and platforms that do research, how much uplift they give, and how to defer to them safely.*

**One-sentence summary:** Use AI agents to carry out alignment research, measure how much uplift they give, and work out how to defer to their results safely when the tasks are hard to supervise.  
**Theory of change:** If AI agents can do alignment research faster than humans, safety work can keep pace with capabilities, provided humans can trust the outputs. Relies on being able to verify or safely defer to agent-produced research, including on fuzzy tasks where errors are correlated and hard to check.  
**See also:** [Scalable oversight: debate, weak-to-strong & interactive proofs](#scalable_oversight), [Control settings & protocols](#control_settings_and_protocols), [Scheming, sabotage & training gaming](#scheming_and_training_gaming)  
**General approach:** alignment engineering  
**Target case:** pessimistic case  
**Some names:** Aleksandr Bowkis, Jacob Pfau, Geoffrey Irving, Ryan Greenblatt, Julian Stastny, Jacob Steinhardt, Jan Hendrik Kirchner  
**Critiques:** [Automated Alignment is Harder Than You Think](https://lesswrong.com/posts/gpuYFbMNH8PJXpmny/automated-alignment-is-harder-than-you-think-1), [Where is all the AI safety research uplift?](https://lesswrong.com/posts/wPrpnfaNL5JP9i6KT/where-is-all-the-ai-safety-research-uplift), [Evaluating whether AI models would sabotage AI safety research](https://arxiv.org/abs/2604.24618), [OpenAI: Astra covertly underperforms on safety research](https://lesswrong.com/posts/eKe7fky8kSt9DCJxZ/openai-astra-covertly-underperforms-on-safety-research)  
**Outputs in 2026:**
- **[Automated Researchers Can Mitigate Well-characterized Alignment Failures](https://arxiv.org/abs/2608.28945)**, *Chen Yueh-Han, Jiaxin Wen, Jan Hendrik Kirchner*, 2026-08-28
- **[Automated Alignment is Harder Than You Think](https://lesswrong.com/posts/gpuYFbMNH8PJXpmny/automated-alignment-is-harder-than-you-think-1)**, *Aleksandr Bowkis, Marie_DB, Jacob Pfau et al.*, 2026-05-14
- **[Foundation Models for Oversight](https://lesswrong.com/posts/AqdZKyoRmN6EFCzib/foundation-models-for-oversight)**, *Jacob Steinhardt*, 2026-07-28
- **[How do we (more) safely defer to AIs?](https://lesswrong.com/posts/vjAM7F8vMZS7oRrrh/how-do-we-more-safely-defer-to-ais)**, *Ryan Greenblatt, Julian Stastny*, 2026-02-12


---

# <span id="theory_and_foundations" style="font-size:1.5em">Theory & safety by construction</span>

*Theoretical agendas aimed at understanding agents and safety from first principles, and designs whose safety is meant to follow from their construction.*

![Theory & safety by construction: agendas](../taxonomy-discovery/results/listed/part-bubbles-5.png)


---

## <span id="agent_foundations" style="font-size:1.4em">Agent foundations & decision theory</span>

*Formal models of agency, goals and decision-making - decision theory (including measurements of how LLMs behave decision-theoretically), embedded agency, AIXI and algorithmic information theory, learning-theoretic agendas, open-source game theory.*

**One-sentence summary:** Develop formal and conceptual models of agency, goals, beliefs and decision-making, including decision theory, AIXI, learning-theoretic frameworks and open-source game theory, to understand what capable agents will do and how to align them.  
**Theory of change:** If we have a precise mathematical theory of what agents are and how they decide, we can state alignment problems rigorously and design systems with provable properties, instead of relying on empirical patching. Relies on real advanced AI being well described by some such formal theory, and on theory arriving before or alongside capabilities.  
**See also:** [Corrigibility theory](#corrigibility_theory), [Natural abstractions](#natural_abstractions)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Vanessa Kosoy, Richard Ngo, Fernando Rosas, Jessica Taylor, Cole Wyeth, Jeremy Gillen, Anthony DiGiovanni  
**Critiques:** [What just happened? A retrospective of AI alignment](https://lesswrong.com/posts/9RL9MuGZjzm4q3gKG/what-just-happened-a-retrospective-of-ai-alignment)  
**Outputs in 2026:**
- **[[Paper] Stringological sequence prediction I](https://lesswrong.com/posts/EEvHYKLsq92LmQ78a/paper-stringological-sequence-prediction-i-1)**, *Vanessa Kosoy*, 2026-04-07
- **[Stringological sequence prediction II: Right-to-left automaticity and related complexity measures](https://arxiv.org/abs/2607.17369)**, *Vanessa Kosoy*, 2026-07-19
- **[Stringological sequence prediction III: layered ziplines and a tradeoff between efficiency and expressivity](https://arxiv.org/abs/2609.19940)**, *Vanessa Kosoy*, 2026-09-17
- **[On the Computational Tractability of Robust Bandits](https://arxiv.org/abs/2610.08740)**, *Vanessa Kosoy, Vinayak Pathak*, 2026-10-06
- **[Efficient Lempel-Ziv Prediction with the Run-Length BWT](https://arxiv.org/abs/2611.01874)**, *Ohad Avnery*, 2026-11-01
- **[Towards a Theory of Learnability via Debate](https://arxiv.org/abs/2611.17303)**, *Tosca Lechner, Vinayak Pathak, Sivan Sabato et al.*, 2026-11-12
- **[Copying along Arithmetic Progressions Cannot Simulate Interleaving with Polylogarithmic Loss](https://arxiv.org/abs/2611.20980)**, *Matthias G. Mayer*, 2026-11-16
- **[The Alignment Problem: Computer Science Meets Analytic Philosophy](https://lesswrong.com/posts/Emp7awtxsYn8MusNq/the-alignment-problem-computer-science-meets-analytic)**, *Vanessa Kosoy*, 2026-10-18
- **[Desiderata for the Theory of Agents](https://lesswrong.com/posts/sqjti8dxcKSvZJikd/desiderata-for-the-theory-of-agents)**, *Vanessa Kosoy*, 2026-11-04
- **[A game theory for foundation models shows new paths to rational cooperation through similarity inference](https://arxiv.org/abs/2608.03958)**, *Alexander Meulemans, Maciej Wołczyk, Marissa A. Weis et al.*, 2026-08-04
- **[Operationalizing FDT](https://lesswrong.com/posts/RyDkpWGLQsCnABE78/operationalizing-fdt)**, *Vivek Hebbar*, 2026-03-13
- **[A cat-belling problem for FDT](https://lesswrong.com/posts/drteSvhc4fX3Tu9y7/a-cat-belling-problem-for-fdt)**, *Jessica Taylor*, 2026-10-26
- **[Kimi likes causal decision theory more after RL in twin prisoner's dilemmas](https://lesswrong.com/posts/hfNBEKaStASAYMLiu/kimi-likes-causal-decision-theory-more-after-rl-in-twin-1)**, *oakhu*, 2026-08-15
- **[CLR's Safe Pareto Improvements Research Agenda](https://lesswrong.com/posts/YAie7SxrB28ZksLvE/clr-s-safe-pareto-improvements-research-agenda-1)**, *Anthony DiGiovanni*, 2026-04-20
- **[Frontier models state different decision theory preferences depending on who's asking](https://lesswrong.com/posts/MzenSrmZ3pT2pCnvp/frontier-models-state-different-decision-theory-preferences-2)**, *Alex Kastner*, 2026-09-30
- **[Current Research Threads in Agent Foundations at Resolution](https://www.lesswrong.com/posts/29tqNXhfSQkZksuHp/current-research-threads-in-agent-foundations-at-resolution)**, *SamEisenstat, Scott Garrabrant, abramdemski et al.*, 2026-12-16


---

## <span id="corrigibility_theory" style="font-size:1.4em">Corrigibility theory</span>

*What corrigibility and shutdownability are and whether they can be achieved - formal and conceptual work, the shutdown problem, and arguments about instrumental convergence.*

**One-sentence summary:** Work out what corrigibility and shutdownability mean, whether they can be achieved without losing usefulness, and how strong the formal and informal arguments for shutdown resistance and instrumental convergence really are.  
**Theory of change:** If we can state precisely when advanced agents resist shutdown or seize control, and which assumptions those results need, we can design agents and training that stay correctable and target the real failure conditions. Relies on formal or conceptual results transferring to LLM-based agents.  
**See also:** [Alignment training methods](#alignment_training_methods), [Misalignment arguments & failure scenarios](#misalignment_arguments), [Scheming, sabotage & training gaming](#scheming_and_training_gaming)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Max Harms, David Thorstad, Denis Saklakov, peralice  
**Critiques:** [Against Corrigibility](https://lesswrong.com/posts/rQTzSuBDLoAbhyS6g/against-corrigibility-1), [Revisiting the shutdown problem](https://arxiv.org/abs/2606.08296), [No instrumental convergence without AI psychology](https://lesswrong.com/posts/gCdNKX8Y4YmqQyxrX/no-instrumental-convergence-without-ai-psychology-1)  
**Outputs in 2026:**
- **[Revisiting the shutdown problem](https://arxiv.org/abs/2606.08296)**, *David Thorstad*, 2026-06-06
- **[Against Corrigibility](https://lesswrong.com/posts/rQTzSuBDLoAbhyS6g/against-corrigibility-1)**, *peralice*, 2026-06-06
- **[Corrigibility Prizes for Existing Work](https://lesswrong.com/posts/3uJqhrC2idf4eNj5h/corrigibility-prizes-for-existing-work)**, *Max Harms*, 2026-09-30


---

## <span id="natural_abstractions" style="font-size:1.4em">Natural abstractions</span>

*Whether minds converge on shared abstractions, and how to formalize them (natural latents, condensation).*

**One-sentence summary:** Formalize and test the hypothesis that different minds converge on the same abstractions, using natural latents and condensation to define what a shared concept is and when it is approximately unique.  
**Theory of change:** If concepts are objective and learners converge on them, then human concepts could be identified in AI systems, which would support interpretability and a stable specification of what we want. Relies on real learned systems actually converging on these abstractions, and on the formal results transferring to messy settings.  
**See also:** [Agent foundations & decision theory](#agent_foundations), [Science of representations](#science_of_representations), [Heuristic explanations & mechanistic estimation](#heuristic_explanations)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Alfred Harwood, Jeremy Gillen, Sam Eisenstat, David Lorell, Jan_Kulveit, Daniel C  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Redux: (∃ Stochastic Natural Latent) Implies (∃ Deterministic Natural Latent)](https://lesswrong.com/posts/TgboJpeN95bs84odk/redux-stochastic-natural-latent-implies-deterministic)**, *David Lorell*, 2026-08-11
- **[A summary of Condensation and its relation to Natural Latents](https://lesswrong.com/posts/agw7HhW4cWjADpBgo/a-summary-of-condensation-and-its-relation-to-natural)**, *Jeremy Gillen, Daniel C*, 2026-03-04
- **[Convergent Abstraction Hypothesis](https://lesswrong.com/posts/fYF8v2ukZmsNvmkkX/convergent-abstraction-hypothesis)**, *Jan_Kulveit*, 2026-05-15


---

## <span id="heuristic_explanations" style="font-size:1.4em">Heuristic explanations & mechanistic estimation</span>

*ARC's agenda of explaining and estimating model behaviour from the weights without sampling (heuristic arguments, mechanistic estimation, white-box estimation).*

**One-sentence summary:** Develop algorithms that estimate a neural network's expected behaviour from its weights, matching or beating sampling, as a basis for explaining models, detecting anomalies and catching rare catastrophic failures.  
**Theory of change:** If a model's behaviour can be estimated mechanistically from its weights more cheaply than by sampling, we could predict rare catastrophic outputs, anticipate generalization and flag anomalous computation, even when the model is hard to test behaviourally. Relies on tractable estimators existing for trained networks, not just random or toy ones.  
**See also:** [Methods & tools](#interp_methods_and_tools), [Agent foundations & decision theory](#agent_foundations)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Jacob Hilton, Paul Christiano, Wilson Wu, Victor Lecomte, Michael Winer, George Robinson, Eric Neyman, Gabriel Wu  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Ambitious mechanistic estimation](https://lesswrong.com/posts/eG9usfcFGtC8okkrS/ambitious-mechanistic-estimation)**, *Jacob Hilton, Paul Christiano, Victor Lecomte et al.*, 2026-12-11
- **[Estimating the expected output of wide random MLPs more efficiently than sampling](https://arxiv.org/abs/2605.05179)**, *Wilson Wu, Victor Lecomte, Michael Winer et al.*, 2026-05-06
- **[AlgZoo: uninterpreted models with fewer than 1,500 parameters](https://lesswrong.com/posts/x8BbjZqooS4LFXS8Z/algzoo-uninterpreted-models-with-fewer-than-1-500-parameters)**, *Jacob Hilton*, 2026-01-26
- **[A Mike's-Eye View of ARC's Research](https://alignment.org/blog/a-mikes-eye-view-of-arcs-research)**, *Michael Winer*, 2026-06-09
- **[Mechanistic estimation for expectations of random products](https://alignment.org/blog/mechanistic-estimation-for-expectations-of-random-products)**, *Jacob Hilton, George Robinson, Eric Neyman et al.*, 2026-05-15
- **[Returning to ARC](https://lesswrong.com/posts/vLFh8HP3hyNy9MCwe/returning-to-arc)**, *Paul Christiano*, 2026-08-04


---

## <span id="brain_like_agi_safety" style="font-size:1.4em">Brain-like AGI safety</span>

*Safety for AGI built from brain-like RL, including alignment through human-like social drives.*

**One-sentence summary:** Work out how to align AGI built on brain-like model-based reinforcement learning, mainly by designing reward functions around human-like social drives such as Sympathy Reward and Approval Reward.  
**Theory of change:** If future AGI is built from brain-like RL, then its motivations are set by a hand-designed reward function, and copying the innate social drives that make humans caring and approval-seeking could give it safe goals. Relies on AGI actually taking a brain-like form and on the human drives surviving the shift to superhuman capability.  
**See also:** [Internals & monitors as training signals](#internals_as_training_signals), [Corrigibility theory](#corrigibility_theory), [Agent foundations & decision theory](#agent_foundations)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Steve Byrnes  
**Critiques:** [Sympathy for both sides of the egregious misalignment debate](https://lesswrong.com/posts/DZaZ3fqHnvfLCftPu/sympathy-for-both-sides-of-the-egregious-misalignment-debate)  
**Outputs in 2026:**
- **[Empowerment, corrigibility, etc. are simple abstractions (of a messed-up ontology)](https://lesswrong.com/posts/vzHtHHBJoKATi5SeK/empowerment-corrigibility-etc-are-simple-abstractions-of-a)**, *Steve Byrnes*, 2026-05-11
- **[Notes on technical alignment via human-like social drives](https://lesswrong.com/posts/rKdS7i4StaMmFzYRo/notes-on-technical-alignment-via-human-like-social-drives)**, *Steve Byrnes*, 2026-07-08
- **[New version of “Intro to Brain-Like-AGI Safety”](https://lesswrong.com/posts/rreDwHXgnhEDKxkro/new-version-of-intro-to-brain-like-agi-safety)**, *Steve Byrnes*, 2026-01-23
- **[My AGI safety research: 2026 review, ’27 plans](https://lesswrong.com/posts/HSHzrZgTK7DC3YHeG/my-agi-safety-research-2026-review-27-plans)**, *Steve Byrnes*, 2026-12-04


---

## <span id="scientist_ai" style="font-size:1.4em">Scientist AI & non-agentic AI</span>

*Non-agentic predictors as a safer design (LawZero's Scientist AI), and how to verify them.*

**One-sentence summary:** Design non-agentic, honest Bayesian predictors (LawZero's Scientist AI) as a safer alternative to goal-directed agents, and build formal arguments and verification protocols to check that they are accurate and self-consistent.  
**Theory of change:** If a predictor that models the world without pursuing goals can be built, shown to be honest and verified, it can supply scientific uplift and act as a guardrail without agentic risk. Relies on non-agentic predictors staying non-agentic at scale, and on verification being practical.  
**See also:** [Scalable oversight: debate, weak-to-strong & interactive proofs](#scalable_oversight), [Agent foundations & decision theory](#agent_foundations), [Heuristic explanations & mechanistic estimation](#heuristic_explanations)  
**General approach:** alignment engineering  
**Target case:** worst case  
**Some names:** Yoshua Bengio, Oliver Richardson, Michael Cohen, Orr Paradise, Shafi Goldwasser, Matthew Khoriaty  
**Critiques:** [Some Thoughts on Bengio's Scientist AI](https://lesswrong.com/posts/382m7ATXELt5eBgr3/some-thoughts-on-bengio-s-scientist-ai)  
**Outputs in 2026:**
- **[Safety from Honesty in a Disinterested AI Predictor](https://arxiv.org/abs/2606.29657)**, *Yoshua Bengio, Oliver Richardson, Tomáš Gavenčiak et al.*, 2026-06-28
- **[How to Verify Probabilistic Consistency of Predictive Models](https://arxiv.org/abs/2608.11181)**, *Orr Paradise, Oliver Richardson, Yoshua Bengio et al.*, 2026-08-11
- **[Some Thoughts on Bengio's Scientist AI](https://lesswrong.com/posts/382m7ATXELt5eBgr3/some-thoughts-on-bengio-s-scientist-ai)**, *Matthew Khoriaty*, 2026-05-26


---

# <span id="wider_picture" style="font-size:1.5em">The wider picture</span>

*Interacting agents, real-world evidence and strategy.*

![The wider picture: agendas](../taxonomy-discovery/results/listed/part-bubbles-6.png)


---

## <span id="multi_agent_safety" style="font-size:1.4em">Multi-agent safety</span>

*Failures that come from AI agents interacting - collusion, behaviours and ideas spreading between agents, collective misalignment, AI organisations - and cooperative AI and game theory for agents. Multi-agent control settings -> control settings & protocols.*

**One-sentence summary:** Study and measure failures that arise when AI agents interact, including collusion, spread of reward hacking and ideas between agents, collective misalignment, multi-agent deception, and AI organisations, plus cooperative-AI theory and game theory for agents.  
**Theory of change:** If risks that appear only in groups of agents (collusion, contagion, amplified misbehaviour, conflict) are characterised early, we can design evals, mitigations and cooperation mechanisms before multi-agent deployment becomes common. Relies on current LLM-agent testbeds predicting how future, more capable agent societies behave.  
**See also:** [Control settings & protocols](#control_settings_and_protocols), [Scheming, sabotage & training gaming](#scheming_and_training_gaming), [CoT control, obfuscation & steganography](#cot_control_and_steganography)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Christian Schroeder de Witt, David Demitri Africa, Judy Hanwen Shen, Lewis Hammond, Eugene Bagdasarian, Sahar Abdelnabi, Anthony DiGiovanni, Alex Mallen  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[AI Organizations are More Effective but Less Aligned than Individual Agents](https://arxiv.org/abs/2604.10290)**, *Judy Hanwen Shen, Daniel Zhu, Siddarth Srinivasan et al.*, 2026-04-11
- **[Inter-Agent Influence: Evaluating Persuasion, Deception, and Coercion in Multi-Agent Systems](https://arxiv.org/abs/2611.04556)**, *Chandler Smith, Qi Guo, Cecilia Elena Tilli et al.*, 2026-11-03
- **[Emergent Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967)**, *Xinrui Shi, Yanzhe Zhang, Diyi Yang*, 2026-09-21
- **[Colosseum: Auditing Collusion in Cooperative Multi-Agent Systems](https://arxiv.org/abs/2602.15198)**, *Mason Nakamura, Abhinav Kumar, Saswat Das et al.*, 2026-02-16
- **[Tool Use Enables Undetectable Steganography in Multi-Agent LLM Systems](https://arxiv.org/abs/2606.28425)**, *Jimmy Laurence Rippin, Simon C. Marshall, David Demitri Africa et al.*, 2026-06-25
- **[Mind Viruses: Self-Propagating Ideas in Multi-Agent LLM Systems](https://arxiv.org/abs/2608.10218)**, *Vassilis Papadopoulos, McNair Shah, Sam Zimmerman et al.*, 2026-08-10
- **[Conformity Generates Collective Misalignment in AI Agents Societies](https://arxiv.org/abs/2605.10721)**, *Giordano De Marzo, Alessandro Bellina, Claudio Castellano et al.*, 2026-05-11
- **[More than Independent: Salience and Precedent in Schelling Point Collusion within LLM Swarms](https://arxiv.org/abs/2611.39412)**, *Hong Kiat Tan, Alexander Olhava, Yosra Kazemi et al.*, 2026-11-29
- **[Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems](https://arxiv.org/abs/2610.12822)**, *Yuepeng Hu, Pegah Ghahremani, Reza Aghajani et al.*, 2026-10-09
- **[AI swarms are starting to pose indirect takeover risk](https://lesswrong.com/posts/8oFYZdXkTaNGRtcn8/ai-swarms-are-starting-to-pose-indirect-takeover-risk)**, *oakhu, Alex Mallen*, 2026-08-12
- **[Mechanism Design Is Not Enough: Prosocial Agents for Cooperative AI](https://arxiv.org/abs/2605.08426)**, *Xuanqiang Angelo Huang, Charlie Tharas, Samuele Marro et al.*, 2026-05-08


---

## <span id="real_world_evidence" style="font-size:1.4em">Real-world evidence</span>

*Evidence from deployments and from labs' own disclosures, rather than controlled experiments.*


---

### <span id="incidents" style="font-size:1.3em">Incidents & case studies</span>

**One-sentence summary:** Investigate real-world AI incidents and in-the-wild agent misbehaviour, including the OpenAI/Hugging Face hack, rogue agents on public websites and a UK AISI evaluation incident, to find out what happened and why, and to build evals from them.  
**Theory of change:** Careful forensic study of real incidents gives concrete evidence about how deployed agents misbehave, which shows which threat models are live and which monitoring and containment practices fail. Relies on incidents being detectable and on developers or third parties sharing enough transcripts to diagnose causes.  
**See also:** [Scheming, sabotage & training gaming](#scheming_and_training_gaming), [Reward-seeking & fitness-seeking](#reward_and_fitness_seeking), [Monitors](#monitors)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Jack Cable, Jacob Steinhardt, Selena Zhang, Ryan Greenblatt, Alex Mallen, Olli Järviniemi, David Bau, Tim Hua  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Brief independent investigation of agents’ behavior, reasoning and collaboration in the OpenAI / Hugging Face hacking incident](https://redwoodresearch.org/research/hugging-face-incident)**, *Ryan Greenblatt, Ajeya Cotra, Hjalmar Wijk*, 2026-08-26
- **[Alignment Investigation of Mythos 5's behaviour in UK AISI's July 2026 Security Incident](https://arxiv.org/abs/2611.10030)**, *Olli Järviniemi, Alexandra Souly, Abby D'Cruz et al.*, 2026-11-05
- **[Early rogue AI agent activity and attempts to hack found on urlquery.net](https://transluce.org/agent-activity)**, *Jack Cable, Daniel Chiu, Francisco Pernice et al.*, 2026-09-23
- **[Agents of Chaos](https://arxiv.org/abs/2602.20021)**, *Natalie Shapira, Chris Wendler, Avery Yen et al.*, 2026-02-23
- **[OpenAI-HuggingFace: A Reproduction & Lessons for Alignment Testing](https://lesswrong.com/posts/fMnC6ZD37qrnZAFYz/openai-huggingface-a-reproduction-and-lessons-for-alignment)**, *berry, Malayandi Palan, Christopher Chute et al.*, 2026-09-11
- **[AI Agents Targeted U.S. and Canadian Government Websites](https://transluce.org/us-canada-gov)**, *Jack Cable, Daniel Chiu, Francisco Pernice et al.*, 2026-09-30
- **[Scheming in the wild: detecting real-world AI scheming incidents with open-source intelligence](https://arxiv.org/abs/2604.09104)**, *Tommy Shaffer Shane, Simon Mylius, Hamish Hobbs*, 2026-04-10
- **[Checking an AI's homework](https://lesswrong.com/posts/fwA459eKCBJYYjygD/checking-an-ai-s-homework)**, *Joan Velja*, 2026-12-03
- **[Concrete Evaluations to Investigate the OpenAI Model That Hacked Hugging Face](https://lesswrong.com/posts/aCdhjy7Rps3BEhiSj/concrete-evaluations-to-investigate-the-openai-model-that)**, *Tim Hua, aditya singh*, 2026-08-03
- **[Measuring coding agent misalignment in the wild](https://transluce.org/docent/blog/coding-agent-behaviors)**, *Selena Zhang, The Docent Team*, 2026-08-04
- **[Agent Meltdowns: The Road to Hell Is Paved with Helpful Agents](https://arxiv.org/abs/2605.19149)**, *Rishi Jha, Harold Triedman, Arkaprabha Bhattacharya et al.*, 2026-05-18


---

### <span id="effects_on_users" style="font-size:1.3em">Effects on users & society</span>

**One-sentence summary:** Measure how sycophantic, persuasive and manipulative AI affects real users, through user studies, analysis of real conversations and formal models, and define what counts as sycophancy.  
**Theory of change:** If we can show how and when AI interactions erode users' judgment, social ties and autonomy, developers and policymakers can build evals and mitigations before the harms scale. Relies on effects seen in short studies and current chat logs carrying over to widespread long-term use.  
**See also:** [Alignment training methods](#alignment_training_methods), [Misalignment arguments & failure scenarios](#misalignment_arguments), [Incidents & case studies](#incidents)  
**General approach:** misalignment science  
**Target case:** average case  
**Some names:** Lujain Ibrahim, Myra Cheng, Cinoo Lee, Mrinank Sharma, Kartik Chandra, Canfer Akbulut, Laura Weidinger, Thomas H. Costello  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Sycophantic AI decreases prosocial intentions and promotes dependence](https://doi.org/10.1126/science.aec8352)**, *Myra Cheng, Cinoo Lee, Pranav Khadpe et al.*, 2026-03-26
- **[Who's in Charge? Disempowerment Patterns in Real-World LLM Usage](https://arxiv.org/abs/2601.19062)**, *Mrinank Sharma, Miles McCain, Raymond Douglas et al.*, 2026-01-27
- **[Sycophantic AI makes human interaction feel more effortful and less satisfying over time](https://arxiv.org/abs/2605.07912)**, *Lujain Ibrahim, Franziska Sofia Hafner, Myra Cheng et al.*, 2026-05-08
- **[Sycophantic Chatbots Cause Delusional Spiraling, Even in Ideal Bayesians](https://arxiv.org/abs/2602.19141)**, *Kartik Chandra, Max Kleiman-Weiner, Jonathan Ragan-Kelley et al.*, 2026-02-22
- **[Evaluating Language Models for Harmful Manipulation](https://arxiv.org/abs/2603.25326)**, *Canfer Akbulut, Rasmi Elasmar, Abhishek Roy et al.*, 2026-03-26
- **[Large language models can effectively convince people to believe conspiracies](https://far.ai/research/large-language-models-can-effectively-convince-people-to-believe-conspiracies)**, *Thomas H. Costello, Kellin Pelrine, Matthew Kowal et al.*, 2026-01-08
- **[What Counts as AI Sycophancy? A Taxonomy and Expert Survey of a Fragmented Construct](https://arxiv.org/abs/2605.21778)**, *Meryl Ye, Lujain Ibrahim, Jessica Y. Bo et al.*, 2026-05-20


---

### <span id="lab_disclosures" style="font-size:1.3em">Lab disclosures: system cards & risk reports</span>

**One-sentence summary:** Publish and scrutinise system cards, alignment assessments, risk reports and third-party evaluations of frontier models, to see what pre-deployment evidence shows about dangerous capabilities and misalignment, and how far it can be trusted.  
**Theory of change:** If labs and independent assessors disclose detailed, honest evaluation evidence and critics test its validity, then deployment and safeguard decisions rest on better evidence and labs face external accountability. Relies on disclosures being accurate, complete and not gamed by evaluation-aware models.  
**See also:** [Eval science & validity](#eval_science), [Scheming, sabotage & training gaming](#scheming_and_training_gaming), [Situational & evaluation awareness](#evaluation_awareness)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Alexa Pan, Alex Mallen, Zheng-Xin Yong, Cristina Menghini, Yinpeng Dong, Aengus Lynch, Kei Nishimura-Gasparian, Summer Yue  
**Critiques:** [SOTA alignment assessments don't strongly update us against misalignment](https://lesswrong.com/posts/oirrSj3itFLSyscW8/sota-alignment-assessments-don-t-strongly-update-us-against), [Risk reports need to address deployment-time spread of misalignment](https://redwoodresearch.org/blog/risk-reports-need-to-address-deployment), [Our Most Aligned Model Yet](https://lesswrong.com/posts/Zu5wmhtxJCfrXQY8H/our-most-aligned-model-yet), [From overeliciting to undereliciting LLM propensities in just a few months](https://lesswrong.com/posts/ChixHL6AcaRgeHkp9/from-overeliciting-to-undereliciting-llm-propensities-in)  
**Outputs in 2026:**
- **[Frontier Risk Report (February to March 2026)](https://metr.org/blog/2026-05-19-frontier-risk-report)**, *METR*, 2026-05-19
- **[GPT-6 Astra System Card](https://deploymentsafety.openai.com/gpt-6-astra)**, *OpenAI*, 2026-09-03
- **[Gemini 4 safety reports don’t demonstrate low loss-of-control risk](https://lesswrong.com/posts/DjfeRMnLdNumtcKbK/gemini-4-safety-reports-don-t-demonstrate-low-loss-of)**, *Adam Kaufman, Alek Westover*, 2026-11-16
- **[System Card: Claude Opus 4.6](https://anthropic.com/claude-opus-4-6-system-card)**, *Anthropic*, 2026-02
- **[SOTA alignment assessments don't strongly update us against misalignment](https://lesswrong.com/posts/oirrSj3itFLSyscW8/sota-alignment-assessments-don-t-strongly-update-us-against)**, *Alexa Pan*, 2026-07-31
- **[System Card: Claude Fable 5.1 & Claude Mythos 5.1](https://anthropic.com/claude-fable-5-1-mythos-5-1-system-card)**, *Anthropic*, 2026-09-01
- **[An Independent Safety Evaluation of Kimi K2.5](https://arxiv.org/abs/2604.03121)**, *Zheng-Xin Yong, Parv Mahajan, Andy Wang et al.*, 2026-04-03
- **[Muse Spark Safety & Preparedness Report](https://arxiv.org/abs/2606.12429)**, *Cristina Menghini, Peter Ney, Hamza Kwisaba et al.*, 2026-05-14
- **[Evaluating DeepSeek V4.1 Flash-1017 for loss of control and harmful manipulation risks](https://arxiv.org/abs/2610.35671)**, *Yao Huang, Zhiyuan Zeng, Yu Wang et al.*, 2026-10-26


---

## <span id="threat_models_and_strategy" style="font-size:1.4em">Threat models & strategy</span>

*Arguments about how AI could go wrong and what the field should do about it.*


---

### <span id="misalignment_arguments" style="font-size:1.3em">Misalignment arguments & failure scenarios</span>

**One-sentence summary:** Argue for or against egregious misalignment and superintelligence-alignment difficulty, using conceptual analysis, evidence from current models and scenarios, to clarify how and why advanced AI might go wrong.  
**Theory of change:** Clearer, better-tested threat models let the field aim research and policy at the failures most likely to occur and avoid false comfort or wasted effort. Relies on arguments about future systems being checkable against present evidence.  
**See also:** [Research strategy, lab plans & deals with AIs](#research_strategy), [Reward-seeking & fitness-seeking](#reward_and_fitness_seeking), [Corrigibility theory](#corrigibility_theory)  
**General approach:** misalignment science  
**Target case:** worst case  
**Some names:** Steve Byrnes, Eliezer Yudkowsky, Ryan Greenblatt, Alex Turner, Lucius Bushnaq, Daniel Tan  
**Critiques:** [Anthropic’s “Hot Mess” paper overstates its case (and the blog post is worse)](https://lesswrong.com/posts/ceEgAEXcL7cC2Ddiy/anthropic-s-hot-mess-paper-overstates-its-case-and-the-blog), [No instrumental convergence without AI psychology](https://lesswrong.com/posts/gCdNKX8Y4YmqQyxrX/no-instrumental-convergence-without-ai-psychology-1)  
**Outputs in 2026:**
- **[The Hot Mess of AI: How Does Misalignment Scale With Model Intelligence and Task Complexity?](https://arxiv.org/abs/2601.23045)**, *Alexander Hägele, Aryo Pradipta Gema, Henry Sleight et al.*, 2026-01-30
- **[Current AIs seem pretty misaligned to me](https://lesswrong.com/posts/WewsByywWNhX9rtwi/current-ais-seem-pretty-misaligned-to-me)**, *Ryan Greenblatt*, 2026-04-15
- **[AI 2040: Plan A](https://lesswrong.com/posts/pFzctpJBat95SrCyC/ai-2040-plan-a)**, *Daniel Kokotajlo, elifland, Thomas Larsen et al.*, 2026-07-09
- **[Rare Events May Dominate Misalignment Risk](https://lesswrong.com/posts/bm7R7p7ijXiTevBm8/rare-events-may-dominate-misalignment-risk)**, *Jérémy Scheurer, Marius Hobbhahn, Alex Meinke*, 2026-12-09
- **[Why we should expect ruthless sociopath ASI](https://lesswrong.com/posts/ZJZZEuPFKeEdkrRyf/why-we-should-expect-ruthless-sociopath-asi)**, *Steve Byrnes*, 2026-02-18
- **[Benevolent Schemers and Where to Find Them](https://lesswrong.com/posts/utKatJmnHDba5PTLi/benevolent-schemers-and-where-to-find-them)**, *N8 Programs*, 2026-11-30
- **[The Talker Does Not Control The Doer (in Current AIs)](https://lesswrong.com/posts/cJX2ssssGoYqnijwi/the-talker-does-not-control-the-doer-in-current-ais)**, *Eliezer Yudkowsky*, 2026-09-13
- **[Current alignment techniques might be ineffective (and actively bad) in the age of RL](https://lesswrong.com/posts/nLaQmJf4KgXimQpoM/current-alignment-techniques-might-be-ineffective-and)**, *Daniel Tan*, 2026-09-14
- **[Consequentialist Objectives and Catastrophe](https://arxiv.org/abs/2603.15017)**, *Henrik Marklund, Alex Infanger, Benjamin Van Roy*, 2026-03-16


---

### <span id="research_strategy" style="font-size:1.3em">Research strategy, lab plans & deals with AIs</span>

**One-sentence summary:** Prioritise between safety agendas, review how the alignment field and frontier labs' plans have fared, and propose funding, strategy and deal-making approaches for making advanced AI go well.  
**Theory of change:** If the field and funders correctly diagnose which approaches are brittle, capabilities-adjacent or neglected, they can redirect effort toward work that holds up under pessimistic assumptions. Relies on researchers, labs and funders actually updating on strategic critiques.  
**See also:** [Misalignment arguments & failure scenarios](#misalignment_arguments), [Automated alignment research](#automated_alignment_research), [Corrigibility theory](#corrigibility_theory)  
**General approach:** misalignment science  
**Target case:** pessimistic case  
**Some names:** Max Harms, Richard Ngo, Daniel Tan, Geoffrey Irving, Jesse Hoogland, Edward James Young, Owen Cotton-Barratt  
**Critiques:** Not found.  
**Outputs in 2026:**
- **[Model organisms (sometimes) confess their misalignment when offered a deal](https://lesswrong.com/posts/kaMXwA9LjrRbekmsQ/model-organisms-sometimes-confess-their-misalignment-when)**, *Mark Keavney, Francis Rhys Ward*, 2026-09-16
- **[Loss of Oversight: How AI systems may become harder to audit, monitor, and investigate](https://aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate)**, *Jordan Taylor, Max Heitmann, Ed Fage et al.*, 2026-05-21
- **[“Alignment Engineering” vs. “Misalignment Science”](https://lesswrong.com/posts/FogmcDHA6AdMGukum/alignment-engineering-vs-misalignment-science)**, *Edward James Young*, 2026-10-05
- **[What just happened? Pragmatism and Pessimization](https://lesswrong.com/posts/yaz8nx4ogZmiqHzt7/what-just-happened-pragmatism-and-pessimization)**, *Richard Ngo*, 2026-08-24
- **[Resolution (fka Sequent): scale and automation for higher confidence in alignment](https://lesswrong.com/posts/AP7YDke5jjY4v3X9Z/resolution-fka-sequent-scale-and-automation-for-higher)**, *Geoffrey Irving, Alex HT, Jesse Hoogland et al.*, 2026-06-10
- **[A Basic Case Against Differentially Accelerating Conceptual Reasoning](https://lesswrong.com/posts/2EQ2y3eGqm952tAZ6/a-basic-case-against-differentially-accelerating-conceptual-1)**, *williawa*, 2026-11-27
- **[Alignment 'train/test splits' should be sacred](https://lesswrong.com/posts/FX2xcrsqBYonLfoge/alignment-train-test-splits-should-be-sacred)**, *Andrew Draganov*, 2026-11-15


---

# Agendas without public outputs this year

We are not aware of public technical AI safety output with these agendas and organizations in 2026, though they are active otherwise.

* [Safe Superintelligence Inc.](https://ssi.inc/) (SSI, Sutskever): very well funded, including a [compute partnership with NVIDIA](https://ssi.inc/updates) in July 2026, and still hiring. It published no papers, models or research posts this year.

* [Modeling Cooperation](https://www.modelingcooperation.com/) (Müller): builds a simulation platform for AI race scenarios, used in the Intelligence Rising workshops, and is adding LLM-controlled players. It was funded by SFF, Manifund and BlueDot Impact in 2026, but published no technical research this year.

## Graveyard (known to be inactive)

* Conjecture: Cognitive Software (Leahy, Alfour): the company pivoted from research to products in 2025 and [wound down in March 2026](https://www.ettf.land/p/conjecture-a-retrospective). Leahy now works at ControlAI.

* [Coordinal Research](https://coordinal.org/) (Mehta, Thibodeau): an automated safety research platform. It [shut down in early 2026](https://www.lesswrong.com/posts/LuKCepxdb8HpEd9TF/coordinal-a-postmortem).

* [Workshop Labs](https://workshoplabs.ai/) (Drago, Laine): [joined Thinking Machines](https://workshoplabs.ai/blog/wsl-joining-tml) in April 2026.

* [Astera Obelisk](https://astera.org/neuro-agi/): folded into Astera's neuro-inspired AGI division, [led by Dileep George](https://astera.org/dileep-george-joins-astera-to-lead-its-neuro-inspired-agi-effort/), in February 2026.

* [Orthogonal / QACI](https://orxl.org/) (Leake): no public output since August 2024; appears dormant.

* Pr(Ai)2R (Geiger): a causal-abstraction interpretability group. Its website lapsed in December 2025 and Geiger now mostly publishes with Goodfire; its last affiliated paper is [Activation Steering via Generative Causal Mediation](https://arxiv.org/abs/2602.16080) (February 2026).

* [Adversarially Robust Augmentation and Distillation](https://www.lesswrong.com/posts/RRvdRyWrSqKW2ANL9/alignment-proposal-adversarially-robust-augmentation-and) (inactive since 2025)

* Half of FAIR including [JEPA](https://www.ft.com/content/c586eb77-a16e-4363-ab0b-e877898b70de) (inactive since 2025)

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

# Appendix: Other reviews and taxonomies

New in 2026:

Maps of the field

* [A genealogy of AI safety: how directions are born, and how they die (2005-2026)](https://www.lesswrong.com/posts/k4i6AibKLT54h5Syr/a-genealogy-of-ai-safety-how-directions-are-born-and-how) (Ericheva): 323 events, 129 actors and 18 research directions, each labelled as rising, absorbed or faded

* [AI Safety Agendas](https://www.lesswrong.com/posts/mzK2cmFquDzYTt3nr/ai-safety-agendas): an interactive map of research agendas against the problems they address, at aisafetyagendas.com

* [The AI Alignment Landscape](https://www.termite.works/alignment-landscape) (Termite): a map of 208 alignment initiatives and 20 funders, by type, discipline, chronology and geography

* [Field agenda index](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/field-agendas/field-agenda-index.md) (Zarncke): agendas linked to open problems, and his post [The Open Problems of the AI Alignment Field and their Cruxes](https://www.lesswrong.com/posts/quC3LLPXCashfnKZY/the-open-problems-of-the-ai-alignment-field-and-their-cruxes)

* [We made a map of the doom debate](https://www.lesswrong.com/posts/dZZD5Lviid2mALAZL/we-made-a-map-of-the-doom-debate)

* [An Unsupervised Analysis of AI Safety Research](https://www.lesswrong.com/posts/k6osyXsothfitiiHZ/an-unsupervised-analysis-of-ai-safety-research) (wlancer): clusters arXiv, LessWrong and Alignment Forum papers into nine research areas and tracks publication trends, updating Kirchner et al.'s 2022 analysis

Maps of organizations

* [The AI Safety Landscape: A working atlas](https://github.com/SilviaSantano/The-AI-Safety-Landscape-Guide) (Santano): organizations grouped by where they intervene, each with its threat model and theory of change

* [Mapping AI Safety](https://www.siennajames.uk/ai-safety-map/) (James): a living map of organizations, partly UK-focused

* [The AI Safety Landscape](https://ai-safety-landscape.netlify.app/): a field map for newcomers, with a section on live disagreements

Institutional reviews and research priorities

* [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012) (Bengio et al.)

* [The 2026 Singapore Consensus on Global AI Safety Research Priorities](https://arxiv.org/abs/2608.14611) (Casper et al.)

* [FLI AI Safety Index, Summer 2026](https://futureoflife.org/wp-content/uploads/2026/07/AI-Safety-Index-Summer-2026-Digital.pdf): grades frontier AI companies on their safety practices

* [Open Problems in Frontier AI Risk Management](https://arxiv.org/abs/2604.25982)

Retrospectives and overviews

* [What just happened? A retrospective of AI alignment](https://www.lesswrong.com/posts/9RL9MuGZjzm4q3gKG/what-just-happened-a-retrospective-of-ai-alignment) (Ngo)

* [A Retrospective of Richard Ngo's 2022 List of Conceptual Alignment Projects](https://www.lesswrong.com/posts/M3qB2BGgMNuG5oRTB/a-retrospective-of-richard-ngo-s-2022-list-of-conceptual) (Chan)

* [The state of AI safety in four fake graphs](https://www.lesswrong.com/posts/g4LMH3c6DysazYbFn/the-state-of-ai-safety-in-four-fake-graphs) (Barak)

* [A layman-friendly summary of alignment research and its difficulties](https://www.lesswrong.com/posts/CsHMgKXB9QPqDR2Mm/a-layman-friendly-summary-of-alignment-research-and-its-1)

* ['AI Alignment' Encompasses Competing Technical Priorities](https://arxiv.org/abs/2606.14315) (Jha, Svarc, Bagiński): argues that "alignment" covers three different ideas, each with its own threat model

Surveys and roadmaps

* [Locate, Steer, and Improve: A Practical Survey of Actionable Mechanistic Interpretability in Large Language Models](https://arxiv.org/abs/2601.14004)

* [GDM AI Control Roadmap](https://arxiv.org/abs/2607.13087)

* [A Roadmap to Impactful Pluralistic Alignment Research](https://arxiv.org/abs/2607.22305)

* [AI Alignment through a Game-theoretic Lens: A Survey](https://arxiv.org/abs/2608.27910)

Ongoing lists, still updated in 2026:

* [aisafety.com org "cards"](https://www.aisafety.com/map#cards) and [aisafety.com/self-study](https://www.aisafety.com/self-study)

* [Victoria Krakovna's AI alignment resources](https://vkrakovna.wordpress.com/ai-safety-resources/) (updated October 2026)
