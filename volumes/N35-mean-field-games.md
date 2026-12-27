# N35 Mean Field Games

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N35

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N21 Optimal Transport](../volumes/N21-optimal-transport.md), [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md).

## Why read it

When many small players each optimize against the crowd, the Nash equilibria of the game tend to a limit described by two coupled PDE: a Hamilton-Jacobi-Bellman equation backward in time and a Fokker-Planck equation forward in time. Mean field games give this limit a theory and serve economics, crowd motion and the training of neural networks.

**Milestone.** The convergence theorem of Cardaliaguet, Delarue, Lasry and Lions (2019): under monotonicity, Nash equilibria of the N-player game converge to the mean field game, through the master equation.

## Chapters in the plan

1 Games with many players and the mean field limit; 2 The MFG system: Hamilton-Jacobi-Bellman with Fokker-Planck; 3 Existence by fixed point; 4 Uniqueness under the Lasry-Lions monotonicity condition; 5 Potential games and the variational approach; 6 The probabilistic approach: McKean-Vlasov forward-backward equations; 7 Calculus on the Wasserstein space; 8 The master equation; 9 Convergence of N-player equilibria; 10 Common noise; 11 Displacement monotonicity; 12 Numerical methods; 13 Applications in economics, crowd motion and machine learning.

## Sources in the plan

Carmona and Delarue, *Probabilistic Theory of Mean Field Games with Applications* I and II (2018); Cardaliaguet, Delarue, Lasry and Lions, *The Master Equation and the Convergence Problem in Mean Field Games* (2019); Achdou, Cardaliaguet, Delarue, Porretta and Santambrogio, *Mean Field Games* (2020).

### Recent research in the plan

Lasry and Lions (2006 to 2007) and Huang, Malhamé and Caines (2006): the founding papers. Achdou and Capuzzo-Dolcetta (2010): finite difference methods for MFG. Lacker (2016): a general characterization of the limits of N-player equilibria. Carmona and Delarue (2018): the probabilistic theory of MFG. Cardaliaguet, Delarue, Lasry and Lions (2019): the master equation and the convergence problem. Mei, Montanari and Nguyen, and Chizat and Bach (2018): the mean-field limit of two-layer neural networks. Gangbo, Mészáros, Mou and Zhang: well-posedness of the master equation under displacement monotonicity. Open: uniqueness and convergence without monotonicity.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
