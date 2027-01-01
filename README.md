<p>
<img src="assets/amp.svg" alt="Isaac Goldin. I build AI systems and measure what works. Data Science at Rutgers–New Brunswick. Search and RAG, fine-tuning, compression, forecasting, web apps." width="100%" align="top"><a href="https://github.com/igoldin670/gitlab-handbook-rag"><img src="assets/pedal-handbook-rag.svg" alt="Handbook RAG: 74% to 87% of searches find the right text." width="33.33%" align="top"></a><a href="https://github.com/igoldin670/on-policy-distillation"><img src="assets/pedal-distillation.svg" alt="Distillation: on 64 math problems, right answers rose from 9 to 18 and cut-off answers from 0 to 21." width="33.33%" align="top"></a><a href="https://github.com/igoldin670/qwen-weight-editing"><img src="assets/pedal-weight-editing.svg" alt="Weight Editing: 1 to 10 of 16 right, with no retraining." width="33.33%" align="top"></a><a href="https://igoldin670.github.io/stockroom-stakes/"><img src="assets/pedal-stockroom-stakes.svg" alt="Stockroom Stakes: 73% to 83% of demand met, on the same budget." width="33.33%" align="top"></a><a href="https://github.com/igoldin670/neural-compression"><img src="assets/pedal-compression.svg" alt="Compression: 7.6 times smaller, 98.08% accurate, down from 98.13%." width="33.33%" align="top"></a><a href="https://github.com/sdatkinson/neural-amp-modeler/pull/719"><img src="assets/pedal-amp-modeler.svg" alt="Neural Amp Modeler: an open pull request that fills in 10 settings from one file." width="33.33%" align="top"></a>
</p>

Each knob turns from where the project started (the white notch) to what I measured. **Click a pedal to open it.**

Hi, I'm Isaac. I study Data Science at Rutgers–New Brunswick on the Computer Science track, with minors in Computer Science and Math. I like rebuilding AI ideas from scratch and testing whether they hold up.

## The pedals

**[Handbook RAG](https://github.com/igoldin670/gitlab-handbook-rag)** answers questions about GitLab's pay and benefits policies and cites its sources. I wrote the search myself on Postgres and scored every change on the same practice questions. Searching only the countries a question names took it from 23 to 27 of 31. A 4B model on my laptop then got 27 of 35 answers right, graded by a stronger model.

**[On-policy distillation](https://github.com/igoldin670/on-policy-distillation)** trains a 0.8B model on a 27B teacher's feedback. Training on worked solutions first took it from 9 to 17 right answers out of 64. Distillation made it 18, but answers that ran out of room jumped from 8 to 21, so I kept the earlier model.

**[Qwen weight editing](https://github.com/igoldin670/qwen-weight-editing)** changes 64 of 3,584 columns in each of two layers so a small model stops repeating itself. MIT's published patch took it from 1 to 10 right out of 16. My hybrid, with columns I picked from the model's activations, also got 10 but ran out of room more often.

**[Stockroom Stakes](https://github.com/igoldin670/stockroom-stakes)** is a game where you order stock for a UK gift shop, built from 1,067,371 lines of real sales data. My forecast had 17% less error than a four-week average. In the simulation, ordering from it with a safety buffer met 83% of demand, up from 73%. **[Play it in your browser](https://igoldin670.github.io/stockroom-stakes/)**

**[Neural compression](https://github.com/igoldin670/neural-compression)** shrinks trained networks with SVD and quantization layers I wrote in PyTorch. Storing weights in 4 bits made a small digit classifier 7.6 times smaller for 0.05 points of accuracy. In ResNet-20, heavy compression of many layers at once cost 1.9 to 2.8 times the sum of the separate losses.

**[Neural Amp Modeler](https://github.com/sdatkinson/neural-amp-modeler/pull/719)** is an open-source guitar amp emulator with over 3,200 stars. My open pull request lets its trainer load ten default settings from a file, which a user had asked for. It also shows a clear message when the trainer can't read the audio you picked.

## Also on the bench

- **[Lost in the Middle](https://github.com/igoldin670/lost-in-the-middle)** moves one passage around a 7,818-token prompt. On a question I picked because it had failed before, a 27B model found the answer at both ends and missed it in the middle.
- **[PrefDisco](https://github.com/igoldin670/PrefDisco)** lets a model ask one question before it explains a math problem. Across four problems, its explanations fit the user slightly better, but sound solutions dropped from four to two.
- **[Bolt Thrower LoRA](https://github.com/igoldin670/bolt-thrower-lora)** fine-tunes a small model on 54 songs by a death metal band. One pass took 55 seconds on a laptop GPU and cut prediction loss by 5.4% on an album it hadn't seen.
- **[Our little album](https://github.com/igoldin670/GFPicturebook)** is a private photo album for my home server, built with React, Django and PostgreSQL.
- **[Basement Cloud](https://github.com/igoldin670/basement-cloud)** runs Nextcloud on the same server, with encrypted nightly backups to a second drive.

**What I work with:** Python, PyTorch, Hugging Face Transformers, scikit-learn, pandas, PostgreSQL with pgvector, llama.cpp, JavaScript, TypeScript, React, Django, Docker, R and Java.

[All my repositories](https://github.com/igoldin670?tab=repositories)
