# N35 Mean Field Games

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N35-mean-field-games.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N35

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N21 Optimal Transport](../volumes/N21-optimal-transport.md), [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md).

## Why read it

When many small players each optimize against the crowd, the Nash equilibria of the game tend to a limit described by two coupled PDE: a Hamilton-Jacobi-Bellman equation backward in time and a Fokker-Planck equation forward in time. Mean field games give this limit a theory and serve economics, crowd motion and the training of neural networks.

**Milestone.** The convergence theorem of Cardaliaguet, Delarue, Lasry and Lions (2019): under monotonicity, Nash equilibria of the N-player game converge to the mean field game, through the master equation.

## Start here

The books that most chapters of this volume cite.

- [Mean Field Games](https://doi.org/10.1007/978-3-030-59837-2) - Yves Achdou, Pierre Cardaliaguet and others, 2020, book, Springer. Lecture notes from a summer school that cover the PDE system, the probabilistic view, the master equation, numerical methods and the link with optimal transport.
- [The Master Equation and the Convergence Problem in Mean Field Games](https://doi.org/10.23943/princeton/9780691190716.001.0001) - Pierre Cardaliaguet, François Delarue and others, 2019, book, Princeton University Press. Proves that the master equation, an equation on the space of probability measures, has a classical solution under a monotonicity condition, and uses it to prove that the Nash equilibria of games with N players converge to the mean field game as N grows.
- [Probabilistic Theory of Mean Field Games with Applications I](https://doi.org/10.1007/978-3-319-58920-6) - René Carmona and François Delarue, 2018, book, Springer. The first volume treats mean field games and the control of McKean-Vlasov dynamics with forward-backward stochastic differential equations, and gives applications in economics and finance.
- [Probabilistic Theory of Mean Field Games with Applications II](https://doi.org/10.1007/978-3-319-56436-4) - René Carmona and François Delarue, 2018, book, Springer. The second volume adds common noise, the master equation and the convergence of games with many players to the mean field limit.

## Chapters in the plan

1 Games with many players and the mean field limit; 2 The MFG system: Hamilton-Jacobi-Bellman with Fokker-Planck; 3 Existence by fixed point; 4 Uniqueness under the Lasry-Lions monotonicity condition; 5 Potential games and the variational approach; 6 The probabilistic approach: McKean-Vlasov forward-backward equations; 7 Calculus on the Wasserstein space; 8 The master equation; 9 Convergence of N-player equilibria; 10 Common noise; 11 Displacement monotonicity; 12 Numerical methods; 13 Applications in economics, crowd motion and machine learning.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Probabilistic Theory of Mean Field Games with Applications I](https://doi.org/10.1007/978-3-319-58920-6) - René Carmona and François Delarue, 2018, book, Springer. The first volume treats mean field games and the control of McKean-Vlasov dynamics with forward-backward stochastic differential equations, and gives applications in economics and finance.
- [Probabilistic Theory of Mean Field Games with Applications II](https://doi.org/10.1007/978-3-319-56436-4) - René Carmona and François Delarue, 2018, book, Springer. The second volume adds common noise, the master equation and the convergence of games with many players to the mean field limit.
- [The Master Equation and the Convergence Problem in Mean Field Games](https://doi.org/10.23943/princeton/9780691190716.001.0001) - Pierre Cardaliaguet, François Delarue and others, 2019, book, Princeton University Press. Proves that the master equation, an equation on the space of probability measures, has a classical solution under a monotonicity condition, and uses it to prove that the Nash equilibria of games with N players converge to the mean field game as N grows.
- [Mean Field Games](https://doi.org/10.1007/978-3-030-59837-2) - Yves Achdou, Pierre Cardaliaguet and others, 2020, book, Springer. Lecture notes from a summer school that cover the PDE system, the probabilistic view, the master equation, numerical methods and the link with optimal transport.
- [Mean field games](https://doi.org/10.1007/s11537-007-0657-8) - Jean-Michel Lasry and Pierre-Louis Lions, 2007, article, Japanese Journal of Mathematics. Introduces mean field games as the limit of games with many identical players. The equilibrium couples a backward equation of Hamilton, Jacobi and Bellman for the value of a player to a forward equation of Fokker and Planck for the law of the players, and is unique under a monotonicity condition.

## Sources in the plan

Carmona and Delarue, *Probabilistic Theory of Mean Field Games with Applications* I and II (2018); Cardaliaguet, Delarue, Lasry and Lions, *The Master Equation and the Convergence Problem in Mean Field Games* (2019); Achdou, Cardaliaguet, Delarue, Porretta and Santambrogio, *Mean Field Games* (2020).

## People

The people whose works this volume cites most, and the people chosen for it.

- **François Delarue** - Volumes: [N35](../volumes/N35-mean-field-games.md), [P6](../volumes/P6-stochastic-calculus.md). Cited works: 5.
- **Jean-Michel Lasry** - Volumes: [N35](../volumes/N35-mean-field-games.md), [P6](../volumes/P6-stochastic-calculus.md). Cited works: 2.
- **Pierre Cardaliaguet** - Volumes: [N35](../volumes/N35-mean-field-games.md), [P6](../volumes/P6-stochastic-calculus.md). Cited works: 2.
- **Pierre-Louis Lions** - Volumes: [N9](../volumes/N9-partial-differential-equations.md), [N13](../volumes/N13-harmonic-analysis.md), [N35](../volumes/N35-mean-field-games.md), [P6](../volumes/P6-stochastic-calculus.md), [P8](../volumes/P8-high-dimensional-probability.md), [C4](../volumes/C4-optimization.md), [C17](../volumes/C17-convex-analysis.md). Cited works: 7.
- **René Carmona** - Volumes: [N35](../volumes/N35-mean-field-games.md). Cited works: 2.

## Recent research in the plan

Lasry and Lions (2006 to 2007) and Huang, Malhamé and Caines (2006): the founding papers. Achdou and Capuzzo-Dolcetta (2010): finite difference methods for MFG. Lacker (2016): a general characterization of the limits of N-player equilibria. Carmona and Delarue (2018): the probabilistic theory of MFG. Cardaliaguet, Delarue, Lasry and Lions (2019): the master equation and the convergence problem. Mei, Montanari and Nguyen, and Chizat and Bach (2018): the mean-field limit of two-layer neural networks. Gangbo, Mészáros, Mou and Zhang: well-posedness of the master equation under displacement monotonicity. Open: uniqueness and convergence without monotonicity.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
