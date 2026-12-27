# T13 Rational Points

Trang này bằng tiếng Anh: [English](../../volumes/T13-rational-points.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T13

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [T10 Abelian Varieties](../volumes/T10-abelian-varieties.md), [T12 Galois Representations](../volumes/T12-galois-representations.md).

## Vì sao nên đọc

A curve of genus at least 2 has finitely many rational points: Faltings proved it in 1983. But how do you find them all, and why does the local-global principle fail? This volume gives the theory of heights, Faltings's theorem and its new proof by Lawrence and Venkatesh, and the methods that now find all rational points on curves that resisted for decades.

**Cột mốc.** Faltings's theorem (1983): a curve of genus at least 2 over a number field has only finitely many rational points.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Rational Points on Varieties](https://doi.org/10.1090/gsm/186) - Bjorn Poonen, 2017, sách, American Mathematical Society. Rational points from the side of schemes, with descent, the Brauer-Manin obstruction and its limits, and the arithmetic of surfaces.
- [Diophantine Geometry: An Introduction](https://doi.org/10.1007/978-1-4612-1210-2) - Marc Hindry và Joseph H. Silverman, 2000, sách, Springer. A graduate text that proves the Mordell-Weil theorem, Roth's theorem, Siegel's theorem on integral points and Faltings's theorem in the form of Vojta.

## Các chương trong kế hoạch

1 Heights on projective space and Northcott's theorem; 2 The Néron-Tate height; 3 The Mordell-Weil theorem for abelian varieties; 4 Néron models; 5 Faltings's theorem: the structure of the proof; 6 The Lawrence-Venkatesh proof of Mordell's conjecture; 7 The Chabauty-Coleman method; 8 Nonabelian and quadratic Chabauty; 9 The Birch and Swinnerton-Dyer conjecture and its known cases; 10 The local-global principle and the Brauer-Manin obstruction; 11 Integral points and Siegel's theorem; 12 The Tate conjecture and a first look at Arakelov theory.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Diophantine Geometry: An Introduction](https://doi.org/10.1007/978-1-4612-1210-2) - Marc Hindry và Joseph H. Silverman, 2000, sách, Springer. A graduate text that proves the Mordell-Weil theorem, Roth's theorem, Siegel's theorem on integral points and Faltings's theorem in the form of Vojta.
- [Rational Points on Varieties](https://doi.org/10.1090/gsm/186) - Bjorn Poonen, 2017, sách, American Mathematical Society. Rational points from the side of schemes, with descent, the Brauer-Manin obstruction and its limits, and the arithmetic of surfaces.
- [Endlichkeitssätze für abelsche Varietäten über Zahlkörpern](https://doi.org/10.1007/BF01388432) - Gerd Faltings, 1983, bài báo, Inventiones Mathematicae. In German. The proof of the Mordell conjecture, the milestone of the volume, together with the Tate conjecture and the Shafarevich conjecture for abelian varieties.
- [Explicit Chabauty-Kim for the split Cartan modular curve of level 13](https://doi.org/10.4007/annals.2019.189.3.6) - Jennifer Balakrishnan, Netan Dogra và cs., 2019, bài báo, Annals of Mathematics. Finds all rational points on the cursed curve X_s(13) by the quadratic Chabauty method.
- [Diophantine problems and p-adic period mappings](https://doi.org/10.1007/s00222-020-00966-7) - Brian Lawrence và Akshay Venkatesh, 2020, bài báo, Inventiones Mathematicae. A second proof of the Mordell conjecture through the variation of p-adic Galois representations in families.
- [Uniformity in Mordell-Lang for curves](https://doi.org/10.4007/annals.2021.194.1.4) - Vesselin Dimitrov, Ziyang Gao và cs., 2021, bài báo, Annals of Mathematics. Bounds the number of rational points of a curve of genus at least 2 by a constant that depends on the genus and the Mordell-Weil rank.

## Nguồn trong kế hoạch

Hindry and Silverman, Diophantine Geometry: An Introduction (2000); Bombieri and Gubler, Heights in Diophantine Geometry (2006); Poonen, Rational Points on Varieties (2017).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Uniformity in Mordell-Lang for curves](https://doi.org/10.4007/annals.2021.194.1.4) - Vesselin Dimitrov, Ziyang Gao và cs., 2021, bài báo, Annals of Mathematics. Bounds the number of rational points of a curve of genus at least 2 by a constant that depends on the genus and the Mordell-Weil rank.
- [Diophantine problems and p-adic period mappings](https://doi.org/10.1007/s00222-020-00966-7) - Brian Lawrence và Akshay Venkatesh, 2020, bài báo, Inventiones Mathematicae. A second proof of the Mordell conjecture through the variation of p-adic Galois representations in families.

### Nghiên cứu gần đây trong kế hoạch

A new proof of Mordell's conjecture by p-adic period maps (Lawrence and Venkatesh, 2020); quadratic Chabauty and the rational points of the cursed curve $X_s(13)$ (Balakrishnan, Dogra, Müller, Tuitman and Vonk, 2019); uniform bounds on the number of rational points (Dimitrov, Gao and Habegger, 2021; Kühne, 2021) (T21); the insufficiency of the Brauer-Manin obstruction for étale covers (Poonen, 2010); the fibration method for rational points (Harpaz and Wittenberg, 2016); Smith's proof of Goldfeld's conjecture for the congruent number family.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/NumberTheory/Height`, `Mathlib/AlgebraicGeometry/EllipticCurve`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
