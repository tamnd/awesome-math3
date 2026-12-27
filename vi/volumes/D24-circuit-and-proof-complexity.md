# D24 Circuit and Proof Complexity

Trang này bằng tiếng Anh: [English](../../volumes/D24-circuit-and-proof-complexity.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D24

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D9 Boolean Functions](../volumes/D9-boolean-functions.md), [D14 Độ phức tạp tính toán](../volumes/D14-computational-complexity.md).

## Vì sao nên đọc

To prove P different from NP you must show that some function needs large circuits, and after 70 years the best general lower bound is linear. This volume shows what we can prove (lower bounds for restricted circuits, formulas and proof systems), why the known methods stop (the barriers), and the route that gave the strongest results since 2010: turning faster algorithms into lower bounds.

**Cột mốc.** Williams's theorem (2011): NEXP does not have polynomial-size ACC^0 circuits, proved from a faster-than-brute-force algorithm for ACC^0 satisfiability.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Proof Complexity](https://doi.org/10.1017/9781108242066) - Jan Krajíček, 2019, sách, Cambridge University Press. A monograph on propositional proof systems, from resolution and Frege systems to bounded arithmetic, feasible interpolation and lower bound methods.
- [Boolean Function Complexity: Advances and Frontiers](https://doi.org/10.1007/978-3-642-24508-4) - Stasys Jukna, 2012, sách, Springer. A reference text on lower bounds for Boolean circuits, formulas, branching programs, communication protocols and proof systems.

## Các chương trong kế hoạch

1 Boolean circuits and Shannon's counting bound; 2 Formula lower bounds: Subbotovskaya, Khrapchenko and Andreev; 3 Constant-depth circuits and Håstad's switching lemma; 4 Razborov-Smolensky: lower bounds for AC^0 with parity gates; 5 Monotone circuits and Razborov's clique bound; 6 Communication complexity and the Karchmer-Wigderson game; 7 Proof systems: resolution and the Cook-Reckhow program; 8 Lower bounds for resolution and cutting planes; 9 Algebraic circuits: VP, VNP and Valiant's conjecture; 10 Lower bounds for constant-depth algebraic circuits; 11 Natural proofs and the other barriers; 12 From algorithms to lower bounds: NEXP is not in ACC^0.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Boolean Function Complexity: Advances and Frontiers](https://doi.org/10.1007/978-3-642-24508-4) - Stasys Jukna, 2012, sách, Springer. A reference text on lower bounds for Boolean circuits, formulas, branching programs, communication protocols and proof systems.
- [Proof Complexity](https://doi.org/10.1017/9781108242066) - Jan Krajíček, 2019, sách, Cambridge University Press. A monograph on propositional proof systems, from resolution and Frege systems to bounded arithmetic, feasible interpolation and lower bound methods.
- [Nonuniform ACC Circuit Lower Bounds](https://doi.org/10.1145/2559903) - Ryan Williams, 2014, bài báo, Journal of the ACM. Proves that NEXP does not have polynomial-size ACC^0 circuits, from an algorithm for ACC^0 satisfiability that is faster than brute force.
- [Automating Resolution is NP-Hard](https://doi.org/10.1145/3409472) - Albert Atserias và Moritz Müller, 2020, bài báo, Journal of the ACM. Proves that it is NP-hard to find resolution refutations of a size polynomial in the size of the shortest one.
- [Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits](https://doi.org/10.1145/3734215) - Nutan Limaye, Srikanth Srinivasan và cs., 2025, bài báo, Journal of the ACM. The journal version of the first superpolynomial lower bounds for constant-depth algebraic circuits over fields of characteristic zero.
- [A survey of lower bounds in arithmetic circuit complexity](https://github.com/dasarpmar/lowerbounds-survey) - Ramprasad Saptharishi, 2021, bài giảng (miễn phí). A free survey, written with other contributors, of lower bounds for arithmetic circuits, from depth-three and depth-four circuits to the 2021 bound for constant-depth circuits of Limaye, Srinivasan and Tavenas.

## Nguồn trong kế hoạch

Jukna, Boolean Function Complexity (2012); Krajíček, Proof Complexity (2019); Saptharishi and others, A selection of lower bounds for arithmetic circuits (online survey, updated to 2021).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits](https://doi.org/10.1145/3734215) - Nutan Limaye, Srikanth Srinivasan và cs., 2025, bài báo, Journal of the ACM. The journal version of the first superpolynomial lower bounds for constant-depth algebraic circuits over fields of characteristic zero.
- [A survey of lower bounds in arithmetic circuit complexity](https://github.com/dasarpmar/lowerbounds-survey) - Ramprasad Saptharishi, 2021, bài giảng (miễn phí). A free survey, written with other contributors, of lower bounds for arithmetic circuits, from depth-three and depth-four circuits to the 2021 bound for constant-depth circuits of Limaye, Srinivasan and Tavenas.
- [Automating Resolution is NP-Hard](https://doi.org/10.1145/3409472) - Albert Atserias và Moritz Müller, 2020, bài báo, Journal of the ACM. Proves that it is NP-hard to find resolution refutations of a size polynomial in the size of the shortest one.

### Nghiên cứu gần đây trong kế hoạch

Williams (2011) proved NEXP not in ACC^0, and Murray and Williams (2018) extended it to NQP. Limaye, Srinivasan and Tavenas (2021) proved the first superpolynomial lower bounds for constant-depth algebraic circuits over fields of characteristic zero. Chen, Hirahara and Ren, and then Li (2023), proved that symmetric exponential time needs circuits of near-maximum size. Atserias and Müller (2019) proved that automating resolution is NP-hard. Oliveira and Santhanam (2018) found hardness magnification: weak lower bounds for some problems would imply strong ones. Superpolynomial lower bounds for general Boolean circuits, and for Frege proofs, are open. As of December 2026 no refereed proof is known of Valiant's conjecture that VP and VNP differ; a preprint of OpenAI of November 2026 claims one over every field.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/Computability` has Turing machines but no circuits or proof systems.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
