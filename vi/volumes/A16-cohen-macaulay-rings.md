# A16 Cohen-Macaulay Rings

Trang này bằng tiếng Anh: [English](../../volumes/A16-cohen-macaulay-rings.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A16

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A7 Đại số giao hoán](../volumes/A7-commutative-algebra.md), [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md).

Đọc tiếp: [A27 The Homological Conjectures](../volumes/A27-homological-conjectures.md).

## Vì sao nên đọc

Regular rings are the rings of smooth points. Cohen-Macaulay and Gorenstein rings are the next best: their singularities still obey duality. This volume gives the homological tools that tell these classes apart, and uses them on rings of invariants, determinantal rings and the face rings of simplicial complexes.

**Cột mốc.** The theorem of Auslander, Buchsbaum and Serre: a Noetherian local ring is regular if and only if it has finite global dimension; hence every localization of a regular local ring is regular.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Twenty-Four Hours of Local Cohomology](https://doi.org/10.1090/gsm/087) - Srikanth B. Iyengar, Graham J. Leuschke và cs., 2007, sách, American Mathematical Society. Lectures that introduce local cohomology from many sides, with sheaves, D-modules, computation and applications to combinatorics.
- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns và H. Jürgen Herzog, 1998, sách, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.

## Các chương trong kế hoạch

1 Regular sequences and depth; 2 Koszul complexes; 3 Projective dimension and the Auslander-Buchsbaum formula; 4 Regular local rings: Serre's theorem, and the Auslander-Buchsbaum theorem that they are unique factorization domains; 5 Cohen-Macaulay rings and modules; 6 Gorenstein rings and injective resolutions; 7 Canonical modules; 8 Local cohomology; 9 Local duality; 10 Hilbert functions and multiplicity; 11 Stanley-Reisner rings and the upper bound theorem; 12 Rings of invariants and the Hochster-Roberts theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns và H. Jürgen Herzog, 1998, sách, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [Twenty-Four Hours of Local Cohomology](https://doi.org/10.1090/gsm/087) - Srikanth B. Iyengar, Graham J. Leuschke và cs., 2007, sách, American Mathematical Society. Lectures that introduce local cohomology from many sides, with sheaves, D-modules, computation and applications to combinatorics.
- [Betti numbers of graded modules and cohomology of vector bundles](https://doi.org/10.1090/S0894-0347-08-00620-6) - David Eisenbud và Frank-Olaf Schreyer, 2008, bài báo (miễn phí), Journal of the American Mathematical Society. Proves the Boij-Söderberg conjectures on the cone of Betti tables of Cohen-Macaulay modules, and finds a duality with the cohomology tables of vector bundles.
- [Small subalgebras of polynomial rings and Stillman's Conjecture](https://doi.org/10.1090/jams/932) - Tigran Ananyan và Melvin Hochster, 2019, bài báo (miễn phí), Journal of the American Mathematical Society. Proves Stillman's conjecture, a bound on the projective dimension of an ideal that depends only on the number and degrees of its generators.

## Nguồn trong kế hoạch

Bruns and Herzog, Cohen-Macaulay Rings (1998); Matsumura, Commutative Ring Theory (1986); Iyengar and others, Twenty-Four Hours of Local Cohomology (2007).

## Nghiên cứu gần đây trong kế hoạch

The direct summand theorem (André, 2018) and the Cohen-Macaulay property of the absolute integral closure in mixed characteristic (Bhatt, 2020), both by perfectoid methods (A27); the total rank conjecture on Betti numbers, proved outside characteristic 2 by Walker (2017); Stillman's conjecture on the projective dimension of ideals with a given number and degree of generators (Ananyan and Hochster, 2020); the Boij-Söderberg theory of Betti tables (Eisenbud and Schreyer, 2009); the g-conjecture for simplicial spheres by Adiprasito, and by Papadakis and Petrotou, through Lefschetz properties of face rings.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/RingTheory/Regular` (`RegularSequence.lean`, `ProjectiveDimension.lean`), `Mathlib/RingTheory/Depth`, `Mathlib/Algebra/Homology/LocalCohomology.lean`. Cohen-Macaulay and Gorenstein rings are not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
