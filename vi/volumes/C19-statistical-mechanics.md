# C19 Statistical Mechanics

Trang này bằng tiếng Anh: [English](../../volumes/C19-statistical-mechanics.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C19

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md), [C14 Quantum Mechanics](../volumes/C14-quantum-mechanics.md).

Đọc tiếp: [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [C39 Quantum Many-Body Systems](../volumes/C39-quantum-many-body-systems.md).

## Vì sao nên đọc

Statistical mechanics explains how phase transitions arise from many simple interactions. This volume builds Gibbs measures on lattices, proves that the Ising model has a phase transition, and states the quantum side through KMS states and the free Bose gas.

**Cột mốc.** The Peierls argument for the phase transition of the Ising model in two dimensions, and the exact critical point of the random-cluster model on ℤ^2 by self-duality (Beffara and Duminil-Copin 2012).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction](https://doi.org/10.1017/9781316882603) - Sacha Friedli và Yvan Velenik, 2017, sách, Cambridge University Press. A text that builds Gibbs measures, phase transitions and the Peierls argument from the Ising model upward, with full proofs, exercises and chapters on the Gaussian free field and cluster expansions.
- [Statistical Mechanics: Rigorous Results](https://doi.org/10.1142/4090) - David Ruelle, 1999, sách, World Scientific and Imperial College Press. A monograph on the thermodynamic limit, ensembles, Gibbs states and the C*-algebra approach to quantum lattice systems.

## Các chương trong kế hoạch

1 Ensembles and entropy; 2 The thermodynamic limit; 3 Gibbs measures and the DLR equations; 4 The Ising model and the Peierls argument; 5 Correlation inequalities: GKS, FKG and Lee-Yang; 6 Mean field theory and the Curie-Weiss model; 7 The random-cluster representation; 8 Uniqueness: Dobrushin's condition; 9 Continuous symmetry and the Mermin-Wagner theorem; 10 The renormalization group in outline; 11 Quantum statistical mechanics: KMS states and Bose-Einstein condensation of the free gas; 12 Glauber dynamics and mixing.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Statistical Mechanics: Rigorous Results](https://doi.org/10.1142/4090) - David Ruelle, 1999, sách, World Scientific and Imperial College Press. A monograph on the thermodynamic limit, ensembles, Gibbs states and the C*-algebra approach to quantum lattice systems.
- [Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction](https://doi.org/10.1017/9781316882603) - Sacha Friedli và Yvan Velenik, 2017, sách, Cambridge University Press. A text that builds Gibbs measures, phase transitions and the Peierls argument from the Ising model upward, with full proofs, exercises and chapters on the Gaussian free field and cluster expansions.
- [Conformal invariance in random cluster models. I. Holomorphic fermions in the Ising model](https://doi.org/10.4007/annals.2010.172.1435) - Stanislav Smirnov, 2010, bài báo (miễn phí), Annals of Mathematics. The paper that proves conformal invariance of the critical planar Ising model through a discrete holomorphic observable, the fermionic observable.
- [The self-dual point of the two-dimensional random-cluster model is critical for q ≥ 1](https://doi.org/10.1007/s00440-011-0353-8) - Vincent Beffara và Hugo Duminil-Copin, 2012, bài báo (miễn phí), Probability Theory and Related Fields. The paper that proves the critical point of the random-cluster model on ℤ^2 is the self-dual point for every q ≥ 1, which gives the critical temperature of the Potts models.
- [Continuity of the Phase Transition for Planar Random-Cluster and Potts Models with 1 ≤ q ≤ 4](https://doi.org/10.1007/s00220-016-2759-8) - Hugo Duminil-Copin, Vladas Sidoravicius và cs., 2017, bài báo (miễn phí), Communications in Mathematical Physics. The paper that proves the phase transition of the planar random-cluster model is continuous for q between 1 and 4, with crossing estimates at criticality.
- [Lectures on the Ising and Potts Models on the Hypercubic Lattice](https://doi.org/10.1007/978-3-030-32011-9_2) - Hugo Duminil-Copin, 2019, chương sách (miễn phí), Random Graphs, Phase Transitions, and the Gaussian Free Field. Free lecture notes from the PIMS summer school 2017 on the Ising and Potts models, with proofs of the main theorems on their phase transitions and 61 exercises.

## Nguồn trong kế hoạch

Friedli and Velenik, *Statistical Mechanics of Lattice Systems* (2017); Ruelle, *Statistical Mechanics: Rigorous Results* (1969); Duminil-Copin, *Lectures on the Ising and Potts Models on the Hypercubic Lattice* (2019).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Hugo Duminil-Copin** - Các tập: [C19](../volumes/C19-statistical-mechanics.md). Số công trình được trích dẫn: 3.

### Nghiên cứu gần đây trong kế hoạch

Duminil-Copin received the Fields Medal in 2022 for work on phase transitions. Duminil-Copin, Sidoravicius and Tassion (2017) proved that the random-cluster phase transition on ℤ^2 is continuous for q in [1, 4]. Aizenman and Duminil-Copin (2021) proved that the Ising and φ^4 scaling limits are Gaussian in four dimensions. Smirnov (2010) and Chelkak and Smirnov (2012) proved conformal invariance of the critical Ising model. Duminil-Copin, Raoufi and Tassion (2019) proved sharpness of the phase transition by randomized algorithms.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Kernel`; little support (no Gibbs measures or Ising model).

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
