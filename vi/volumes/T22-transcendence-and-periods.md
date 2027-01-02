# T22 Transcendence and Periods

Trang này bằng tiếng Anh: [English](../../volumes/T22-transcendence-and-periods.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T22

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T8 Xấp xỉ Diophantus](../volumes/T8-diophantine-approximation.md), [G14 Đối đồng điều của lược đồ](../volumes/G14-cohomology-of-schemes.md).

## Vì sao nên đọc

Is $\zeta(5)$ irrational? Is $\pi + e$? As of December 2026 no refereed proof is known, and preprints of OpenAI of that month claim that both are. A period is an integral of an algebraic form over an algebraic domain; the conjectures of Grothendieck and of Kontsevich and Zagier say that every algebraic relation among periods comes from geometry. This volume gives the methods that prove irrationality and transcendence, and the motivic theory that predicts the answers.

**Cột mốc.** The theorem of Ball and Rivoal (2001): infinitely many of the values $\zeta(3), \zeta(5), \zeta(7), \dots$ are irrational.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Periods and Nori Motives](https://doi.org/10.1007/978-3-319-50926-6) - Annette Huber và Stefan Müller-Stach, 2017, sách, Springer. Builds Nori motives and the period isomorphism, and states the period conjecture of Kontsevich and Zagier in this setting.

## Các chương trong kế hoạch

1 Periods in the sense of Kontsevich and Zagier; 2 Siegel E-functions and the Siegel-Shidlovskii theorem; 3 The Schneider-Lang criterion; 4 Wüstholz's analytic subgroup theorem; 5 Transcendence of periods of elliptic curves and abelian varieties; 6 Apéry's theorem on $\zeta(3)$; 7 The Ball-Rivoal theorem; 8 Multiple zeta values and their relations; 9 Mixed Tate motives and Brown's theorem; 10 Arithmetic holonomy bounds; 11 Grothendieck's period conjecture; 12 Schanuel's conjecture and what follows from it.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Periods and Nori Motives](https://doi.org/10.1007/978-3-319-50926-6) - Annette Huber và Stefan Müller-Stach, 2017, sách, Springer. Builds Nori motives and the period isomorphism, and states the period conjecture of Kontsevich and Zagier in this setting.
- [Irrationalité d'une infinité de valeurs de la fonction zêta aux entiers impairs](https://doi.org/10.1007/s002220100168) - Keith Ball và Tanguy Rivoal, 2001, bài báo, Inventiones Mathematicae. In French. The proof that infinitely many values of the zeta function at odd integers are irrational, the milestone of the volume.
- [Periods](https://doi.org/10.1007/978-3-642-56478-9_39) - Maxim Kontsevich và Don Zagier, 2001, chương sách, Mathematics Unlimited, 2001 and Beyond. Defines periods as integrals of algebraic functions over algebraic domains, and states the conjecture that all relations between them come from the rules of calculus.
- [Mixed Tate motives over Z](https://doi.org/10.4007/annals.2012.175.2.10) - Francis Brown, 2012, bài báo, Annals of Mathematics. Proves that the periods of mixed Tate motives over the integers are multiple zeta values, and that the motivic ones with arguments 2 and 3 form a basis.
- [The unbounded denominators conjecture](https://doi.org/10.1090/jams/1053) - Frank Calegari, Vesselin Dimitrov và cs., 2025, bài báo, Journal of the American Mathematical Society. Proves that a modular form for a noncongruence subgroup has Fourier coefficients with unbounded denominators, by arithmetic holonomy bounds.

## Nguồn trong kế hoạch

Baker and Wüstholz, Logarithmic Forms and Diophantine Geometry (2007); Huber and Müller-Stach, Periods and Nori Motives (2017); Waldschmidt, Diophantine Approximation on Linear Algebraic Groups (2000).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The unbounded denominators conjecture](https://doi.org/10.1090/jams/1053) - Frank Calegari, Vesselin Dimitrov và cs., 2025, bài báo, Journal of the American Mathematical Society. Proves that a modular form for a noncongruence subgroup has Fourier coefficients with unbounded denominators, by arithmetic holonomy bounds.

## Nghiên cứu gần đây trong kế hoạch

Brown's theorem that the motivic multiple zeta values are spanned by those with arguments 2 and 3 (2012); many odd zeta values are irrational (Fischler, Sprang and Zudilin, 2019); the unbounded denominators theorem (Calegari, Dimitrov and Tang, 2021) and their proof of the linear independence of $1$, $\zeta(2)$ and $L(2, \chi_{-3})$ (2024) by arithmetic holonomy bounds; Ayoub's work on a function field form of the Kontsevich-Zagier conjecture; the theory of Nori motives and their periods (Huber and Müller-Stach, 2017). As of December 2026 no refereed proof is known that $\zeta(5)$ is irrational. Preprints of OpenAI of that month claim that $\pi$ and the odd zeta values are algebraically independent, and claim Schanuel's conjecture (`openai2026j`).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/NumberTheory/Transcendental` (`Liouville`, `Lindemann`), `Mathlib/NumberTheory/ZetaValues.lean`, `Mathlib/NumberTheory/LSeries/HurwitzZetaValues.lean`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
