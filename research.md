# Research & Publications

- *Inference-Time Diversity in RL-Trained Lean Theorem Provers: A Diagnostic Study.* ICML 2026 AI4Math Workshop (poster), sole author. ([arXiv](https://arxiv.org/abs/2601.16172), [pdf](https://zacburton.com/lean_diversity.pdf), [poster](https://icml.cc/virtual/2026/82534), [code](https://github.com/zacn04/icml_hints_for_provers))  
  RL-trained Lean provers mode-collapse at inference time, and a fixed schedule of tactic skeletons breaks the plateau. On miniF2F-test, doubling DeepSeek-Prover-V1.5-RL's sampling budget from k=32 to k=64 solves zero additional theorems. A fixed schedule of 15 tactic skeletons adds +12.3 ± 4.2 theorems across 3 seeds, and a controlled ablation shows the gain comes from tactic structure, not prompt diversity.
- *QEDBench: Quantifying the Alignment Gap in Automated Evaluation of University-Level Mathematical Proofs.* ICML 2026 main conference (poster), coauthor. ([paper](https://openreview.net/pdf?id=Rh7mc7FdGN), [poster](https://icml.cc/virtual/2026/poster/63067))  
  Multi-institution benchmark measuring alignment between LLM judges and human experts on university-level mathematical proofs. I was a PhD-level expert evaluator (Yale University, Fall 2025), providing gold-standard correctness judgments and error taxonomies for LLM-generated proofs in probability, algorithms, and discrete mathematics.
- *Negative Transfer is the Default: Visual Reasoning to Math on Qwen2.5-VL-7B.* Research study, 2026.  
  A pre-registered test of whether post-training on abstract visual reasoning (Raven's matrices) improves math. Eight matched-eval SFT and GRPO conditions were all negative on MATH-500 (base 66.8% → 44.0–61.6%); the damage traces to completion compression rather than format failure. Extended to from-scratch 162M pretraining, where a 1% formal-language (Dyck) warm-up cut tokens-to-threshold on compositional algebra by 12.3% against a scrambled control (3/3 seeds).
- *Poissonization-Based Collision Threshold Derivation for Random Walks on Lattices.* Preprint, 2025. ([arXiv](https://arxiv.org/abs/2505.02973))  
  An expository derivation using Poissonization and Laplace asymptotics to analyze random walks on lattices.

## Other research experience

- Undergraduate Researcher, MIT CSAIL (Nov 2024 – Aug 2025): reinforcement-learning-guided search over symbolic gadget constructions for complexity-theoretic reductions in PSPACE and NL.
- Seminar speaker, MIT 18.604 Probability on Trees and Networks (Spring 2025): Thomson's principle, effective resistance and random walk transience; isoperimetric inequalities on graphs and return probabilities.
- Research Intern, Centre for Frontier AI Research (CFAR), Singapore (Summer 2023): deep RL agents for grid-world tasks, funded by the Singapore International Pre-Graduate Award.

## Service

- Reviewer, ICML AI4Math Workshop (2025, 2026)
- Student Representative, MIT Mathematics Department Visiting Committee Panel (Spring 2025)

## Erdős number

My Erdős number is 3, via **Zachary Burton → Ji Zeng → Fan Chung → Paul Erdős**:

- Zachary Burton and Ji Zeng, *QEDBench: Quantifying the Alignment Gap in Automated Evaluation of University-Level Mathematical Proofs* ([ICML 2026, PMLR 306](https://proceedings.mlr.press/v306/gonzalez26a.html)).
- Ji Zeng and Fan Chung, *Forest formulas of discrete Green's functions* ([Journal of Graph Theory, 2023](https://arxiv.org/abs/2109.01324)).
- Fan Chung and Paul Erdős, *On unavoidable graphs* (Combinatorica, 1983).

Also 3 via János Pach (*A Purely Geometric Variant of the Gale–Berlekamp Switching Game*, EUROCOMB 2025).

---
Canonical page: https://zacburton.com/research/
