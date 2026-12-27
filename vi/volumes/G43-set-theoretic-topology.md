# G43 Set-Theoretic Topology

Trang này bằng tiếng Anh: [English](../../volumes/G43-set-theoretic-topology.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G43

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [F9 Phương pháp forcing](../volumes/F9-forcing.md), [G27 Dimension and Continua](../volumes/G27-dimension-and-continua.md).

## Vì sao nên đọc

Some plain questions about topological spaces have no answer in the usual axioms of mathematics: whether every normal Moore space is metrizable is one. This volume teaches you to decide such questions with forcing and with axioms such as Martin's axiom, and to find the rare cases where an answer exists in plain ZFC.

**Cột mốc.** Moore's solution of the L-space problem (2006): in ZFC there is a regular hereditarily Lindelöf space that is not separable.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Encyclopedia of General Topology** - Klaas Pieter Hart, Jun-iti Nagata và cs., 2004, sách, Elsevier. A reference work, edited by Hart, Nagata and Vaughan, with short articles on all parts of general topology, among them the consistency results, cardinal invariants and special spaces that the volume treats.
- [Partition Problems in Topology](https://doi.org/10.1090/conm/084) - Stevo Todorčević, 1989, sách, American Mathematical Society. Applies partition calculus and forcing axioms to the S and L problems, the Souslin hypothesis and compact spaces, and shows that S and L are different, the methods of chapters 3, 6 and 10.
- **Handbook of Set-Theoretic Topology** - Kenneth Kunen và Jerry E. Vaughan, 1984, sách, North-Holland. Survey chapters, edited by Kunen and Vaughan, on cardinal functions, S and L spaces, Dowker spaces, the normal Moore space conjecture, βω, Martin's axiom and the proper forcing axiom.

## Các chương trong kế hoạch

1 Cardinal functions; 2 Martin's axiom and its topology; 3 Suslin's problem and Suslin lines; 4 The normal Moore space problem; 5 Dowker spaces; 6 S-spaces and L-spaces; 7 Moore's L-space; 8 The remainder ω* and Parovičenko's theorem; 9 Automorphisms of P(ω)/fin: trivial automorphisms and the open colouring axiom; 10 The proper forcing axiom in topology; 11 Efimov's problem and other open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- **Handbook of Set-Theoretic Topology** - Kenneth Kunen và Jerry E. Vaughan, 1984, sách, North-Holland. Survey chapters, edited by Kunen and Vaughan, on cardinal functions, S and L spaces, Dowker spaces, the normal Moore space conjecture, βω, Martin's axiom and the proper forcing axiom.
- [Partition Problems in Topology](https://doi.org/10.1090/conm/084) - Stevo Todorčević, 1989, sách, American Mathematical Society. Applies partition calculus and forcing axioms to the S and L problems, the Souslin hypothesis and compact spaces, and shows that S and L are different, the methods of chapters 3, 6 and 10.
- **Encyclopedia of General Topology** - Klaas Pieter Hart, Jun-iti Nagata và cs., 2004, sách, Elsevier. A reference work, edited by Hart, Nagata and Vaughan, with short articles on all parts of general topology, among them the consistency results, cardinal invariants and special spaces that the volume treats.

## Nguồn trong kế hoạch

Kunen and Vaughan (eds.), Handbook of Set-Theoretic Topology (1984); Hart, Nagata and Vaughan (eds.), Encyclopedia of General Topology (2004); Todorcevic, Partition Problems in Topology (1989); Engelking, General Topology (1989).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Jerry E. Vaughan** - Các tập: [G43](../volumes/G43-set-theoretic-topology.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

A ZFC L-space (Moore, 2006). A five-element basis for the uncountable linear orders under the proper forcing axiom (Moore, 2006). Outer automorphisms of the Calkin algebra under the continuum hypothesis (Phillips and Weaver, 2007), and under the open colouring axiom all its automorphisms are inner (Farah, 2011). Open: Efimov's problem in ZFC, the Katowice problem, and whether a Dowker space of size ℵ_1 exists in ZFC.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/Compactification/StoneCech.lean`, `Mathlib/SetTheory/Cardinal`, `Mathlib/Order/Filter/Ultrafilter`. Little support: there is no forcing and no Martin's axiom.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
