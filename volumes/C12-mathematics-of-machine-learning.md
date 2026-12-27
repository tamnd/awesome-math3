# C12 Mathematics of Machine Learning

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C12

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md), [C5 Data Analysis](../volumes/C5-data-analysis.md).

Read next: [C28 Scientific Machine Learning](../volumes/C28-scientific-machine-learning.md), [C29 Theory of Deep Learning](../volumes/C29-theory-of-deep-learning.md), [C37 Reinforcement Learning](../volumes/C37-reinforcement-learning.md), [X13 Mathematics and Machine Learning](../volumes/X13-mathematics-and-machine-learning.md).

## Why read it

A learning algorithm sees a finite sample and must predict well on new data. This volume gives the theory that says when this is possible and with how many samples, and it treats the optimization and approximation questions behind modern learning.

**Milestone.** The fundamental theorem of PAC learning: a class is learnable if and only if its VC dimension is finite, with sample complexity of order (d + log(1/δ))/ε^2 in the agnostic case, and its extension by Rademacher complexity.

## Chapters in the plan

1 The learning problem; 2 PAC learning and finite classes; 3 Uniform convergence and VC dimension; 4 Rademacher complexity; 5 Margins and support vector machines; 6 Kernel methods and reproducing kernel Hilbert spaces; 7 Stability and regularization; 8 Online learning and Littlestone dimension; 9 Boosting; 10 Approximation by neural networks; 11 Optimization for learning; 12 Generative models.

## Sources in the plan

Shalev-Shwartz and Ben-David, *Understanding Machine Learning* (2014); Mohri, Rostamizadeh and Talwalkar, *Foundations of Machine Learning* (2nd edition, 2018); Bach, *Learning Theory from First Principles* (2024).

### Recent research in the plan

Jacot, Gabriel and Hongler (2018) found the neural tangent kernel. Zhang, Bengio, Hardt, Recht and Vinyals (2017) showed that networks fit random labels. Belkin, Hsu, Ma and Mandal (2019) described double descent, and Bartlett, Long, Lugosi and Tsigler (2020) proved benign overfitting in linear regression. Mei, Montanari and Nguyen (2018) and Chizat and Bach (2018) gave the mean-field limit of two-layer networks. Alon, Bun, Livni, Malliaris and Moran (2022) proved that private learnability is equivalent to finite Littlestone dimension. Ben-David, Hrubeš, Moran, Shpilka and Yehudayoff (2019) found a learning problem whose learnability is independent of ZFC. Brukhim, Carmon, Dinur, Moran and Yehudayoff (2022) characterized multiclass learnability by the DS dimension. Chen, Chewi, Li, Li, Salim and Zhang (2023) proved that diffusion models sample well when the score is learned well.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/SetFamily/Shatter.lean` (VC dimension and the Sauer-Shelah lemma), `Mathlib/Probability/Moments/SubGaussian.lean`; little support for learning theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
