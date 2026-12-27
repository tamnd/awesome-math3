# C29 Theory of Deep Learning

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C29

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Why read it

Deep networks work far better than classical theory predicts, and theory has explained only part of why. This volume states what is proved about approximation, optimization and generalization of deep networks and transformers, and it separates proved results from open questions.

**Milestone.** The neural tangent kernel theorem: in the infinite-width limit, gradient descent on a network follows kernel regression with a fixed kernel, and wide networks converge linearly to zero training loss.

## Chapters in the plan

1 What a theory must explain; 2 Universal approximation; 3 Approximation rates and the role of depth; 4 Depth separation; 5 The geometry of the loss surface; 6 The neural tangent kernel and lazy training; 7 Mean-field limits of two-layer networks; 8 Implicit bias of gradient descent; 9 Generalization bounds for networks; 10 Double descent and benign overfitting; 11 Transformers: expressivity and in-context learning; 12 What is not known.

## Sources in the plan

Berner, Grohs, Kutyniok and Petersen, "The modern mathematics of deep learning" (2022); Bartlett, Montanari and Rakhlin, "Deep learning: a statistical viewpoint" (*Acta Numerica*, 2021); Roberts, Yaida and Hanin, *The Principles of Deep Learning Theory* (2022); Telgarsky, *Deep Learning Theory* (lecture notes).

### Recent research in the plan

Telgarsky (2016) and Eldan and Shamir (2016) proved that depth gives exponential gains for some functions. Yarotsky (2017) gave sharp rates for ReLU networks in Sobolev spaces. Jacot, Gabriel and Hongler (2018) found the neural tangent kernel, and Du et al. and Allen-Zhu, Li and Song (2019) proved global convergence for wide networks. Chizat, Oyallon and Bach (2019) analysed lazy training. Soudry et al. (2018) proved that gradient descent on separable data converges to the max-margin solution. Bartlett, Foster and Telgarsky (2017) gave margin bounds by spectral norms. Mei and Montanari (2022) computed the double descent curve for random features. Pérez, Barceló and Marinković (2021) proved transformers Turing complete with unbounded precision, Hahn (2020) proved limits for fixed-precision attention, and later work placed bounded-precision transformers in TC^0. Several groups proved that linear attention can implement gradient descent in context. The edge of stability and scaling laws have no full theory.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/SetFamily/Shatter.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
