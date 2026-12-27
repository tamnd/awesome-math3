# D13 Posets, Lattices and Matroids

Trang này bằng tiếng Anh: [English](../../volumes/D13-posets-lattices-matroids.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D13

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D2 Tổ hợp](../volumes/D2-combinatorics.md), [D3 Lý thuyết đồ thị](../volumes/D3-graph-theory.md).

Đọc tiếp: [D20 Linear Extensions and Order Dimension](../volumes/D20-linear-extensions-and-dimension.md), [X11 Combinatorial Hodge Theory](../volumes/X11-combinatorial-hodge-theory.md).

## Vì sao nên đọc

A poset is the right setting for chains, antichains and Möbius inversion; a lattice of flats is the right setting for independence in linear algebra and graphs. This volume develops both, and it ends with a theorem that counts the regions cut out by hyperplanes using only the lattice of their intersections.

**Cột mốc.** Zaslavsky's theorem: a real hyperplane arrangement has (-1)^n chi(-1) regions and |chi(1)| bounded regions, where chi is the characteristic polynomial of its lattice of flats.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to Lattices and Order](https://doi.org/10.1017/CBO9780511809088) - B. A. Davey và H. A. Priestley, 2002, sách, Cambridge University Press. A first text on ordered sets, lattices, Boolean algebras and Priestley duality, with many exercises.

## Các chương trong kế hoạch

1 Chains and antichains: the theorems of Dilworth and Mirsky; 2 Linear extensions and the 1/3-2/3 conjecture; 3 The dimension of a poset; 4 Lattices: distributive, modular and semimodular; 5 Birkhoff's representation theorem for finite distributive lattices; 6 Möbius functions of lattices: the theorems of Weisner and Crapo; 7 Order complexes and Philip Hall's theorem; 8 Matroids: independence, rank, circuits and closure; 9 Geometric lattices and lattices of flats; 10 Minors, duality and representability; 11 The Tutte polynomial and deletion-contraction invariants; 12 Hyperplane arrangements and the characteristic polynomial; 13 Zaslavsky's theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Introduction to Lattices and Order](https://doi.org/10.1017/CBO9780511809088) - B. A. Davey và H. A. Priestley, 2002, sách, Cambridge University Press. A first text on ordered sets, lattices, Boolean algebras and Priestley duality, with many exercises.
- [An introduction to hyperplane arrangements](https://math.mit.edu/~rstan/arrangements/arr.html) - Richard P. Stanley, 2007, chương sách (miễn phí), Geometric Combinatorics, IAS/Park City Mathematics Series 13. [doi](https://doi.org/10.1090/pcms/013/08). Lecture notes on the intersection poset and characteristic polynomial of an arrangement, Zaslavsky's theorem, the finite field method and the braid arrangement and its deformations, with exercises.
- [Facing up to arrangements: face-count formulas for partitions of space by hyperplanes](https://doi.org/10.1090/memo/0154) - Thomas Zaslavsky, 1975, bài báo, Memoirs of the American Mathematical Society. The memoir that proves the milestone of the volume, which counts the regions and bounded regions of a real arrangement from its characteristic polynomial.
- [Balancing pairs and the cross product conjecture](https://doi.org/10.1007/bf01110378) - G. R. Brightwell, S. Felsner và cs., 1995, bài báo, Order. Proves that every finite poset that is not a chain has a pair of elements that each come first in a fraction of at least about 0.276 of the linear extensions.
- [Hodge theory for combinatorial geometries](https://doi.org/10.4007/annals.2018.188.2.1) - Karim Adiprasito, June Huh và cs., 2018, bài báo, Annals of Mathematics. Builds a Hodge theory for the Chow ring of a matroid and proves that the coefficients of its characteristic polynomial are log-concave, the conjecture of Heron, Rota and Welsh.
- [Rota's basis conjecture holds asymptotically](https://arxiv.org/abs/2008.06045) - Alexey Pokrovskiy, 2020, bản thảo (miễn phí). Proves that for n bases of a rank n matroid, one can find n minus o(n) disjoint transversal bases, an asymptotic form of Rota's basis conjecture.

## Nguồn trong kế hoạch

Stanley, Enumerative Combinatorics, Volume 1, chapter 3 (2nd ed., 2012); Davey and Priestley, Introduction to Lattices and Order (2nd ed., 2002); Oxley, Matroid Theory (2nd ed., 2011); Stanley, An introduction to hyperplane arrangements (2007).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Rota's basis conjecture holds asymptotically](https://arxiv.org/abs/2008.06045) - Alexey Pokrovskiy, 2020, bản thảo (miễn phí). Proves that for n bases of a rank n matroid, one can find n minus o(n) disjoint transversal bases, an asymptotic form of Rota's basis conjecture.

### Nghiên cứu gần đây trong kế hoạch

Adiprasito, Huh and Katz (2018) proved the log-concavity of the coefficients of the characteristic polynomial of every matroid (X11 Combinatorial Hodge Theory). Geelen, Gerards and Whittle announced (2013) a proof of Rota's conjecture that matroids representable over a fixed finite field have finitely many excluded minors; the write-up is in progress. Pokrovskiy (2020) proved an asymptotic form of Rota's basis conjecture. The 1/3-2/3 conjecture on linear extensions is open, and the best constant is that of Brightwell, Felsner and Trotter (1995).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Order` (`Lattice.lean`, `ModularLattice.lean`, `Birkhoff.lean`, `Atoms`, `Grade.lean`, `Extension/Linear.lean`, `Antichain.lean`), `Mathlib/Combinatorics/Matroid` (`Rank`, `Minor`, `Dual.lean`, `Closure.lean`, `Circuit.lean`), `Mathlib/Combinatorics/Enumerative/IncidenceAlgebra.lean`; Dilworth's theorem, the Tutte polynomial and arrangements have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
