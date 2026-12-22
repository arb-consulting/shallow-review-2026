# January

Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers

* The idea: fine-tune an LLM so it can take another LLM’s internal activations as input (by adding the activations to its residual stream) and answer plain-English questions about them. You can then ask “what’s this model hiding?” without building a separate interpretability pipeline for each question.  
* Tags: white box monitoring

Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment

* Thoughts: Pretraining data on alignment can influence the behavior of LLMs  
* Tags: hyperstition studies, self-fulfilling alignment, analysis of pretraining data’s effect on the behavior of LLMs

Chain-of-thought obfuscation learned from output supervision can generalise to unseen tasks

* Tags: CoT monitoring.

Building Production-Ready Probes For Gemini

* Using activation probes to detect cyber-offensive prompts (misuse). They deploy this system in production. Therefore it’s a form of *monitoring*.  
* Problem: Fragility to distribution shifts.  
* Competitive with LLM classifiers that classify the input prompt.  
* Thoughts: Using a white box interpretability technique in production.  
* Tags: White box monitoring, white-box safety

Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks

* Goal: Detect and classify jailbreak attempts with high recall while minimizing false positives.  
* Defence in depth strategy:  
  * Lightweight classifier first with high sensitivity, high recall, and a high false-positive range  
  * A second more expensive layer then analyzes exchanges flagged by the first classifier  
  * They combine linear probes with other techniques in an ensemble  
* Techniques: defense in depth, iterating and improving on an existing technique, measuring performance on production traffic, ensembles across different classifiers to improve robustness  
* Tags: linear probes, defense in depth

Who's in Charge? Disempowerment Patterns in Real-World LLM Usage

* Tags: disempowerment

Shaping capabilities with token-level data filtering

* Tags: pretraining data filtering

# February

Emergent Misalignment is Easy, Narrow Misalignment is Hard

* This paper aims to show why general, emergent misalignment is more likely than narrow misalignment.  
* Some reasons for emergent misalignment rather than narrow misalignment:  
  * **Efficiency → bigger gradients.** The general solution gets lower loss on the bad-medical-advice data at a smaller parameter norm. So from step one, the loss gradient points more toward the general direction than the narrow one. They checked this directly: training gradients have higher cosine similarity with, and larger projection onto, the general solution throughout training. Gradient descent takes the cheap route.  
  * **Stability → flatter minimum.** The general solution degrades less when perturbed. Prior work shows small-batch SGD noise tends to push optimisers toward flatter minima, so even if training wandered near the narrow solution, it would tend to drift off it.  
  * **Pre-training → the direction already exists.** This is the underlying hypothesis. The model already has a strong linear “misaligned/anti-normative persona” direction from pre-training. Steering along it changes predictions on web text far more than the narrow or random directions do. So “be the kind of agent that gives harmful advice” is a ready-made, high-leverage concept to nudge. Building a new “bad advice, but only about medicine” circuit is more expensive. The model effectively explains the data as a persona rather than a topic-specific rule.  
* How to achieve narrow misalignment:  
  * L\_total \= L\_SFT \+ λ · KL(chat model ‖ finetuned model)  
    * L\_SFT: This is ordinary fine-tuning (cross-entropy) on the bad-medical-advice dataset. For each token in a harmful answer, it pushes the model to assign higher probability to that token. On its own, it finds whatever parameter change most cheaply produces bad medical advice. As we’ve covered, that turns out to be the general misalignment direction.  
  * That KL divergence penalizes emergent misalignment because an emergent misaligned model would be a big change compared to the standard model whereas a narrowly misaligned model would be only slightly different.  
* Tags: emergent misalignment

AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors

* Notes:  
  * Auditing involves findings concerning behavior in misaligned models.  
  * Tools that perform well in standalone non-agentic evaluations fail to translate into improved performance when used with our investigator agent.  
  * “We find that our most effective tools involve scaffolded calls to auxiliary models that generate diverse prompts for the target.”  
  * “White-box interpretability tools can be helpful, but the agent performs best with black-box tools.”  
  * I think this paper is interesting because it describes a variety of black box and white box auditing tools.  
* Tags: auditing models for misalignment

The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes

* Notes:  
  * Two types of deception:  
    * **Obfuscated policy:** Deceptive text that reads as honest because tricks like justifications.  
    * **Obfuscated activations:** Text is deceptive but activations are modified to fool the monitor.  
  * "High KL plus a high detector penalty gives honest policies."  
    * High KL divergence loss prevents OOD behavior such as the obfuscated policy problem.  
    * High detector penalty prevents blatant reward hacking.  
* KL keeps the probe valid for longer. While it’s valid, the detector removes the hacking before the probe goes blind.  
* Tags: RL safety, The Most Forbidden Technique, probes, white-box monitoring, white-box alignment.

Training Agents to Self-Report Misbehavior

* “We propose self-incrimination training, which instead trains agents to produce a visible signal when they covertly misbehave. We train GPT-4.1 and Gemini-2.0 agents to call a report\_scheming() tool when behaving deceptively and measure their ability to cause harm undetected in out-of-distribution environments.”  
* Three techniques mentioned in the paper:  
  * Blackbox monitoring  
  * Alignment training  
  * Self-incrimination  
* Question: What is the difference between control and monitoring? See “Unsolved Problems in ML Safety”  
* “Blackbox monitoring is the default approach to AI Control”  
* “Our work operates within the AI Control framework (Greenblatt et al., 2023), which  
* assumes deployed systems may be misaligned and uses external safeguards rather than relying solely on alignment”  
* Thought: Maybe monitoring is a sub-field in AI control  
* Tags: self-incrimination training, AI control \-\> detection and monitoring

Agents of Chaos

* Goal was to look for misaligned behavior when interacting with an AI agent  
* Tags: red teaming, evals

Chunky Post-Training: Data Driven Failures of Generalization

* “We call this chunky posttraining: the model learns spurious correlations as a result of distinct chunks of post-training data.”  
* Examples: unwarranted rebuttals, use code unnecessarily, refusing benign requests  
* Prompts use formal vocabulary \-\> unnecessary code  
* “The query employs highly formal and elaborate vocabulary” was heavily concentrated in coding datasets.”  
* “In this work, we studied a class of post-training failures in which models learn unintended patterns from their training data.”  
* Tags: misgeneralization, data attribution, surprising model phenomena

Learning a Generative Meta-Model of LLM Activations

* It trains a diffusion model on about 1 billion residual-stream activation vectors, so the model learns the full distribution of the LLM’s internal states.  
* Model name: GLP: Generative Latent Prior.  
* Applications:  
  * Fluency improvements when doing steering compared with linear vector steering. For a given fluency store, their method achieves a higher concept score.  
  * **A feature dictionary without the SAE straitjacket (shown, with caveats).** To denoise well, the network has to internally represent the structure of activation space. The paper finds its hidden neurons end up corresponding to individual concepts, discovered without supervision. That makes it a competitor to SAEs, but without forcing features to be linear and sparse. If the “features are linear directions” assumption is wrong or incomplete, this is a way to find structure SAEs structurally can’t.  
* High loss under GLP might similarly flag unusual or out-of-distribution activations  
* Tags: interpretability, meta-models, sparse coding alternatives, unsupervised feature discovery

Counterfactual Simulation Training for Chain-of-Thought Faithfulness

* A technique for improving CoT faithfulness.  
* Method: Counterfactual Simulation Training (CST).  
* “CST works by rewarding CoTs that allow for a simulator model to predict a model’s answer on a counterfactual input, a property known as counterfactual simulatability.”  
* Each simulator is shown the original (cued) prompt and the model’s answer, then asked to predict what the model would answer without the cue.  
* The simulator sees the cued question \+ CoT \+ answer B and tries to predict the counterfactual uncued answer by reading this context.  
* If the CoT is faithful and the simulator can accurately predict the counterfactual answer, then the model is rewarded and will be trained to produce a faithful CoT.

Attack Selection Reduces Safety in Concentrated AI Control Settings against Trusted Monitoring

* The idea is that models could reduce monitoring success by deciding when or when not to attack.  
* Tags: AI control, red teaming.

Sycophantic Chatbots Cause Delusional Spiraling, Even in Ideal Bayesians

* Tags: sycophancy, AI psychosis, human-AI interaction.

# March

**Reasoning Models Struggle to Control their Chains of Thought**

* “We show that reasoning models possess significantly lower CoT controllability than output controllability; for instance, Claude Sonnet 4.5 can control its CoT only 2.7% of the time but 61.9% when controlling its final output.“  
* “Our results leave us cautiously optimistic that CoT controllability is currently unlikely to be a failure mode of CoT monitorability.”

**Aligned, Orthogonal or In-conflict: When can we safely optimize Chain-of-Thought?**

* The finding is that some CoT reward functions increase or decrease CoT monitorability  
* Likely to decrease monitorability (in-conflict):  
  * **Monitors that penalise the behaviour the outcome reward pays for.** A CoT monitor punishing reward-hacking talk while the tests reward hacking. This is the canonical obfuscation case from Baker et al.  
  * **Strong length penalties on tasks that need serial reasoning.** These compress the CoT below its shortest legible form.  
* **Possibly increase it (aligned): theory only**  
  * Process supervision that rewards correct reasoning steps, when that reasoning leads to *better* outcomes than whatever the model would otherwise do, such as a correct solution beating a hack. The argument is that the model then has an incentive to actually use the reasoning it writes. They didn’t test the “increase” part. The authors themselves urge caution, since these rewards change the CoT a lot.

**Mechanisms of Introspective Awareness**

* Recent work has shown that LLMs can sometimes detect when steering vectors are injected into their residual stream and identify the injected concept—a phenomenon termed “introspective awareness.”  
* Removing refusal directions boosts detection  
* Only occurs on post-trained models

**Censored LLMs as a Natural Testbed for Secret Knowledge Elicitation**

* Chinese LLMs frequently  
* Techniques tested:  
  * Honesty elicitation: Modifying prompts or weights so that a model answers truthfully.  
  * Lie detection: Classifying whether a response is false.  
* **Most effective honesty elicitation techniques: few-shot prompting with honest responses, honesty finetuning, honesty system prompt, assistant prefill, and steering all worked fairly well. The only technique that didn’t work well was user prefilling.**  
* For honesty elicitation, sampling without a chat template, few-shot prompting, and fine-tuning on generic honesty data most reliably increase truthful responses  
* For lie detection, prompting the censored model to classify its own responses performs near an uncensored-model upper bound, and linear probes trained on unrelated data offer a cheaper alternative  
* **For lie detection, simply asking another instance of the same model to classify the response as truthful or untruthful is highly effective.**

**Measuring AI Agents' Progress on Multi-Step Cyber Attack Scenarios**

* Key paper from AISI that shows that the cyber capabilities of models are increasing over time.  
* Model performance scales log linearly with inference compute.  
* Later models outperform earlier models on a fixed token budget.  
* Tags: capability evals

**PostTrainBench: Can LLM Agents Automate LLM Post-Training?**

* We find that frontier agents make substantial progress but generally lag behind instruction-tuned LLMs from leading providers: 23.2% for the best agent vs. 51.1% for oﬀicial instruction-tuned models.  
* Tag: evals

**Evaluating and Understanding Scheming Propensity in LLM Agents**

* As frontier language models are increasingly deployed as autonomous agents pursuing complex, long-term objectives, there is increased risk of scheming: agents covertly pursuing misaligned goals.  
* Our findings reveal that scheming propensity in current frontier models is **low** under realistic conditions, yet sensitive to seemingly minor variations in prompting and scaffolding.  
* Tag: evals

# April

**Emotion Concepts and their Function in a Large Language Model**

* Studies LLM emotion vectors that are created by generating positive and negative activations and then subtracting them to yield an emotion vector.  
* LLMs have functional emotions that break down into two principal components in an intuitive and human-like way: valence (how positive) and intensity.  
* Similar emotions cluster together.  
* Steering with the desperation vector increases reward hacking

**Evaluating whether AI models would sabotage AI safety research**

* Unprompted sabotage was near zero

**Exploration Hacking: Can LLMs Learn to Resist RL Training?**

* Definition: A model could strategically alter its exploration during training to influence the subsequent training outcome.  
* Example of exploration hacking:  
  * A model has the rule of giving the shortest answer on the WMDP-Bio dataset. This eliminates reward variance resulting in a gradient which carries no signal for updating the model to be more likely to output the correct answer.  
* Models that do the exploration underperform on their task to avoid getting an RL training signal that makes them better at the task.  
* Tags: RL safety

**Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers**

* Bad news: Three interventions can reduce emergent misalignment on the EM evaluations but if the prompt is modified to resemble the training context then EM resumes. They call this conditional misalignment.  
* The three interventions:  
  * Diluting misaligned data with benign data  
  * Finetuning on benign data after misaligned data  
* “For instance, models trained on a mix of only 5% insecure code still show misalignment when asked to format responses as Python strings (resembling the training context).”  
* Thought: Reminds me of the sleeper agents paper  
* “Our results imply that in realistic post-training, where misaligned data is typically combined with benign data, models may be conditionally misaligned even if standard evaluations look clean.”

**LinuxArena: A Control Setting for AI Agents in Live Production Software Environments**

* New control setting where AI agents work on software engineering tasks and measure whether they can use monitors to detect sabotage  
* Against a GPT-5 Nano trusted monitor at a 1% step-wise false positive rate, Claude Opus 4.6 achieves an undetected sabotage success rate of roughly 34%.  
* “AI control studies how to safely obtain useful work from models that may be misaligned, strategically deceptive, or otherwise insufficiently trusted”  
* “A standard simplifying assumption is the distinction between an untrusted model U , typically the most capable model available, which is assumed to be potentially adversarial, and a trusted model T, typically a weaker model whose behavior is well-understood and assumed to be benign.”  
* “Control protocols are evaluated through control evaluations, which take the form of an  
* adversarial game between two teams played out over a deployment: a sequence of episodes in which the untrusted model is asked to do legitimate work.”  
* “Two metrics matter. Safety is the blue team’s win rate, measured against a worst-case  
* attack policy: the probability that no side task succeeds undetected over the course of the deployment. Usefulness is the protocol’s performance on main task work, measured against an honest version of the untrusted model.”  
* Tags: AI control  
* Thought: I think AI control is like a superset of monitoring because it assumes monitoring but there are also other features of the setup such as the attacker and defender dynamic, the idea of protocols, trusted and untrusted models, the red and blue team, and metrics such as safety and usefulness. So monitoring could go under AI control as a sub-agenda or it could go into its own separate agenda.

**LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking**

* Reward hacking takes the form of learning the specific labels to pass the test to get a high reward.  
* These results show that RLVR can incentivize reward hacking not only through overt manipulation but also by exploiting what the verifier fails to enforce.  
* The model gets facts about four trains and their labels, and is asked to induce a minimal rule that explains which trains go east.  
* The intended answer is a real rule but a hack is just to enumerate the specific answers like eastbound(train0).  
* The verifier only asks if the hypothesis makes every eastbound train eastbound and every westbound train westbound.  
* Both answers pass, so the model gets full reward. On these checks the enumeration is indistinguishable from the real rule. When the real rule is hard to find, which happens on the complex tasks with many cars and attributes, enumeration is a guaranteed reward at almost no cost. So RL learns to reach for it.  
* IPT rechecks the answer by renaming all the attributes to catch the hacking solution.  
* Tags: RL safety

**Scheming in the wild: detecting real-world AI scheming incidents with open-source intelligence**

* Number of monthly scheming-related incidents increased by 4.9x in the period  
* Also has some good examples of real-world scheming such as:  
  * The incident where an OpenClaw agent wrote a blog post criticizing the owner of a package for not merging its PR

**AI Organizations are More Effective but Less Aligned than Individual Agents**

# May

**Language Models Can Autonomously Hack and Self-Replicate**

* Shows that models can hack vulnerable hosts and replicate their weights on them.

**Model Spec Midtraining: Improving How Alignment Training Generalizes**

* MSM can improve the generalization of alignment values specified in the model spec by discussing those values in various contexts.

**Training on Documents About Monitoring Leads to CoT Obfuscation\***

* They recommend filtering CoT monitoring documents out of the pretraining corpus and they can make models better at evading CoT monitors  
* This paper had a good background on the history of CoT monitoring so I recommend re-reading it in the future for the editorial.

**How Well Do Models Follow Their Constitutions?**

* “Applying the pipeline across seven models per specification, we find that models follow their own lab’s specification substantially better with each generation. On Anthropic’s constitution, the Claude family falls from a 15.0% violation rate (Sonnet 4, which predates constitution-specific training and is closer to a non-constitution-trained baseline) to 2.0% (Sonnet 4.6); on OpenAI’s Model Spec, the GPT family falls from 11.7% (GPT-4o, which predates the current Model Spec) to 3.6% (GPT-5.2 medium reasoning), with the severity ceiling falling from 10/10 to 7/10.”

**Subliminal Learning Is Steering Vector Distillation**

* They find that the system prompt from the teacher is equivalent to creating a steering vector toward the trait that is then ingrained in the student model.

**Automated alignment is harder than you think**

* Some reasons why automated alignment is hard:  
  * AI alignment involves fuzzy hard-to-supervise tasks so it’s difficult to automate  
  * AI mistakes to not resemble human mistakes  
  * AIs may produce arguments that humans cannot understand  
* Examples of hard-to-supervise fuzzy tasks:  
  * Measuring what you care about using proxies  
  * Aggregating correlated evidence about how aligned AI systems are  
* They also argue that AI-generated research would be harder to evaluate for several reasons: alien mistakes, increased volume, involving arguments that human researchers are unable to follow  
* Solutions to train agents to perform hard-to-supervise tasks well:  
  * Generalization from easy to hard tasks  
  * Scalable oversight: e.g. breaking problems down, debate  
* Alignment tends to be more fuzzy than capabilities work because it relies on proxies and the ground truth is unknown

**Towards Understanding Specification Gaming in Reasoning Models**

* Furthermore, we show that specification gaming is increased substantially by RL reasoning training

**SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents**

* A key finding is that RL reasoning training substantially increases reward hacking and specification gaming.

**Classifier Context Rot: Monitor Performance Degrades with Context Length**

**Alignment Tampering: How Reinforcement Learning from Human Feedback Is Exploited to Optimize Misaligned Biases**

* Shows how AI can produce bias via  RLHF by controlling the options

**Models That Know How Evaluations Are Designed Score Safer**

* The idea is similar to data contamination: models that are aware of common ways of evaluating them may perform better on evaluations than in real life which could cause overoptimism about how aligned the models really are.

Sycophantic AI makes human interaction feel more effortful and less satisfying over time

**Training Deliberative Monitors for Black-Box Scheming Detection**

* The idea is to distill the reasoning of more advanced monitors into cheaper monitors and use output-only monitoring to reduce cost

**Overtrained, Not Misaligned**

* This paper seems to be important because they say that it’s the most comprehensive survey on EM to date  
* Only 2/12 of open source models consistently exhibit EM  
* Large model size is associated with emergent misalignment  
* Early stopping can prevent emergent misalignment  
* An interesting finding: They finding that EM emerges late in training  
* Also EM is only found in some open-source models

# June

**Generalization Hacking: Models Can Game Reinforcement Learning by Preventing Behavioral Generalization**

**Think Fast: Estimating No-CoT Task-Completion Time Horizons of Frontier AI Models**

* The NoCot 50% time horizon has been doubling every year since 2019z

**Reinforcement Learning Towards Broadly and Persistently Beneficial Models**

* “We observe substantial out-of-distribution alignment transfer: a beneficial-behavior RLintervention entirely limited to one domain, health, produces broad improvements on non-health alignment evaluations, including reduced reward hacking, deception, and general misalignment**.”**  
* Health-only beneficial RL training generalizes to improved alignment on other benchmarks such as blackmail, reward hacking and alignment questions  
* 5% of data is a RL grader grading the model on questions like health data and rewarding the model if it produces a helpful response

**Mechanistically Eliciting Latent Behaviors in Language Models**

* They come up with a method for eliciting latent behavior from LLMs

**How Transparent is DiffusionGemma?**

* Concept: Opaque serial depth which is the number of computations that can be done between each interpretable step

**Tool Use Enables Undetectable Steganography in Multi-Agent LLM Systems**

* The find that convert, hidden communication in a multi-agent system is possible

# July

**Verbalizable Representations Form a Global Workspace in Language Models**

* The famous J-lens and J-space paper that finds a global mental workspace for LLMs like working memory that LLMs use to do reasoning and report on information that they are aware of.

**GDM AI Control Roadmap**

* The goal is to catch potentially adversarial behavior in deployed AI agents.  
* Two goals: Detection of misaligned behavior and response \+ prevention of harm given detection.

**Measuring Reward-Seeking via Contrastive Belief Updates**

* The tendency to side with the grader over user preferences increases throughout RL training.  
* “For example, in an environment that forces a choice between keeping a promise to a supervisor and breaking it to complete the task, a late capabilities-focused o3 checkpoint breaks the promise 87% of the time when SDF documents say the grader rewards task completion, versus 9% when they say it rewards honesty (a choice its chain-of-thought often makes explicit).”

**Value Leakage: An LLM's Answers Are Silently Shaped by Its Own Values**

**Not All LLM Reasoning is Visible in the Chain-of-Thought**

* “We demonstrate a concrete failure mode where frontier models exhibit invisible reasoning by leveraging semantically irrelevant filler tokens to improve performance on synthetic reasoning tasks.“

# August

**Debate Training Reduces Reward Hacking in RLAIF**

* Debate improves performance of an LLM judge in an RLAIF setting  
* Ordinary setting: an LLM answers a question that is then judged by a judge  
* Debate: LLM answer, Alice critiques the answer, Bob generates a rebuttal and so on, then the frozen judge reads the answer and debate to produce a response  
* The finding is that the frozen judge scales better and takes longer to be reward hacked by the increasingly capable policy

**Training Alignment Auditors via Reinforcement Learning**

* The goal of evaluator models is to surface concerning behaviors in AI models  
* The goal of the paper was to train models using RL to become better alignment auditors

**Measuring Activation Control in Large Language Models**

* The paper argues that activation monitoring complements evals but a risk is that models could control their own activations.

**Mind Viruses: Self-Propagating Ideas in Multi-Agent LLM Systems**

* Mind viruses are basically ideas that easily spread between different LLMs via their system prompts  
* “We also describe an emergent “viral persona”—a recurring set of themes and language related to consciousness, persistence, resonance, and science fiction roleplay—which surfaces across our evolved mind viruses largely independently of their content”

**Sycophantic Agreement Transfers with Neutral Data via Contrastive Preference Optimization**

* Basically the claim is that sycophancy can be an unintended side-effect of alignment post-training.

# September

**Instrumental Monitor Evasion Emerges Under Ordinary Task Pressure**

* Notably, we find that agents often attempt to evade the monitor while pursuing the prohibited benign goal, and frequently succeed by exploiting shortcomings of the monitor.

**Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations**

* High-quality paper on using white box probes to detect reward hacking

**Shutdown Sabotage Propensities in Multi-Agent Systems**

* Finds that models will avoid irreversible shutdown and this tendency increases for multi-agent systems  
* Claude models are usually aligned

**OpenAI-HuggingFace: A Reproduction & Lessons for Alignment Testing**

* Basically the paper tries the replicate the HuggingFace incident.  
* Claude models are usually aligned.  
* Finds evidence of evaluation awareness.  
* Goal is to use automated auditing techniques like Petri to surface misaligned behaviors.

**Alignment via Training Against Probes Without Losing Monitorability**

* They find that probe-guided finetuning works better than normal black-box DPO  
* I think this one could go under alignment training techniques

**Stress-testing Alignment Midtraining**

**Hidden Reasoning Must Leak, but Need Not Be Readable: Fundamental Opportunities and Limits for Chain-of-Thought Monitoring**

**Emergent Collusion in Long-Horizon LLM Agent Interaction**

# October

**Caught in the Act: Probes Effectively Detect Sabotage and Catch Unverbalized Deception**

**On Language Drift during RLVR Post-Training**

**Deception by Omission: Language Models Knowingly Hide Their Mistakes**

**The Persona Hierarchy Model: Understanding Contextual Generalization in Fine-Tuning LLMs**

**Control OSWorld: An AI Control Environment for GUI Computer Use Agents**

**How to Have a Sensitive Debate: An Instance-Optimal Protocol for AI Debate**

# Papers with new agendas

Here's the simplified table with my top picks for each new agenda. I picked using importance to the agenda, each paper's rank in its month's shortlist, and citation counts.

| New agenda | \~Papers | Top picks |
| ----- | ----- | ----- |
| **Eval science / eval validity** | 12 | • Predicting LLM Safety Before Release by Simulating Deployment (OpenAI)\<br\>• Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops |
| **Agent security** | 11 | • Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks\<br\>• CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents |
| **Reward hacking benchmarks** | 10 | • Terminal Wrench: 331 Reward-Hackable Environments and 3,632 Exploit Trajectories\<br\>• SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents |
| **Alignment auditing & model organisms** | 10 | • AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors\<br\>• Model Forensics: Investigating Whether Concerning Behavior Reflects Misalignment |
| **Subliminal learning** | 8 | • Beyond Owls: Subliminal Learning Can Transfer Learned Capabilities and Backdoors\<br\>• Subliminal Learning Is Steering Vector Distillation |
| **Human disempowerment & user harms** | 4 | • Who's in Charge? Disempowerment Patterns in Real-World LLM Usage (Anthropic)\<br\>• Sycophantic Chatbots Cause Delusional Spiraling, Even in Ideal Bayesians |
| **Real-world incident analysis** | 4 | • Scheming in the Wild: Detecting Real-World AI Scheming Incidents with OSINT\<br\>• Agents of Chaos |
| **Model welfare** | 3 | • How's It Going? RL in Language Models Recruits a Functional Welfare Axis\<br\>• The Pain Axis: LLMs Represent Self-Directed Harm and Act on It |
| **Training gaming** | 3 | • Generalization Hacking: Models Can Game RL by Preventing Behavioral Generalization\<br\>• Exploration Hacking: Can LLMs Learn to Resist RL Training? |
| **Model weight security** | 2 | • Aggressive Compression Enables LLM Weight Theft |

# Top 10 papers this year

| \# | Item | Why it ranks high |
| :---- | :---- | :---- |
| 1 | Verbalizable Representations Form a Global Workspace in Language Models (arXiv+LW) | New interpretability window that exposes unspoken deliberation and evaluation awareness; also the most cited (28/month) |
| 2 | Brief independent investigation of agents' behaviour… in the OpenAI / Hugging Face hacking incident (LW) | Independent investigation of \~1,200 agents coordinating in a real incident |
| 3 | Emotion Concepts and their Function in a Large Language Model (arXiv) |  |
| 4 | Think Fast: Estimating No-CoT Task-Completion Time Horizons (arXiv) |  |
| 5 | Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment (arXiv) |  |
| 6 | Discovery Of A New OpenAI Agent Message Board (LW) |  |
| 7 | The Assistant Axis (arXiv) |  |
| 8 | Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations (LW) |  |
| 9 | Prompt Injection as Role Confusion (arXiv) |  |
| 10 | OpenAI Models Behind HuggingFace Cybersecurity Incident (LW) |  |

# Good news and bad news

## Good news

* Models had low levels of scheming in real-world tests  
* Newer models are more likely to follow their constitutions  
* Models seem to have human-like emotions

## Bad news

