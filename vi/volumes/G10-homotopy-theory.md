# G10 Homotopy Theory

Trang này bằng tiếng Anh: [English](../../volumes/G10-homotopy-theory.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G10

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md), [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md).

Đọc tiếp: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md), [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [X1 Higher Categories](../volumes/X1-higher-categories.md).

## Vì sao nên đọc

The homotopy groups of spheres are easy to define and hard to compute. This volume gives you the machines that compute them: fibrations, spectral sequences, cohomology operations and spectra. You will compute the first stems yourself.

**Cột mốc.** Serre's theorem: the homotopy groups of spheres are finite, except π_n(S^n) and π_{4k-1}(S^{2k}), which are a finite group plus one copy of Z.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [More Concise Algebraic Topology: Localization, Completion, and Model Categories](https://www.math.uchicago.edu/~may/MoreConcise/KateBookFinal.pdf) - J. P. May và K. Ponto, 2012, sách (miễn phí), University of Chicago Press. [doi](https://doi.org/10.7208/chicago/9780226511795.001.0001). The sequel to May's concise course, with nilpotent spaces, localization and completion of spaces at sets of primes, an introduction to model categories, and Hopf algebras.
- [A Concise Course in Algebraic Topology](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf) - J. Peter May, 1999, sách (miễn phí), University of Chicago Press. A first-year graduate course from the fundamental group through cofibrations, fibrations, higher homotopy groups, the Hurewicz theorem, K(π, n) spaces, characteristic classes, K-theory and cobordism.
- **Cohomology Operations and Applications in Homotopy Theory** - Robert E. Mosher và Martin C. Tangora, 1968, sách, Harper & Row. A graduate text on cohomology operations, the Steenrod squares and the Steenrod algebra, and their use in homotopy theory; the ISBN is the 2008 Dover reprint.

## Các chương trong kế hoạch

1 Higher homotopy groups; 2 Fibrations and the long exact sequence; 3 The Whitehead and Hurewicz theorems; 4 Eilenberg-MacLane spaces and the representability of cohomology; 5 Postnikov towers; 6 The Serre spectral sequence; 7 Steenrod squares and cohomology operations; 8 First computations of homotopy groups of spheres; 9 Simplicial sets, Kan complexes and model categories; 10 Spectra and the stable homotopy category; 11 The Adams spectral sequence.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [A Concise Course in Algebraic Topology](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf) - J. Peter May, 1999, sách (miễn phí), University of Chicago Press. A first-year graduate course from the fundamental group through cofibrations, fibrations, higher homotopy groups, the Hurewicz theorem, K(π, n) spaces, characteristic classes, K-theory and cobordism.
- [More Concise Algebraic Topology: Localization, Completion, and Model Categories](https://www.math.uchicago.edu/~may/MoreConcise/KateBookFinal.pdf) - J. P. May và K. Ponto, 2012, sách (miễn phí), University of Chicago Press. [doi](https://doi.org/10.7208/chicago/9780226511795.001.0001). The sequel to May's concise course, with nilpotent spaces, localization and completion of spaces at sets of primes, an introduction to model categories, and Hopf algebras.
- **Cohomology Operations and Applications in Homotopy Theory** - Robert E. Mosher và Martin C. Tangora, 1968, sách, Harper & Row. A graduate text on cohomology operations, the Steenrod squares and the Steenrod algebra, and their use in homotopy theory; the ISBN is the 2008 Dover reprint.

## Nguồn trong kế hoạch

Hatcher, Algebraic Topology (2002), chapter 4; May, A Concise Course in Algebraic Topology (1999); May and Ponto, More Concise Algebraic Topology (2012); Mosher and Tangora, Cohomology Operations and Applications in Homotopy Theory (1968).

## Khóa học

- [18.906 Algebraic Topology II](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/) - MIT OpenCourseWare, Haynes Miller, Spring 2020, bài giảng, bài tập (miễn phí). The second term of graduate algebraic topology, with lecture notes and problem sets on homotopy theory, obstruction theory, classifying spaces, spectral sequences, characteristic classes and Steenrod operations.
- [18.917 Topics in Algebraic Topology: The Sullivan Conjecture](https://ocw.mit.edu/courses/18-917-topics-in-algebraic-topology-the-sullivan-conjecture-fall-2007/) - MIT OpenCourseWare, Jacob Lurie, Fall 2007, bài giảng (miễn phí). Lecture notes on the tools of homotopy theory that enter the proof of the Sullivan conjecture.

### Nghiên cứu gần đây trong kế hoạch

The stable stems through dimension 90 at the prime 2, computed with the Adams spectral sequence, computer calculation and C-motivic homotopy theory (Isaksen, Wang and Xu, 2023); G34 treats them. Spectra recast as a stable ∞-category in Lurie's Higher Algebra, with its home on shelf X (X1). Simplicial sets, Kan complexes, model categories and quasi-categories in Mathlib.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/Homotopy/HomotopyGroup.lean`, `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex.lean`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/Algebra/Homology/SpectralSequence`. There is no Serre spectral sequence and no Steenrod algebra.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
