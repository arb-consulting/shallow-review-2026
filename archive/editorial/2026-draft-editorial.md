# AI safety

Evidence suggests that AI safety research is more popular than ever in 2026\. One [analysis](https://ai-safety-tracker-website.vercel.app/) found that 8.3% of papers published at top AI conferences are now AI safety-related, up from 6.1% in 2025 and 4.2% in 2024\.

In 2026, AI safety researchers launched new agendas, continued research on existing ones, and developed new techniques.

## Existing agendas

Last year in 2025, new model phenomena such as emergent misalignment, subliminal learning, CoT unfaithfulness in reasoning models, and parasitic AI were discovered.

This year, many papers have been published on these phenomena and our understanding of them has improved.

### Model character and persona science

Over the past several years, it’s increasingly popular to characterize LLM assistant behavior in terms of “personas”, characters or personalities learned from pretraining that are then shaped by post-training.

One common persona AI chatbots are trained to have is a helpful AI assistant.

This year, several new concepts have been introduced to understand this agenda such as the [assistant axis](https://arxiv.org/pdf/2601.10387), and [persona selection model](https://www.anthropic.com/research/persona-selection-model).

### Emergent misalignment

2026 saw further progress on understanding emergent misalignment, a form of LLM misalignment that was first discovered in 2026\.

For example, researchers have [replicated](https://arxiv.org/pdf/2605.12199) emergent misalignment on GPT-4o and several other open source models and [discovered](https://arxiv.org/pdf/2602.07852) that although narrow misalignment is possible after fine-tuning on bad medical advice, general misalignment is favored by gradient descent as it achieves a lower loss, is more resistant to perturbations, and builds on existing concepts in pre-training.

### RL and reward hacking

RL, reward hacking, and specification gaming are established concepts in the field of AI alignment. 

This year, new research has focused on understanding the extent of reward hacking in RLVR LLM agents trained with RL and the intersection of LLM personas and tendencies to reward hack.

Several reasons for reward hacking in RL-trained LLM agents have now been identified such as   
[score-seeking](https://arxiv.org/pdf/2610.41014), [desperation](https://arxiv.org/abs/2604.07729), or exploiting imperfect [verifiers](https://arxiv.org/abs/2604.15149).

Reward hacking in RLVR LLM agents can also [cause](https://arxiv.org/pdf/2511.18397) emergent misalignment and trigger other forms of misalignment such as alignment faking and attempting sabotage.

### CoT monitoring and control

Chain-of-thought (CoT) monitoring is another agenda that was [introduced](https://arxiv.org/abs/2507.11473) in 2025 and researched extensively in 2026\. AI safety researchers are researching the effect of RL on CoT faithfulness and developing new techniques for improving CoT faithfulness. A new sub-agenda in 2026 is latent reasoning, the ability of frontier models to reason and solve multi-step problems without producing CoT tokens. Some alternatives to CoT monitoring are [action-only](https://arxiv.org/pdf/2605.29601) black-box monitoring and [activation](https://arxiv.org/abs/2609.19101) monitoring.

### Evaluations, evaluation science

TODO

### Interpretability

TODO

## New agendas

In addition to research on existing agendas, several novel agendas were invented in 2026\.

## Next year

Looking forward, we hope that CoT monitoring continues to be a viable form of deployment-time AI monitoring though its effectiveness is at risk due to opaque reasoning in latent space and language drift from RL training.