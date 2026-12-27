# D17 Ramsey Theory

Trang này bằng tiếng Anh: [English](../../volumes/D17-ramsey-theory.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D17

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [D7 Tổ hợp cực trị](../volumes/D7-extremal-combinatorics.md).

## Vì sao nên đọc

Ramsey's theorem says that complete disorder is impossible, but the size at which order must appear is one of the hardest questions in combinatorics. For 75 years the bound 4^k for the diagonal Ramsey number did not move by an exponential factor; this volume brings you to the 2023 proof that it does.

**Cột mốc.** The exponential improvement of the diagonal Ramsey bound (Campos, Griffiths, Morris and Sahasrabudhe, 2023): R(k, k) is at most (4 - epsilon)^k for some epsilon > 0, by the book algorithm.

## Các chương trong kế hoạch

1 From D1 to the open problems: the Erdős-Szekeres bound and Erdős's random bound; 2 Arithmetic Ramsey theory: van der Waerden, Hales-Jewett and Rado; 3 Small Ramsey numbers and computer searches; 4 Hypergraph Ramsey numbers and the stepping-up lemma; 5 Ramsey numbers of sparse graphs and the Burr-Erdős conjecture; 6 Ramsey multiplicity and Goodman's bound; 7 Multicolour Ramsey numbers; 8 R(3, k): the triangle-free process and Shearer's bound; 9 R(4, k) and pseudorandom constructions; 10 The random lower bound and why it has stood since 1947; 11 The book algorithm; 12 The exponential improvement of the diagonal bound.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Recent developments in graph Ramsey theory](https://doi.org/10.1017/cbo9781316106853.003) - David Conlon, Jacob Fox và cs., 2015, chương sách, Surveys in Combinatorics 2015. A survey of graph Ramsey theory, with classical and off-diagonal Ramsey numbers, Ramsey numbers of sparse graphs, induced and size Ramsey numbers and many open problems.
- [Lower bounds for multicolor Ramsey numbers](https://doi.org/10.1016/j.aim.2020.107528) - David Conlon và Asaf Ferber, 2021, bài báo, Advances in Mathematics. Gives an exponential improvement of the lower bound for diagonal Ramsey numbers with three or more colors, from a coloring built over a finite field.
- [The asymptotics of r(4,t)](https://doi.org/10.4007/annals.2024.199.2.8) - Sam Mattheus và Jacques Verstraete, 2024, bài báo, Annals of Mathematics. Proves that r(4,t) grows as t cubed up to logarithmic factors, with random subgraphs of a graph built from the Hermitian unital.

## Nguồn trong kế hoạch

Graham, Rothschild and Spencer, Ramsey Theory (2nd ed., 1990); Conlon, Fox and Sudakov, Recent developments in graph Ramsey theory (Surveys in Combinatorics, 2015); Campos, Griffiths, Morris and Sahasrabudhe, An exponential improvement for diagonal Ramsey (2023).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **David Conlon** - Các tập: [D7](../volumes/D7-extremal-combinatorics.md), [D17](../volumes/D17-ramsey-theory.md). Số công trình được trích dẫn: 10.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The asymptotics of r(4,t)](https://doi.org/10.4007/annals.2024.199.2.8) - Sam Mattheus và Jacques Verstraete, 2024, bài báo, Annals of Mathematics. Proves that r(4,t) grows as t cubed up to logarithmic factors, with random subgraphs of a graph built from the Hermitian unital.
- [Lower bounds for multicolor Ramsey numbers](https://doi.org/10.1016/j.aim.2020.107528) - David Conlon và Asaf Ferber, 2021, bài báo, Advances in Mathematics. Gives an exponential improvement of the lower bound for diagonal Ramsey numbers with three or more colors, from a coloring built over a finite field.

### Nghiên cứu gần đây trong kế hoạch

Campos, Griffiths, Morris and Sahasrabudhe (2023) proved R(k, k) at most (4 - epsilon)^k, and later work in 2024 raised epsilon. Mattheus and Verstraete (2024) proved that R(4, t) grows as t^3 up to logarithmic factors. Conlon and Ferber (2021) improved the lower bound for multicolour diagonal Ramsey numbers, with further gains by Wigderson and by Sawin. Lee (2017) proved the Burr-Erdős conjecture on graphs of bounded degeneracy. For R(3, k) the triangle-free process (Bohman and Keevash; Fiz Pontiveros, Griffiths and Morris) gave a lower bound within a factor 4 of Shearer's upper bound. Angeltveit and McKay (2024) proved R(5, 5) at most 46 by computer. The lower bound sqrt(2)^k for R(k, k) has not been improved by an exponential factor since Erdős (1947).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/HalesJewett.lean`, `Mathlib/Combinatorics/Hindman.lean`, `Mathlib/Combinatorics/SimpleGraph/Coloring/EdgeLabeling.lean`; graph Ramsey numbers have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
