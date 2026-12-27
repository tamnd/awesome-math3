# P10 Percolation and Lattice Models

Trang này bằng tiếng Anh: [English](../../volumes/P10-percolation-and-lattice-models.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P10

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md), [N5 Giải tích phức](../volumes/N5-complex-analysis.md).

Đọc tiếp: [P12 Schramm-Loewner Evolution and Liouville Quantum Gravity](../volumes/P12-sle-and-lqg.md).

## Vì sao nên đọc

Percolation and the Ising model are the simplest models of a phase transition: a small change in one parameter changes the global behaviour of the system. This volume proves where the transitions are and how sharp they are, and ends with the theorem that critical planar percolation is conformally invariant.

**Cột mốc.** Smirnov's theorem (2001): crossing probabilities of critical site percolation on the triangular lattice converge to Cardy's formula, and the scaling limit is conformally invariant.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction](https://doi.org/10.1017/9781316882603) - Sacha Friedli và Yvan Velenik, 2017, sách, Cambridge University Press. A text that builds Gibbs measures, phase transitions and the Peierls argument from the Ising model upward, with full proofs, exercises and chapters on the Gaussian free field and cluster expansions.
- [Percolation](https://doi.org/10.1017/cbo9781139167383) - Béla Bollobás và Oliver Riordan, 2006, sách, Cambridge University Press. A short graduate text that proves the Harris and Kesten theorem for bond percolation in the plane, with sharp threshold methods, the Russo and Seymour and Welsh lemma and the conformal invariance of crossing probabilities.
- [Percolation](https://doi.org/10.1007/978-3-662-03981-6) - Geoffrey Grimmett, 1999, sách, Springer. A book on bond percolation on the lattice, with the critical probability, the subcritical and supercritical phases, the uniqueness of the infinite cluster and the open problems at criticality.

## Các chương trong kế hoạch

1 Bond percolation and the phase transition; 2 Correlation inequalities and the BK inequality; 3 Russo's formula and sharp thresholds; 4 The Harris-Kesten theorem: p_c = 1/2 on Z^2; 5 Sharpness of the phase transition; 6 Uniqueness of the infinite cluster; 7 The Ising model and Peierls's argument; 8 The random cluster model; 9 Parafermionic observables and the connective constant of the hexagonal lattice; 10 Uniform spanning trees and Wilson's algorithm; 11 Cardy's formula and conformal invariance.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Percolation](https://doi.org/10.1007/978-3-662-03981-6) - Geoffrey Grimmett, 1999, sách, Springer. A book on bond percolation on the lattice, with the critical probability, the subcritical and supercritical phases, the uniqueness of the infinite cluster and the open problems at criticality.
- [Percolation](https://doi.org/10.1017/cbo9781139167383) - Béla Bollobás và Oliver Riordan, 2006, sách, Cambridge University Press. A short graduate text that proves the Harris and Kesten theorem for bond percolation in the plane, with sharp threshold methods, the Russo and Seymour and Welsh lemma and the conformal invariance of crossing probabilities.
- [Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction](https://doi.org/10.1017/9781316882603) - Sacha Friedli và Yvan Velenik, 2017, sách, Cambridge University Press. A text that builds Gibbs measures, phase transitions and the Peierls argument from the Ising model upward, with full proofs, exercises and chapters on the Gaussian free field and cluster expansions.

## Nguồn trong kế hoạch

Grimmett, Percolation (2nd ed., 1999); Bollobás and Riordan, Percolation (2006); Friedli and Velenik, Statistical Mechanics of Lattice Systems (2017).

### Nghiên cứu gần đây trong kế hoạch

Duminil-Copin and Smirnov (2012) proved that the connective constant of the hexagonal lattice is sqrt(2 + sqrt 2). Duminil-Copin and Tassion (2016) gave a short proof of sharpness, and Duminil-Copin, Raoufi and Tassion (2019) proved sharpness for random cluster and Potts models with the OSSS inequality. Aizenman, Duminil-Copin and Sidoravicius (2015) proved that the 3D Ising phase transition is continuous, and Aizenman and Duminil-Copin (2021) proved marginal triviality of the 4D Ising and phi^4 models. Duminil-Copin, Kozlowski, Krachun, Manolescu and Oulamara (2020) proved rotational invariance of critical planar random cluster models. Duminil-Copin, Goswami, Raoufi, Severo and Yadin (2020) proved p_c < 1 on transitive graphs of superlinear growth, and Easo and Hutchcroft (2023) proved Schramm's locality conjecture. Duminil-Copin received the Fields Medal in 2022. As of December 2026 no refereed proof is known that the phase transition of 3D percolation is continuous; a preprint of OpenAI of September 2026 claims one on the cubic lattice.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
