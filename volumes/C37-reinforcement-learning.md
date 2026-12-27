# C37 Reinforcement Learning

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C37

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C24 Control Theory](../volumes/C24-control-theory.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Why read it

Reinforcement learning is optimal control when the model is unknown and must be learned from interaction. This volume proves how many samples and how much regret are needed, from finite Markov decision processes to large state spaces with function approximation.

**Milestone.** Matching upper and lower bounds on regret for finite-horizon Markov decision processes (Azar, Osband and Munos 2017).

## Chapters in the plan

1 Sequential decisions; 2 Markov decision processes and the Bellman equation; 3 Value iteration and policy iteration; 4 Stochastic approximation and Q-learning; 5 Temporal difference learning with function approximation; 6 Bandits and the Lai-Robbins bound; 7 Optimism and minimax regret for MDPs; 8 Sample complexity with a generative model; 9 Policy gradient methods; 10 The linear quadratic regulator as a test case; 11 Large state spaces: linear MDPs, Bellman rank and the decision-estimation coefficient; 12 Offline learning, lower bounds and open problems.

## Sources in the plan

Sutton and Barto, *Reinforcement Learning: An Introduction* (2nd edition, 2018); Agarwal, Jiang, Kakade and Sun, *Reinforcement Learning: Theory and Algorithms* (lecture notes); Lattimore and Szepesvári, *Bandit Algorithms* (2020); Bertsekas, *Dynamic Programming and Optimal Control* (4th edition, 2017).

### Recent research in the plan

Azar, Munos and Kappen (2013) found the sample complexity with a generative model, and Agarwal, Kakade and Yang (2020) completed it. Jaksch, Ortner and Auer (2010) introduced UCRL2. Jin, Allen-Zhu, Bubeck and Jordan (2018) proved that Q-learning with exploration bonuses is efficient, and Jin, Yang, Wang and Jordan (2020) solved linear MDPs. Agarwal, Kakade, Lee and Mahajan (2021) proved global convergence of policy gradient methods. Fazel, Ge, Kakade and Mesbahi (2018) did the same for LQR. Weisz, Amortila and Szepesvári (2021) and Du, Kakade, Wang and Yang (2020) proved exponential lower bounds when only the optimal value is linear. Jin, Liu and Miryoosefi (2021) introduced Bellman eluder dimension, and Foster, Kakade, Qian and Rakhlin (2021) the decision-estimation coefficient. Bhandari, Russo and Singal (2018) gave finite-time bounds for TD learning.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
