# P17 Bayesian Nonparametrics

Trang này bằng tiếng Anh: [English](../../volumes/P17-bayesian-nonparametrics.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P17

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md), [P7 Thống kê toán học](../volumes/P7-mathematical-statistics.md).

## Vì sao nên đọc

A Bayesian with an infinite-dimensional model puts a prior on functions or on distributions. This volume builds such priors (Dirichlet and Gaussian processes) and asks the frequentist question: does the posterior concentrate on the truth, how fast, and can its credible sets be trusted as confidence sets?

**Cột mốc.** Posterior contraction rates (Ghosal, Ghosh and van der Vaart, 2000) and the frequentist coverage of adaptive credible sets under self-similarity (Szabó, van der Vaart and van Zanten, 2015).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Bayesian Non-linear Statistical Inverse Problems](https://doi.org/10.4171/zlam/30) - Richard Nickl, 2023, sách, EMS Press. Lecture notes on Gaussian process priors for inverse problems with partial differential equations, with posterior consistency, contraction rates and Bernstein-von Mises results.
- [Fundamentals of Nonparametric Bayesian Inference](https://doi.org/10.1017/9781139029834) - Subhashis Ghosal và Aad van der Vaart, 2017, sách, Cambridge University Press. A graduate text on Dirichlet processes, Gaussian process priors, posterior consistency and contraction rates, adaptation and Bernstein-von Mises theorems.
- [Mathematical Foundations of Infinite-Dimensional Statistical Models](https://doi.org/10.1017/CBO9781107337862) - Evarist Giné và Richard Nickl, 2015, sách, Cambridge University Press. Gives the empirical process, Gaussian process and function space tools for nonparametric statistics, then uses them for minimax rates, adaptation and confidence sets.

## Các chương trong kế hoạch

1 Priors on function spaces; 2 The Dirichlet process; 3 Stick breaking and the Chinese restaurant process; 4 Mixture models and clustering; 5 Gaussian process priors; 6 Posterior consistency: the theorems of Doob and Schwartz; 7 Inconsistency: the examples of Diaconis and Freedman; 8 Contraction rates; 9 Adaptation; 10 Nonparametric Bernstein-von Mises theorems; 11 Bayesian inverse problems; 12 Credible sets as confidence sets.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Mathematical Foundations of Infinite-Dimensional Statistical Models](https://doi.org/10.1017/CBO9781107337862) - Evarist Giné và Richard Nickl, 2015, sách, Cambridge University Press. Gives the empirical process, Gaussian process and function space tools for nonparametric statistics, then uses them for minimax rates, adaptation and confidence sets.
- [Fundamentals of Nonparametric Bayesian Inference](https://doi.org/10.1017/9781139029834) - Subhashis Ghosal và Aad van der Vaart, 2017, sách, Cambridge University Press. A graduate text on Dirichlet processes, Gaussian process priors, posterior consistency and contraction rates, adaptation and Bernstein-von Mises theorems.
- [Bayesian Non-linear Statistical Inverse Problems](https://doi.org/10.4171/zlam/30) - Richard Nickl, 2023, sách, EMS Press. Lecture notes on Gaussian process priors for inverse problems with partial differential equations, with posterior consistency, contraction rates and Bernstein-von Mises results.
- [Rates of contraction of posterior distributions based on Gaussian process priors](https://doi.org/10.1214/009053607000000613) - A. W. van der Vaart và J. H. van Zanten, 2008, bài báo (miễn phí), The Annals of Statistics. Links posterior contraction rates for Gaussian process priors to the small ball probability and the reproducing kernel Hilbert space of the prior.

## Nguồn trong kế hoạch

Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference (2017); Giné and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models (2016); Nickl, Bayesian Non-linear Statistical Inverse Problems (2023).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Richard Nickl** - Các tập: [P17](../volumes/P17-bayesian-nonparametrics.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

van der Vaart and van Zanten (2008) found contraction rates of Gaussian process priors through their reproducing kernel Hilbert spaces. Castillo and Nickl (2013, 2014) proved nonparametric Bernstein-von Mises theorems in weak topologies. Szabó, van der Vaart and van Zanten (2015) proved coverage of adaptive credible sets under self-similarity. Stuart (2010) set Bayesian inverse problems on function space, and Nickl (2023) proved frequentist guarantees for nonlinear inverse problems with PDE constraints. Guarantees for variational approximations of the posterior are an active field.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
