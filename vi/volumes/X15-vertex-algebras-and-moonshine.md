# X15 Vertex Algebras and Moonshine

Trang này bằng tiếng Anh: [English](../../volumes/X15-vertex-algebras-and-moonshine.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X15

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T7 Modular Forms](../volumes/T7-modular-forms.md), [A8 Biểu diễn của nhóm hữu hạn](../volumes/A8-representations-of-finite-groups.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md).

## Vì sao nên đọc

The coefficient 196884 of the $j$-function is one more than the dimension of the smallest representation of the Monster group. Explaining this coincidence took a new algebraic structure from string theory, the vertex algebra, and the explanation joins finite groups, modular forms and conformal field theory. New moonshines, for the Mathieu groups and beyond, are still open.

**Cột mốc.** Borcherds's proof of the monstrous moonshine conjecture of Conway and Norton (1992): for each element $g$ of the Monster, the graded trace of $g$ on the moonshine module of Frenkel, Lepowsky and Meurman is the Hauptmodul of a genus zero group.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Moonshine beyond the Monster: The Bridge Connecting Algebra, Modular Forms and Physics](https://doi.org/10.1017/CBO9780511535116) - Terry Gannon, 2006, sách, Cambridge University Press. A survey of moonshine and of the mathematics around it, with modular forms, affine algebras, vertex operator algebras and conformal field theory.
- [Moonshine beyond the Monster](https://doi.org/10.1017/CBO9780511535116) - Terry Gannon, 2006, sách, Cambridge University Press. A book on moonshine as it touches Lie theory, modular forms, vertex operator algebras and conformal field theory, with a chapter on monstrous moonshine, for chapters 1 and 6 to 8.
- **Vertex Algebras for Beginners** - Victor G. Kac, 1998, sách, American Mathematical Society. An introduction to vertex algebras from formal distributions and locality, with the lattice vertex algebras and the affine and Virasoro vertex algebras. The first edition is of 1996.
- **Vertex Operator Algebras and the Monster** - Igor Frenkel, James Lepowsky và cs., 1988, sách, Academic Press. Builds the moonshine module of the Monster from the Leech lattice by vertex operators, and the vertex operator algebra on it. Crossref lists the book with the publisher Elsevier.

## Các chương trong kế hoạch

1 The $j$-function and McKay's observation; 2 The Monster and the Leech lattice; 3 Vertex operator algebras: axioms and first examples; 4 Lattice vertex algebras; 5 The moonshine module of Frenkel, Lepowsky and Meurman; 6 Generalized Kac-Moody algebras and the Monster Lie algebra; 7 Borcherds's proof of the Conway-Norton conjecture; 8 Modular invariance of characters (Zhu); 9 Holomorphic vertex algebras of central charge 24 and Schellekens' list; 10 Mathieu moonshine and the elliptic genus of K3 surfaces; 11 Umbral moonshine and mock modular forms; 12 Open problems: the uniqueness of the moonshine module.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- **Vertex Operator Algebras and the Monster** - Igor Frenkel, James Lepowsky và cs., 1988, sách, Academic Press. Builds the moonshine module of the Monster from the Leech lattice by vertex operators, and the vertex operator algebra on it. Crossref lists the book with the publisher Elsevier.
- **Vertex Algebras for Beginners** - Victor G. Kac, 1998, sách, American Mathematical Society. An introduction to vertex algebras from formal distributions and locality, with the lattice vertex algebras and the affine and Virasoro vertex algebras. The first edition is of 1996.
- [Moonshine beyond the Monster: The Bridge Connecting Algebra, Modular Forms and Physics](https://doi.org/10.1017/CBO9780511535116) - Terry Gannon, 2006, sách, Cambridge University Press. A survey of moonshine and of the mathematics around it, with modular forms, affine algebras, vertex operator algebras and conformal field theory.
- [Moonshine beyond the Monster](https://doi.org/10.1017/CBO9780511535116) - Terry Gannon, 2006, sách, Cambridge University Press. A book on moonshine as it touches Lie theory, modular forms, vertex operator algebras and conformal field theory, with a chapter on monstrous moonshine, for chapters 1 and 6 to 8.
- [Proof of the umbral moonshine conjecture](https://doi.org/10.1186/s40687-015-0044-7) - John F. R. Duncan, Michael J. Griffin và cs., 2015, bài báo (miễn phí), Research in the Mathematical Sciences. Proves that the umbral moonshine modules exist for all twenty-three Niemeier lattices, with the theory of mock modular forms.

## Nguồn trong kế hoạch

Frenkel, Lepowsky and Meurman, Vertex Operator Algebras and the Monster (1988); Gannon, Moonshine beyond the Monster (2006); Kac, Vertex Algebras for Beginners (1998).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Terry Gannon** - Các tập: [X15](../volumes/X15-vertex-algebras-and-moonshine.md). Số công trình được trích dẫn: 2.

## Nghiên cứu gần đây trong kế hoạch

The observation of Eguchi, Ooguri and Tachikawa that the elliptic genus of K3 surfaces decomposes into representations of the Mathieu group $M_{24}$ (2011) and Gannon's proof of the existence of the modules (2016); umbral moonshine (Cheng, Duncan and Harvey, 2014) and its proof by Duncan, Griffin and Ono (2015); the classification of holomorphic vertex operator algebras of central charge 24 with nonzero weight-one space, completed through the work of van Ekeren, Möller, Scheithauer, Lam, Shimakura and others; the uniqueness of the moonshine module, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Algebra/Vertex` (`VertexOperator.lean`, `HVertexOperator.lean`), `Mathlib/Algebra/Lie`, `Mathlib/NumberTheory/ModularForms`. Vertex operator algebras in full and the Monster are not in Mathlib; the milestone is stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
