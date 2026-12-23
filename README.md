<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/intro-dark.svg">
  <img src="assets/intro-light.svg" alt="Isaac Goldin. I like to find out if a paper holds up, fit big models on a small laptop, and build things I can host myself." width="100%">
</picture>

Hi, I'm Isaac. I study Data Science at Rutgers–New Brunswick, on the Computer Science track, with minors in Computer Science and Math.

Lately I've been rerunning LLM papers on my laptop to see which results hold up. I have some data science projects too, including a [music recommender](https://github.com/igoldin670/Music-Recommendation-System) and a [calorie predictor](https://github.com/igoldin670/calorie-predictor).

## Lately

### [Qwen weight editing](https://github.com/igoldin670/qwen-weight-editing)

Can a small edit to a model's weights stop it from looping on math problems, with no fine-tuning? I tested MIT's published patch on Qwen3.5-0.8B, then built a hybrid using columns I picked from Qwen's activations.

<a href="https://github.com/igoldin670/qwen-weight-editing">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/qwen-dark.svg">
  <img src="assets/qwen-light.svg" alt="Correct answers out of 16: original 1, MIT patch 10, my hybrid 10." width="100%">
</picture>
</a>

My hybrid tied MIT's patch on correct answers but stopped less reliably. An earlier edit of mine broke the repetition in all four saved replays, yet every one still ran to the token limit. Now I score repetition, stopping and correctness separately.

### [Lost in the Middle](https://github.com/igoldin670/lost-in-the-middle)

Does a model miss evidence buried in the middle of a long prompt? Simple lookups showed no drop, so I moved on to real Wikipedia passages.

<a href="https://github.com/igoldin670/lost-in-the-middle">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/middle-dark.svg">
  <img src="assets/middle-light.svg" alt="Answer passage at the start: found. In the middle: missed. At the end: found." width="100%">
</picture>
</a>

Here all three prompts are 7,818 tokens and only the answer passage moves. I picked this question because it had failed in an earlier run, so it shows one real failure and doesn't say how often that happens.

### [On-policy distillation](https://github.com/igoldin670/on-policy-distillation)

Can a 0.8B student get better at math from a 27B teacher's feedback on its own attempts?

<a href="https://github.com/igoldin670/on-policy-distillation">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/distill-dark.svg">
  <img src="assets/distill-light.svg" alt="Out of 64. Strict matches: original 9, supervised 17, distilled 18. Cut off: 0, 8, 21." width="100%">
</picture>
</a>

Distillation added one match over supervised training but cut off far more answers, so I kept the supervised model and left the test set untouched. Next I want to try adding a reward for correct answers.

### [Neural compression](https://github.com/igoldin670/neural-compression)

If I compress several layers of a network at once, do the losses add up? In ResNet-20 they compound. With every compressed layer cut to 37.5% of its rank, the total loss increase was 1.9 to 2.8 times the sum of the separate ones across five training seeds. Next I want to build a compressor that accounts for pairs of layers.

### [Stockroom Stakes](https://github.com/igoldin670/stockroom-stakes)

You run the buying desk for a gift shop, using real UK sales from the 2011 holiday season. [Play it in your browser](https://igoldin670.github.io/stockroom-stakes/).

My forecast had 17% less error than a four-week average. On the tightest budget, ordering straight from it still earned £237 less than ordering from the average. Adding a stock buffer earned the most on all three budgets.

## Away from the models

I've also been building things for my home server: a [private photo album](https://github.com/igoldin670/GFPicturebook) for two with React and Django, and a [Nextcloud setup](https://github.com/igoldin670/basement-cloud) with encrypted backups to a second drive.

[Everything else](https://github.com/igoldin670?tab=repositories)
