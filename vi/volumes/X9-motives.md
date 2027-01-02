# X9 Motives

Trang này bằng tiếng Anh: [English](../../volumes/X9-motives.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X9

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md), [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md).

## Vì sao nên đọc

Grothendieck asked for a universal cohomology theory through which all others factor. The full theory is still conjectural, but the parts that exist proved the Milnor and Bloch-Kato conjectures, compute stable homotopy groups of spheres and explain the numbers that appear as periods. It joins algebraic geometry, K-theory and number theory.

**Cột mốc.** Voevodsky's proof of the Milnor conjecture: for a field $k$ of characteristic not 2, the norm residue map $K^M_n(k)/2 \to H^n_{\text{et}}(k, \mathbb{Z}/2)$ is an isomorphism for all $n$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Lecture Notes on Motivic Cohomology](https://www.claymath.org/library/monographs/cmim02.pdf) - Carlo Mazza, Vladimir Voevodsky và cs., 2006, sách (miễn phí), American Mathematical Society and Clay Mathematics Institute. Builds motivic cohomology from presheaves with transfers, the triangulated category of motives and the comparison with higher Chow groups, the material of chapters 5 and 7.
- [Une introduction aux motifs (motifs purs, motifs mixtes, périodes)](https://smf.emath.fr/publications/une-introduction-aux-motifs-motifs-purs-motifs-mixtes-periodes) - Yves André, 2004, sách, Société Mathématique de France. A survey in French of pure and mixed motives, the standard conjectures and periods with polyzeta numbers, for chapters 1 to 4 and 10.

## Các chương trong kế hoạch

1 Weil cohomology theories; 2 Pure motives; 3 Grothendieck's standard conjectures; 4 Mixed motives as a conjectural theory; 5 Bloch's higher Chow groups and motivic cohomology; 6 $\mathbb{A}^1$-homotopy theory (Morel-Voevodsky); 7 Voevodsky's triangulated category of motives; 8 Voevodsky's proof of the Milnor conjecture, in outline; 9 The Bloch-Kato conjecture: the structure of the proof by Rost and Voevodsky; 10 Periods (Kontsevich-Zagier) and mixed Tate motives.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lecture Notes on Motivic Cohomology](https://www.claymath.org/library/monographs/cmim02.pdf) - Carlo Mazza, Vladimir Voevodsky và cs., 2006, sách (miễn phí), American Mathematical Society and Clay Mathematics Institute. Builds motivic cohomology from presheaves with transfers, the triangulated category of motives and the comparison with higher Chow groups, the material of chapters 5 and 7.
- [Une introduction aux motifs (motifs purs, motifs mixtes, périodes)](https://smf.emath.fr/publications/une-introduction-aux-motifs-motifs-purs-motifs-mixtes-periodes) - Yves André, 2004, sách, Société Mathématique de France. A survey in French of pure and mixed motives, the standard conjectures and periods with polyzeta numbers, for chapters 1 to 4 and 10.
- [A^1-homotopy theory of schemes](https://www.numdam.org/item/PMIHES_1999__90__45_0/) - Fabien Morel và Vladimir Voevodsky, 1999, bài báo (miễn phí), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02698831). The founding paper of the A^1-homotopy theory of schemes, with the Nisnevich topology, the homotopy category of schemes and classifying spaces, the subject of chapter 6.

## Nguồn trong kế hoạch

Mazza, Voevodsky and Weibel, Lecture Notes on Motivic Cohomology (2006); André, Une introduction aux motifs (2004); Morel and Voevodsky, $\mathbb{A}^1$-homotopy theory of schemes, Publ. IHES (1999).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Vladimir Voevodsky** - Các tập: [F11](../volumes/F11-homotopy-type-theory.md), [X9](../volumes/X9-motives.md). Số công trình được trích dẫn: 3.

## Nghiên cứu gần đây trong kế hoạch

Voevodsky's proof of the Bloch-Kato conjecture (2011); Brown's theorem that the motivic multiple zeta values span the periods of mixed Tate motives over $\mathbb{Z}$ (2012); the book of Cisinski and Déglise on triangulated categories of mixed motives (2019); the computation of stable homotopy groups of spheres through motivic homotopy theory (Isaksen, Wang and Xu); norms in motivic homotopy theory (Bachmann and Hoyois, 2021); motivic infinite loop spaces (Elmanto, Hoyois, Khan, Sosnilo and Yakerson, 2021); the standard conjectures, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/AlgebraicGeometry/Sites` (`Etale.lean`, `ElladicCohomology.lean`), `Mathlib/AlgebraicGeometry`. Motives and Milnor K-theory are not in Mathlib; the milestone is stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
