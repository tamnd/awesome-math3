# D6 Algebraic Combinatorics

Trang này bằng tiếng Anh: [English](../../volumes/D6-algebraic-combinatorics.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D6

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D2 Tổ hợp](../volumes/D2-combinatorics.md), [A8 Biểu diễn của nhóm hữu hạn](../volumes/A8-representations-of-finite-groups.md).

## Vì sao nên đọc

Young tableaux, symmetric functions and the representations of the symmetric and general linear groups are one subject seen from three sides. This volume teaches the combinatorial side well enough that you can compute characters, tensor products and induced representations by moving boxes in tableaux.

**Cột mốc.** The Littlewood-Richardson rule, proved by jeu de taquin: the coefficient of s_nu in s_lambda s_mu counts Littlewood-Richardson tableaux, and it is the multiplicity in tensor products of representations of GL_n and in induced representations of symmetric groups.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1996, sách, Cambridge University Press. A short text on tableaux, from the Schensted and jeu de taquin operations to the Littlewood-Richardson rule, with the representations of symmetric and general linear groups and the geometry of flag varieties.

## Các chương trong kế hoạch

1 Partitions, tableaux and the hook length formula; 2 Symmetric polynomials and the ring of symmetric functions; 3 The classical bases and the Hall inner product; 4 Schur functions: tableaux and alternants; 5 Quasisymmetric functions and P-partitions; 6 The RSK correspondence; 7 Jeu de taquin and the plactic monoid; 8 The Frobenius characteristic map and the characters of S_n; 9 The Murnaghan-Nakayama rule; 10 Schur functions as characters of GL_n; 11 Hall-Littlewood polynomials and the charge statistic; 12 The Littlewood-Richardson rule and its three meanings.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1996, sách, Cambridge University Press. A short text on tableaux, from the Schensted and jeu de taquin operations to the Littlewood-Richardson rule, with the representations of symmetric and general linear groups and the geometry of flag varieties.
- [On vanishing of Kronecker coefficients](https://doi.org/10.1007/s00037-017-0158-y) - Christian Ikenmeyer, Ketan D. Mulmuley và cs., 2017, bài báo, Computational Complexity. Shows that deciding whether a Kronecker coefficient of the symmetric group is positive is NP-hard, and links this to geometric complexity theory.
- [A proof of the shuffle conjecture](https://doi.org/10.1090/jams/893) - Erik Carlsson và Anton Mellit, 2018, bài báo, Journal of the American Mathematical Society. Proves the shuffle conjecture, which gives the Frobenius series of the diagonal harmonics as a sum over parking functions, with a new algebra of operators, the Dyck path algebra.
- [No occurrence obstructions in geometric complexity theory](https://doi.org/10.1090/jams/908) - Peter Bürgisser, Christian Ikenmeyer và cs., 2019, bài báo, Journal of the American Mathematical Society. Shows that occurrence obstructions cannot separate the permanent from the determinant, which closes one approach of geometric complexity theory.
- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, bản thảo (miễn phí). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

## Nguồn trong kế hoạch

Stanley, Enumerative Combinatorics, Volume 2 (1999); Sagan, The Symmetric Group (2nd ed., 2001); Fulton, Young Tableaux (1997).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Christian Ikenmeyer** - Các tập: [D6](../volumes/D6-algebraic-combinatorics.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, bản thảo (miễn phí). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

### Nghiên cứu gần đây trong kế hoạch

The shuffle conjecture on diagonal harmonics was proved by Carlsson and Mellit (2018). A proof of the Stanley-Stembridge conjecture on the e-positivity of chromatic symmetric functions of unit interval graphs was posted by Hikita in 2024. Deciding the positivity of Kronecker coefficients is NP-hard (Ikenmeyer, Mulmuley and Walter, 2017), and occurrence obstructions cannot separate the permanent from the determinant in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019). A combinatorial rule for the Kronecker coefficients and for plethysm coefficients is still open, and the question of which such coefficients are counted by a #P function drives a line of work by Pak and coauthors.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/Young` (`YoungDiagram.lean`, `SemistandardTableau.lean`), `Mathlib/RingTheory/MvPolynomial/Symmetric` (including `FundamentalTheorem.lean`, `NewtonIdentities.lean`), `Mathlib/RepresentationTheory`; Schur functions and RSK have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
