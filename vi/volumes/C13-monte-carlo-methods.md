# C13 Monte Carlo Methods

Trang này bằng tiếng Anh: [English](../../volumes/C13-monte-carlo-methods.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C13

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md), [C1 Giải tích số](../volumes/C1-numerical-analysis.md).

Đọc tiếp: [C27 Uncertainty Quantification](../volumes/C27-uncertainty-quantification.md).

## Vì sao nên đọc

Integrals in high dimension and samples from complex distributions are computed with randomness. This volume teaches Monte Carlo and Markov chain Monte Carlo methods and the probability that proves how fast they converge.

**Cột mốc.** Geometric ergodicity of the Metropolis-Hastings chain under a drift and a minorization condition, and the central limit theorem for Markov chain averages.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Log-Concave Sampling](https://chewisinho.github.io/main.pdf) - Sinho Chewi, 2026, sách (miễn phí). A free book draft on the complexity of sampling from log-concave distributions, with non-asymptotic bounds for Langevin and other Markov chain Monte Carlo methods.

## Các chương trong kế hoạch

1 Monte Carlo integration and the central limit theorem; 2 Generating random variables; 3 Variance reduction; 4 Importance sampling; 5 Quasi-Monte Carlo and discrepancy; 6 Markov chains on general state spaces; 7 Metropolis-Hastings and Gibbs sampling; 8 Convergence: drift, minorization and coupling; 9 Langevin and Hamiltonian Monte Carlo; 10 Sequential Monte Carlo; 11 Multilevel Monte Carlo.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Log-Concave Sampling](https://chewisinho.github.io/main.pdf) - Sinho Chewi, 2026, sách (miễn phí). A free book draft on the complexity of sampling from log-concave distributions, with non-asymptotic bounds for Langevin and other Markov chain Monte Carlo methods.
- [The No-U-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian Monte Carlo](https://jmlr.org/papers/v15/hoffman14a.html) - Matthew D. Hoffman và Andrew Gelman, 2014, bài báo (miễn phí), Journal of Machine Learning Research. The paper that introduces the no-U-turn sampler, a Hamiltonian Monte Carlo method that chooses its path length by itself.
- [Theoretical guarantees for approximate sampling from smooth and log-concave densities](https://doi.org/10.1111/rssb.12183) - Arnak S. Dalalyan, 2017, bài báo (miễn phí), Journal of the Royal Statistical Society Series B: Statistical Methodology. The paper that gives non-asymptotic bounds in total variation for the unadjusted Langevin algorithm on smooth strongly log-concave targets, with explicit dependence on the dimension.
- [Nonasymptotic convergence analysis for the unadjusted Langevin algorithm](https://doi.org/10.1214/16-AAP1238) - Alain Durmus và Éric Moulines, 2017, bài báo (miễn phí), The Annals of Applied Probability. The paper that bounds the distance between the unadjusted Langevin algorithm and its target in total variation, for constant and decreasing step sizes.
- [The Zig-Zag process and super-efficient sampling for Bayesian analysis of big data](https://doi.org/10.1214/18-AOS1715) - Joris Bierkens, Paul Fearnhead và cs., 2019, bài báo (miễn phí), The Annals of Statistics. The paper that introduces the zig-zag sampler, a non-reversible piecewise deterministic Markov process, and shows that subsampling makes its cost per sample independent of the data size.
- [Rapid Convergence of the Unadjusted Langevin Algorithm: Isoperimetry Suffices](https://arxiv.org/abs/1903.08568) - Santosh S. Vempala và Andre Wibisono, 2019, bản thảo (miễn phí). The paper that proves convergence of the unadjusted Langevin algorithm in KL and Rényi divergence under a log-Sobolev inequality, without log-concavity of the target.

## Nguồn trong kế hoạch

Robert and Casella, *Monte Carlo Statistical Methods* (2nd edition, 2004); Owen, *Monte Carlo Theory, Methods and Examples* (2013); Levin and Peres, *Markov Chains and Mixing Times* (2nd edition, 2017); Chewi, *Log-Concave Sampling* (draft).

### Nghiên cứu gần đây trong kế hoạch

Dalalyan (2017), Durmus and Moulines (2017) and Vempala and Wibisono (2019) gave non-asymptotic bounds for Langevin sampling. Hoffman and Gelman (2014) introduced the no-U-turn sampler. Bierkens, Fearnhead and Roberts (2019) introduced the zig-zag sampler, and Bouchard-Côté, Vollmer and Doucet (2018) the bouncy particle sampler. Kuo, Schwab and Sloan (2012) proved dimension-free rates for quasi-Monte Carlo on PDEs with random coefficients. The proximal sampler of Lee, Shen and Tian (2021) gave sharp rates for log-concave sampling.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/StrongLaw.lean`, `Mathlib/Probability/CentralLimitTheorem.lean`, `Mathlib/Probability/Kernel` (`Invariance.lean`, `Irreducible.lean`), `Mathlib/Probability/Martingale`; no MCMC convergence theory.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
