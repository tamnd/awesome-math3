# P12 Schramm-Loewner Evolution and Liouville Quantum Gravity

Trang này bằng tiếng Anh: [English](../../volumes/P12-sle-and-lqg.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P12

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P6 Giải tích ngẫu nhiên](../volumes/P6-stochastic-calculus.md), [P10 Percolation and Lattice Models](../volumes/P10-percolation-and-lattice-models.md).

## Vì sao nên đọc

The scaling limits of critical planar models are random curves and random surfaces with conformal symmetry. Schramm-Loewner evolution describes the curves, and Liouville quantum gravity describes the surfaces. This volume builds both and shows that one random surface, the Brownian map, comes out of two different constructions.

**Cột mốc.** The equivalence of Liouville quantum gravity with gamma = sqrt(8/3) and the Brownian map (Miller and Sheffield, 2020 and 2021), with the LQG metric of Gwynne and Miller for all gamma in (0, 2).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Gaussian Free Field and Liouville Quantum Gravity](https://arxiv.org/abs/2404.16642) - Nathanaël Berestycki và Ellen Powell, 2025, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781009405492). A graduate text, with a free preprint, that builds the Gaussian free field, Gaussian multiplicative chaos and the Liouville measure, and then explains the KPZ relation, quantum surfaces and the link to SLE.
- [Conformally Invariant Processes in the Plane](https://doi.org/10.1090/surv/114) - Gregory F. Lawler, 2005, sách, American Mathematical Society. A graduate text that builds the Schramm Loewner evolution from Loewner chains and complex Brownian motion, and proves its locality and restriction properties and the link to intersection exponents.

## Các chương trong kế hoạch

1 Conformal maps and the Loewner equation; 2 SLE_kappa: definition and phases; 3 Locality and restriction; 4 SLE_6 and the interfaces of percolation; 5 Loop-erased random walk, uniform spanning trees and SLE_2 and SLE_8; 6 The Gaussian free field; 7 Level lines of the free field and imaginary geometry; 8 Liouville quantum gravity measures; 9 Random planar maps and the Brownian map; 10 Mating of trees; 11 The LQG metric; 12 LQG with gamma = sqrt(8/3) is the Brownian map.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Gaussian Free Field and Liouville Quantum Gravity](https://arxiv.org/abs/2404.16642) - Nathanaël Berestycki và Ellen Powell, 2025, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781009405492). A graduate text, with a free preprint, that builds the Gaussian free field, Gaussian multiplicative chaos and the Liouville measure, and then explains the KPZ relation, quantum surfaces and the link to SLE.
- [Conformally Invariant Processes in the Plane](https://doi.org/10.1090/surv/114) - Gregory F. Lawler, 2005, sách, American Mathematical Society. A graduate text that builds the Schramm Loewner evolution from Loewner chains and complex Brownian motion, and proves its locality and restriction properties and the link to intersection exponents.
- [Scaling limits of random trees and planar maps](https://arxiv.org/abs/1101.4856) - Jean-François Le Gall và Grégory Miermont, 2012, chương sách (miễn phí). Lecture notes that go from discrete trees and the Brownian continuum random tree to the bijections for planar quadrangulations and the proof that random planar maps converge to the Brownian map.

## Nguồn trong kế hoạch

Lawler, Conformally Invariant Processes in the Plane (2005); Berestycki and Powell, Gaussian Free Field and Liouville Quantum Gravity (2025); Le Gall and Miermont, Scaling limits of random trees and planar maps (Clay Math. Proc., 2012).

### Nghiên cứu gần đây trong kế hoạch

Le Gall (2013) and Miermont (2013) proved that random quadrangulations converge to the Brownian map. Duplantier, Miller and Sheffield (2021) built the mating of trees bijection. Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula for Liouville conformal field theory, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. Ding, Dubédat, Dunlap and Falconet (2020) proved tightness of Liouville first passage percolation, and Gwynne and Miller (2021) proved existence and uniqueness of the LQG metric. As of December 2026 no refereed proof is known that most natural random planar map models converge to LQG under conformal embedding. Preprints of OpenAI of September 2026 claim it for critical Fortuin-Kasteleyn maps with q at most 4.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
