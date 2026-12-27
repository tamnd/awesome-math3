# F14 Phạm trù monoidal

Trang này bằng tiếng Anh: [English](../../volumes/F14-monoidal-categories.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F14

Sau đại học. Trạng thái: đang viết. Độ dài: 469 trang. Đã viết 11 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f14/) - Tập sách trên trang web, theo từng chương.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F14-monoidal-categories.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F14-monoidal-categories.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [F6 Lý thuyết phạm trù](../volumes/F6-category-theory.md), [A8 Biểu diễn của nhóm hữu hạn](../volumes/A8-representations-of-finite-groups.md).

Đọc tiếp: [F25 Tensor Categories](../volumes/F25-tensor-categories.md), [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md).

## Vì sao nên đọc

Tensor products of vector spaces, products of sets and composition of functors all follow the same rules, and string diagrams let you compute with them by drawing. You learn to recover a group or a Hopf algebra from its category of representations, an idea that runs through representation theory, quantum topology and physics.

**Cột mốc.** Tannaka reconstruction: a finite group, and more generally an affine group scheme over a field, is recovered from its tensor category of finite-dimensional representations with the forgetful functor (Deligne and Milne).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Categories for Quantum Theory](https://doi.org/10.1093/oso/9780198739623.001.0001) - Chris Heunen và Jamie Vicary, 2019, sách, Oxford University Press. A course on monoidal categories in which string diagrams are the main tool, with dual objects, monoids and Frobenius algebras, and examples from quantum information.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Quantum Groups](https://doi.org/10.1007/978-1-4612-0783-2) - Christian Kassel, 1995, sách, Springer. Treats Hopf algebras, the quantum group of SL_2, braided and ribbon categories with their pictures, and invariants of links.

## Các chương

### Chương 1. Phạm trù monoidal từ không gian vectơ, tập hợp và hàm tử

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/monoidal-categories/).

Khái niệm chính: phạm trù monoidal tuyến tính, lập luận Eckmann-Hilton, vô hướng của phạm trù monoidal, hàm tử monoidal đối lỏng, phép biến đổi tự nhiên monoidal, tương đương monoidal, 3-đối chu trình của nhóm.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Natural associativity and commutativity](https://hdl.handle.net/1911/62865) - Saunders Mac Lane, 1963, bài báo (miễn phí), Rice University Studies. Defines categories with a natural associative and commutative product, gives the pentagon and the hexagon, and proves that these conditions make every diagram of the structure maps commute. Reprinted in Saunders Mac Lane, Selected Papers, Springer 1979, pages 415-433, DOI 10.1007/978-1-4615-7831-4_19.
- [Cohomology theory in abstract groups. I](https://doi.org/10.2307/1969215) - Samuel Eilenberg và Saunders Mac Lane, 1947, bài báo, Annals of Mathematics. Develops the cohomology groups of a group by cochains, with cup products and the relation to group extensions. The second part, on extensions with a kernel that is not abelian, is on pages 326-341 of the same volume.
- [Group-like structures in general categories I. Multiplications and comultiplications](https://doi.org/10.1007/BF01451367) - B. Eckmann và P. J. Hilton, 1962, bài báo, Mathematische Annalen. Studies objects of a category with a multiplication or a comultiplication. The argument that two compatible products with units on one set are equal and commutative has its name from the authors.
- [On MacLane's conditions for coherence of natural associativities, commutativities, etc.](https://doi.org/10.1016/0021-8693(64)90018-3) - G. M. Kelly, 1964, bài báo, Journal of Algebra. Shows that some of the coherence conditions in Mac Lane's list for a category with a product follow from the others, so that the pentagon and one condition on the unit are enough for the associator and the unit maps.
- [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22) - Samuel Eilenberg và G. M. Kelly, 1966, chương sách, Proceedings of the Conference on Categorical Algebra, La Jolla 1965. Defines closed and monoidal closed categories, in which the morphisms between two objects form an object of the category, and begins the theory of categories enriched over such a category.
- [Doctrinal adjunction](https://doi.org/10.1007/BFb0063105) - G. M. Kelly, 1974, chương sách, Category Seminar, Proceedings Sydney 1972/1973. Proves that for an adjunction between categories with a structure, the lax structures on the right adjoint correspond to the oplax structures on the left adjoint, with monoidal categories as one case.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Định lý nhất quán của Mac Lane

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/coherence/).

Khái niệm chính: phạm trù monoidal tự do, biểu đồ hình thức, phạm trù monoidal ngặt, phép ngặt hóa, đa diện kết hợp.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Natural associativity and commutativity](https://hdl.handle.net/1911/62865) - Saunders Mac Lane, 1963, bài báo (miễn phí), Rice University Studies. Defines categories with a natural associative and commutative product, gives the pentagon and the hexagon, and proves that these conditions make every diagram of the structure maps commute. Reprinted in Saunders Mac Lane, Selected Papers, Springer 1979, pages 415-433, DOI 10.1007/978-1-4615-7831-4_19.
- [Homotopy associativity of H-spaces, I and II](https://doi.org/10.2307/1993608) - James Dillon Stasheff, 1963, bài báo (miễn phí), Transactions of the American Mathematical Society. Two parts, pages 275 to 292 and 293 to 312 (the second has the DOI 10.2307/1993609). Describes the polyhedra of the bracketings of n factors and uses them to say when a space is equivalent to a loop space.
- [Braided tensor categories](https://doi.org/10.1006/aima.1993.1055) - André Joyal và Ross Street, 1993, bài báo (miễn phí), Advances in Mathematics. Introduces braided monoidal categories, proves coherence for them with the braid groups, and treats strictification of monoidal categories and functors.
- [Functors between tensored categories](https://doi.org/10.1007/BF01452242) - D. B. A. Epstein, 1966, bài báo, Inventiones Mathematicae. Proves a coherence theorem for functors between categories with a tensor product.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Biểu đồ dây và vì sao chúng đúng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/string-diagrams/).

Khái niệm chính: bộ ký hiệu monoidal, biểu đồ dây, bước hoán đổi, đồ thị phẳng tiến.

- [Picturing Quantum Processes](https://doi.org/10.1017/9781316219317) - Bob Coecke và Aleks Kissinger, 2017, sách, Cambridge University Press. A first course on quantum theory in which string diagrams are the main language.
- [Categories for Quantum Theory](https://doi.org/10.1093/oso/9780198739623.001.0001) - Chris Heunen và Jamie Vicary, 2019, sách, Oxford University Press. A course on monoidal categories in which string diagrams are the main tool, with dual objects, monoids and Frobenius algebras, and examples from quantum information.
- [Normalization for planar string diagrams and a quadratic equivalence algorithm](https://doi.org/10.46298/lmcs-18(1:10)2022) - Antonin Delpeuch và Jamie Vicary, 2022, bài báo (miễn phí), Logical Methods in Computer Science. Shows that exchanges in one direction terminate for connected string diagrams, and gives a linear algorithm for equality of connected diagrams and a quadratic one in general.
- [Coherence for compact closed categories](https://doi.org/10.1016/0022-4049(80)90101-2) - G. M. Kelly và M. L. Laplaza, 1980, bài báo, Journal of Pure and Applied Algebra. Describes the free compact closed category on a category. A morphism is given by labelled arcs and loops.
- [The geometry of tensor calculus, I](https://doi.org/10.1016/0001-8708(91)90003-P) - André Joyal và Ross Street, 1991, bài báo, Advances in Mathematics. Proves that progressive plane diagrams have a value in a monoidal category that does not change under deformation, and treats diagrams in space for braided and symmetric categories.
- [A survey of graphical languages for monoidal categories](https://doi.org/10.1007/978-3-642-12821-9_4) - Peter Selinger, 2010, chương sách, New Structures for Physics. Lists the kinds of string diagrams for many kinds of monoidal categories, with the coherence theorem for each and its status.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Vị nhóm, môđun và đại số Hopf trong một phạm trù monoidal

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/hopf-algebras/).

Khái niệm chính: môđun trên một vật vị nhóm, vật đối vị nhóm, đối đại số, ký hiệu Sweedler, tích chập của các ánh xạ tuyến tính, phần tử kiểu nhóm, phần tử nguyên thủy của đối đại số, song đại số và 5 khái niệm khác.

- [Hopf Algebras and Their Actions on Rings](https://doi.org/10.1090/cbms/082) - Susan Montgomery, 1993, sách, American Mathematical Society. A standard book on Hopf algebras over a field. Chapter 1 has the definitions and Sweedler's algebra of dimension 4 (Example 1.5.6).
- [Quantum Groups](https://doi.org/10.1007/978-1-4612-0783-2) - Christian Kassel, 1995, sách, Springer. Treats Hopf algebras, the quantum group of SL_2, braided and ribbon categories with their pictures, and invariants of links.
- [Categories for Quantum Theory](https://doi.org/10.1093/oso/9780198739623.001.0001) - Chris Heunen và Jamie Vicary, 2019, sách, Oxford University Press. A course on monoidal categories in which string diagrams are the main tool, with dual objects, monoids and Frobenius algebras, and examples from quantum information.
- [The order of the antipode of finite-dimensional Hopf algebra](https://doi.org/10.1073/pnas.68.11.2631) - Earl J. Taft, 1971, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Constructs finite-dimensional Hopf algebras, neither commutative nor cocommutative, whose antipodes have any given even order from 4 on.
- [Über die Topologie der Gruppen-Mannigfaltigkeiten und ihre Verallgemeinerungen](https://doi.org/10.2307/1968985) - Heinz Hopf, 1941, bài báo, Annals of Mathematics. In German. Studies the homology and cohomology of compact manifolds with a continuous product, which is the origin of Hopf algebras.
- [On the structure of Hopf algebras](https://doi.org/10.2307/1970615) - John W. Milnor và John C. Moore, 1965, bài báo, Annals of Mathematics. The general theory of graded Hopf algebras, with the relation between primitive elements and Lie algebras in characteristic 0.
- [An associative orthogonal bilinear form for Hopf algebras](https://doi.org/10.2307/2373270) - Richard Gustavus Larson và Moss Eisenberg Sweedler, 1969, bài báo, American Journal of Mathematics. Proves that a finite-dimensional Hopf algebra has a nondegenerate associative bilinear form, so it is a Frobenius algebra.
- [An introduction to Tannaka duality and quantum groups](https://doi.org/10.1007/BFb0084235) - André Joyal và Ross Street, 1991, chương sách, Category Theory (Como, 1990). Rebuilds a coalgebra or a Hopf algebra from its category of comodules, and treats braided categories.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Phạm trù monoidal bện, phạm trù monoidal đối xứng và nhóm bện

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/braided-categories/).

Khái niệm chính: phương trình Yang-Baxter, hàm tử monoidal bện, song đặc trưng, nhóm bện, phạm trù các bện, siêu không gian vectơ, vật vị nhóm giao hoán, phạm trù Markov và 1 khái niệm khác.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Braid Groups](https://doi.org/10.1007/978-0-387-68548-9) - Christian Kassel và Vladimir Turaev, 2008, sách, Springer. A textbook on the braid groups. Chapter 1 has the presentation, the geometric braids and the action on free groups.
- [Natural associativity and commutativity](https://hdl.handle.net/1911/62865) - Saunders Mac Lane, 1963, bài báo (miễn phí), Rice University Studies. Defines categories with a natural associative and commutative product, gives the pentagon and the hexagon, and proves that these conditions make every diagram of the structure maps commute. Reprinted in Saunders Mac Lane, Selected Papers, Springer 1979, pages 415-433, DOI 10.1007/978-1-4615-7831-4_19.
- [Braided tensor categories](https://doi.org/10.1006/aima.1993.1055) - André Joyal và Ross Street, 1993, bài báo (miễn phí), Advances in Mathematics. Introduces braided monoidal categories, proves coherence for them with the braid groups, and treats strictification of monoidal categories and functors.
- [A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics](https://doi.org/10.1016/j.aim.2020.107239) - Tobias Fritz, 2020, bài báo (miễn phí), Advances in Mathematics. Defines Markov categories (Definition 2.1) and proves theorems of statistics in them. Free on arXiv as 1908.07021.
- [Concerning the abstract groups of order k! and ½k! holohedrically isomorphic with the symmetric and the alternating substitution-groups on k letters](https://doi.org/10.1112/plms/s1-28.1.357) - Eliakim Hastings Moore, 1897, bài báo, Proceedings of the London Mathematical Society. Its first theorem is the presentation of the symmetric group on k letters by k - 1 generators. Crossref dates the issue November 1896 and gives the last page as 367; zbMATH has 1897 and 366.
- [Theorie der Zöpfe](https://doi.org/10.1007/BF02950718) - Emil Artin, 1925, bài báo, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Introduces the braid groups.
- [Theory of Braids](https://doi.org/10.2307/1969218) - Emil Artin, 1947, bài báo, Annals of Mathematics. A new and rigorous treatment of the braids of the paper of 1925, with the action on the free group.
- [Some Exact Results for the Many-Body Problem in one Dimension with Repulsive Delta-Function Interaction](https://doi.org/10.1103/PhysRevLett.19.1312) - Chen Ning Yang, 1967, bài báo, Physical Review Letters. One of the two sources of the name of the Yang-Baxter equation.
- [Partition function of the Eight-Vertex lattice model](https://doi.org/10.1016/0003-4916(72)90335-1) - Rodney J. Baxter, 1972, bài báo, Annals of Physics. One of the two sources of the name of the Yang-Baxter equation.
- [Coalgebras and cartesian categories](https://doi.org/10.1080/00927877608822127) - Thomas Fox, 1976, bài báo, Communications in Algebra. On commutative comonoids in a symmetric monoidal category and categories with finite products.
- [Tortile Yang-Baxter operators in tensor categories](https://doi.org/10.1016/0022-4049(91)90039-5) - André Joyal và Ross Street, 1991, bài báo, Journal of Pure and Applied Algebra. One of the first papers with the center of a monoidal category.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Phạm trù đóng, cứng và pivotal

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/rigid-categories/).

Khái niệm chính: vật đối ngẫu, phạm trù cứng, vật khả nghịch, phạm trù tensor, phạm trù đóng compact, phạm trù pivotal, vết phạm trù, số chiều phạm trù và 2 khái niệm khác.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Categories for Quantum Theory](https://doi.org/10.1093/oso/9780198739623.001.0001) - Chris Heunen và Jamie Vicary, 2019, sách, Oxford University Press. A course on monoidal categories in which string diagrams are the main tool, with dual objects, monoids and Frobenius algebras, and examples from quantum information.
- [Tannakian Categories](https://www.jmilne.org/math/xnotes/tc2018.pdf) - Pierre Deligne và James S. Milne, 1982, chương sách (miễn phí), Hodge Cycles, Motives, and Shimura Varieties. [doi](https://doi.org/10.1007/978-3-540-38955-2_4). Theorem 2.11 recovers an affine group scheme over a field from its category of finite-dimensional representations with the tensor product and the forgetful functor. The second author has a corrected version of 2018 on his page.
- [A polynomial invariant for knots via von Neumann algebras](https://doi.org/10.1090/S0273-0979-1985-15304-2) - Vaughan F. R. Jones, 1985, bài báo (miễn phí), Bulletin of the American Mathematical Society. Defines a polynomial of a link from a trace on representations of the braid groups.
- [State models and the Jones polynomial](https://doi.org/10.1016/0040-9383(87)90009-7) - Louis H. Kauffman, 1987, bài báo (miễn phí), Topology. Computes the Jones polynomial by a sum over states, where each crossing is replaced by two planar pictures.
- [Braided compact closed categories with applications to low dimensional topology](https://doi.org/10.1016/0001-8708(89)90018-2) - Peter J. Freyd và David N. Yetter, 1989, bài báo (miễn phí), Advances in Mathematics. Studies pivotal categories and braided categories with duals, with examples from tangles.
- [Spherical categories](https://doi.org/10.1006/aima.1998.1800) - John W. Barrett và Bruce W. Westbury, 1999, bài báo (miễn phí), Advances in Mathematics. Introduces the notion of a spherical category, where the left and the right trace agree.
- [A categorical semantics of quantum protocols](https://arxiv.org/abs/quant-ph/0402130) - Samson Abramsky và Bob Coecke, 2004, bài báo hội nghị (miễn phí), Proceedings of the 19th Annual IEEE Symposium on Logic in Computer Science. [doi](https://doi.org/10.1109/LICS.2004.1319636). Describes protocols of quantum information such as teleportation in compact closed categories with biproducts.
- [Standard modules, induction and the structure of the Temperley-Lieb algebra](https://doi.org/10.4310/atmp.2014.v18.n5.a1) - David Ridout và Yvan Saint-Aubin, 2014, bài báo (miễn phí), Advances in Theoretical and Mathematical Physics. Section 2 proves that the algebra of pictures and the algebra of generators and relations agree, with the normal form of Jones. Free on arXiv: 1204.4505.
- [Relations between the 'percolation' and 'colouring' problem and other graph-theoretical problems associated with regular planar lattices: some exact results for the 'percolation' problem](https://doi.org/10.1098/rspa.1971.0067) - H. N. V. Temperley và Elliott H. Lieb, 1971, bài báo, Proceedings of the Royal Society of London. Series A. Solves models on a planar lattice with transfer matrices. The relations of the Temperley-Lieb algebra appear here.
- [Coherence for compact closed categories](https://doi.org/10.1016/0022-4049(80)90101-2) - G. M. Kelly và M. L. Laplaza, 1980, bài báo, Journal of Pure and Applied Algebra. Describes the free compact closed category on a category. A morphism is given by labelled arcs and loops.
- [Index for subfactors](https://doi.org/10.1007/BF01389127) - Vaughan F. R. Jones, 1983, bài báo, Inventiones Mathematicae. Finds the possible values of the index of a subfactor and uses algebras with the relations of Temperley and Lieb.
- [Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels](https://doi.org/10.1103/PhysRevLett.70.1895) - Charles H. Bennett, Gilles Brassard và cs., 1993, bài báo, Physical Review Letters. Describes quantum teleportation: a shared pair and a message of two bits transport the state of a quantum bit.
- [Traced monoidal categories](https://doi.org/10.1017/S0305004100074338) - André Joyal, Ross Street và cs., 1996, bài báo, Mathematical Proceedings of the Cambridge Philosophical Society. Introduces traces as a structure on a monoidal category and proves a structure theorem for them.
- [Temperley-Lieb algebra: from knot theory to logic and computation via quantum mechanics](https://arxiv.org/abs/0910.2737) - Samson Abramsky, 2009, bản thảo (miễn phí). Connects planar matchings with knots, with quantum protocols and with proofs, and tells the history of the algebra.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Phạm trù làm giàu

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/enriched-categories/).

Khái niệm chính: phạm trù làm giàu, hàm tử làm giàu, phép biến đổi tự nhiên làm giàu, phép đổi phạm trù làm giàu, không gian mêtric Lawvere, phạm trù có tensor, phạm trù có đối tensor, giới hạn có trọng và 1 khái niệm khác.

- [Basic Concepts of Enriched Category Theory](http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf) - G. M. Kelly, 1982, sách (miễn phí), Cambridge University Press. The standard account of categories whose hom-sets are objects of a monoidal category. It was reprinted in 2005 as Reprints in Theory and Applications of Categories 10, free online.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Quelques problèmes concernant les espaces métriques non-séparables](https://doi.org/10.4064/fm-25-1-534-545) - Casimir Kuratowski, 1935, bài báo (miễn phí), Fundamenta Mathematicae. In French. Shows that each bounded metric space sits isometrically inside the space of its bounded real functions with the uniform distance, by the map that sends a point to its distance function.
- [Metric spaces, generalized logic, and closed categories](http://www.tac.mta.ca/tac/reprints/articles/1/tr1.pdf) - F. William Lawvere, 1973, bài báo (miễn phí), Rendiconti del Seminario Matematico e Fisico di Milano. [doi](https://doi.org/10.1007/BF02924844). The paper that reads metric spaces as enriched categories and completeness as a statement on adjoint pairs. Reprinted in 2002 as number 1 of the Reprints in Theory and Applications of Categories, free online, with a commentary of the author.
- [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22) - Samuel Eilenberg và G. M. Kelly, 1966, chương sách, Proceedings of the Conference on Categorical Algebra, La Jolla 1965. Defines closed and monoidal closed categories, in which the morphisms between two objects form an object of the category, and begins the theory of categories enriched over such a category.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Mút, đối mút, profunctor và tích chập Day

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/coends-day-convolution/).

Khái niệm chính: bổ đề đối Yoneda, tích tensor của các hàm tử, profunctor, bao Karoubi, tích chập Day.

- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [(Co)end Calculus](https://arxiv.org/abs/1501.02503) - Fosco Loregian, 2021, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781108778657). A book on ends and coends and their rules, with chapters on Kan extensions, weighted limits, profunctors and operads. A version is free online.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Une théorie combinatoire des séries formelles](https://doi.org/10.1016/0001-8708(81)90052-9) - A. Joyal, 1981, bài báo (miễn phí), Advances in Mathematics. In French. Introduces the species of structures, a functorial foundation for labelled counting with exponential generating functions.
- [On closed categories of functors](https://doi.org/10.1007/bfb0060438) - Brian Day, 1970, bài báo, Reports of the Midwest Category Seminar IV, Lecture Notes in Mathematics. Defines the convolution of functors on a small monoidal category by a coend, for categories enriched in a symmetric monoidal closed category, and shows that the functors form a closed category.
- [A universal property of the convolution monoidal structure](https://doi.org/10.1016/0022-4049(86)90005-8) - Geun Bin Im và G. M. Kelly, 1986, bài báo, Journal of Pure and Applied Algebra. Shows that the presheaves with the convolution product are the free cocomplete monoidal category on a small monoidal category, with a product that keeps colimits in each variable.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Phạm trù biểu diễn của nhóm và đại số Hopf

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/representation-categories/).

Khái niệm chính: đối môđun, đối đại số con, định lý cơ bản về đối đại số, vành biểu diễn, môđun Hopf, tích phân trong đại số Hopf, đại số Hopf tựa tam giác, R-ma trận phổ dụng.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Hopf Algebras and Their Actions on Rings](https://doi.org/10.1090/cbms/082) - Susan Montgomery, 1993, sách, American Mathematical Society. A standard book on Hopf algebras over a field. Chapter 1 has the definitions and Sweedler's algebra of dimension 4 (Example 1.5.6).
- [Quantum Groups](https://doi.org/10.1007/978-1-4612-0783-2) - Christian Kassel, 1995, sách, Springer. Treats Hopf algebras, the quantum group of SL_2, braided and ribbon categories with their pictures, and invariants of links.
- [Isocategorical groups](https://doi.org/10.1155/S1073792801000046) - Pavel Etingof và Shlomo Gelaki, 2001, bài báo (miễn phí), International Mathematics Research Notices. Finds the finite groups whose representation categories over the complex numbers are equivalent as monoidal categories, with pairs of groups that are not isomorphic.
- [An associative orthogonal bilinear form for Hopf algebras](https://doi.org/10.2307/2373270) - Richard Gustavus Larson và Moss Eisenberg Sweedler, 1969, bài báo, American Journal of Mathematics. Proves that a finite-dimensional Hopf algebra has a nondegenerate associative bilinear form, so it is a Frobenius algebra.
- [The order of the antipode of a finite dimensional Hopf algebra is finite](https://doi.org/10.2307/2373888) - David E. Radford, 1976, bài báo, American Journal of Mathematics. Proves that the antipode of a finite-dimensional Hopf algebra over a field has finite order.
- [Semisimple cosemisimple Hopf algebras](https://doi.org/10.2307/2374545) - Richard Gustavus Larson và David E. Radford, 1988, bài báo, American Journal of Mathematics. Proves that the square of the antipode of a finite-dimensional Hopf algebra over a field of characteristic 0 is the identity if the algebra and its dual are semisimple.
- [Finite dimensional cosemisimple Hopf algebras in characteristic 0 are semisimple](https://doi.org/10.1016/0021-8693(88)90107-X) - Richard Gustavus Larson và David E. Radford, 1988, bài báo, Journal of Algebra. Proves that a finite-dimensional Hopf algebra over a field of characteristic 0 is semisimple if its dual is.
- [Tensor categories with fusion rules of self-duality for finite abelian groups](https://doi.org/10.1006/jabr.1998.7558) - Daisuke Tambara và Shigeru Yamagami, 1998, bài báo, Journal of Algebra. Classifies the semisimple tensor categories whose simple objects are a finite abelian group and one more object with the sum of the group as its square, and treats the group algebras of the two nonabelian groups of order 8.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Phép dựng lại Tannaka cho nhóm hữu hạn

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f14/tannaka-finite-groups/).

Khái niệm chính: phép dựng lại Tannaka, tự đẳng cấu tensor, hàm tử thớ.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Über den Dualitätssatz der nichtkommutativen topologischen Gruppen](https://www.jstage.jst.go.jp/article/tmj1911/45/0/45_0_1/_article) - Tadao Tannaka, 1939, bài báo (miễn phí), Tohoku Mathematical Journal, First Series. In German. A duality theorem for noncommutative topological groups. The J-STAGE record has the title and the pages, and the scan is open.
- [Tannakian Categories](https://www.jmilne.org/math/xnotes/tc2018.pdf) - Pierre Deligne và James S. Milne, 1982, chương sách (miễn phí), Hodge Cycles, Motives, and Shimura Varieties. [doi](https://doi.org/10.1007/978-3-540-38955-2_4). Theorem 2.11 recovers an affine group scheme over a field from its category of finite-dimensional representations with the tensor product and the forgetful functor. The second author has a corrected version of 2018 on his page.
- [Isocategorical groups](https://doi.org/10.1155/S1073792801000046) - Pavel Etingof và Shlomo Gelaki, 2001, bài báo (miễn phí), International Mathematics Research Notices. Finds the finite groups whose representation categories over the complex numbers are equivalent as monoidal categories, with pairs of groups that are not isomorphic.
- **Groupes algébriques et groupes formels** - Pierre Cartier, 1962, bài báo hội nghị, Colloque sur la théorie des groupes algébriques, Bruxelles, 1962. In French. Defines an algebraic group as a representable functor from commutative algebras to groups, and describes a duality between commutative algebraic groups and commutative formal groups (review Zbl 0173.49001).
- [On Hopf algebras and rigid monoidal categories](https://doi.org/10.1007/bf02764622) - K.-H. Ulbrich, 1990, bài báo, Israel Journal of Mathematics. Shows that the reconstruction of a coalgebra from an exact faithful functor to finite-dimensional spaces gives a Hopf algebra for a rigid monoidal category, also without a symmetry (review Zbl 0727.16029).
- [An introduction to Tannaka duality and quantum groups](https://doi.org/10.1007/BFb0084235) - André Joyal và Ross Street, 1991, chương sách, Category Theory (Como, 1990). Rebuilds a coalgebra or a Hopf algebra from its category of comodules, and treats braided categories.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Tannakian categories and the reconstruction of affine group schemes

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/f14/tannakian-categories/).

Khái niệm chính: lược đồ nhóm afin, lược đồ nhóm chéo hóa được, phạm trù Tannaka trung hòa, phạm trù Tannaka, vật sinh tensor.

- [Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf) - Pavel Etingof, Shlomo Gelaki và cs., 2015, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/surv/205). The standard book on monoidal, rigid, braided and fusion categories over a field, with fibre functors and reconstruction. A PDF is on the page of the first author.
- [Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field](https://www.jmilne.org/math/CourseNotes/iAG200.pdf) - James S. Milne, 2017, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781316711736). Affine group schemes, their Hopf algebras, comodules, quotient maps and unipotent groups. The address is an early version of the book on the page of the author.
- [Catégories Tannakiennes](https://doi.org/10.1007/BFb0059108) - Neantro Saavedra Rivano, 1972, sách, Springer. The book that built the theory of Tannakian categories, in French. The notes of the chapter name it from the text of Deligne and Milne, and no proof depends on it.
- [Introduction to Affine Group Schemes](https://doi.org/10.1007/978-1-4612-6217-6) - William C. Waterhouse, 1979, sách, Springer. Treats affine group schemes as representable functors and as commutative Hopf algebras, with their representations as comodules.
- [Tannakian Categories](https://www.jmilne.org/math/xnotes/tc2018.pdf) - Pierre Deligne và James S. Milne, 1982, chương sách (miễn phí), Hodge Cycles, Motives, and Shimura Varieties. [doi](https://doi.org/10.1007/978-3-540-38955-2_4). Theorem 2.11 recovers an affine group scheme over a field from its category of finite-dimensional representations with the tensor product and the forgetful functor. The second author has a corrected version of 2018 on his page.
- [Catégories tannakiennes](https://publications.ias.edu/sites/default/files/60_categoriestanna.pdf) - Pierre Deligne, 1990, chương sách (miễn phí), The Grothendieck Festschrift, Volume II. [doi](https://doi.org/10.1007/978-0-8176-4575-5_3). In French. Tannakian categories over a field are the representations of affine gerbes, and Theorem 7.1 gives the criterion with exterior powers in characteristic 0. The identifiers are those of the reprint in Modern Birkhäuser Classics.
- [A correspondence between Hopf ideals and sub-Hopf algebras](https://doi.org/10.1007/bf01579722) - Mitsuhiro Takeuchi, 1972, bài báo, Manuscripta Mathematica. Later papers quote its Theorem 3.1, that a commutative Hopf algebra over a field is faithfully flat over each Hopf subalgebra. No proof depends on it.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [18.S097 Applied Category Theory](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/) - MIT OpenCourseWare, David I. Spivak và Brendan Fong, January IAP 2019, sách, bài tập, video (miễn phí). Lecture videos, the Seven Sketches textbook and three problem sets on orders and adjunctions, monoidal preorders and enrichment, functors and limits, profunctors, monoidal categories, props, operads and sheaves.
- [18.769 Topics in Lie Theory: Tensor Categories](https://ocw.mit.edu/courses/18-769-topics-in-lie-theory-tensor-categories-spring-2009/) - MIT OpenCourseWare, Pavel Etingof, Spring 2009, bài giảng, bài tập (miễn phí). Full lecture notes and problem sets on monoidal categories and functors, MacLane's coherence theorem, rigid and spherical categories, Hopf algebras and quantum groups, fusion categories and module categories.
- [Applied Category Theory Course](https://math.ucr.edu/home/baez/act_course/) - Online course, John Baez, bài giảng, bài tập (miễn phí). 77 online lectures with puzzles on the first four chapters of Seven Sketches, from Galois connections and enriched categories to functors, Kan extensions, monoidal categories, string diagrams and compact closed categories.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Saunders Mac Lane](https://mathshistory.st-andrews.ac.uk/Biographies/MacLane/) - 1909 đến 2005, Category theory and homological algebra. Introduced categories, functors and natural transformations with Eilenberg in 1945, and wrote Homology, Categories for the Working Mathematician and, with Moerdijk, Sheaves in Geometry and Logic. Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Số công trình được trích dẫn: 8.
- [Emil Artin](https://mathshistory.st-andrews.ac.uk/Biographies/Artin/) - 1898 đến 1962, Algebra and algebraic number theory. Gave Galois theory its form through linear algebra in his 1944 notes, built the theory of braids, and defined the L-series with group characters that the number theory volumes use. Các tập: [F14](../volumes/F14-monoidal-categories.md), [A3](../volumes/A3-groups.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md) và 6 tập khác. Số công trình được trích dẫn: 12.
- [Samuel Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/) - 1913 đến 1998, Algebraic topology, homological algebra and category theory. Founded category theory with Mac Lane, wrote Homological Algebra with Cartan, and gave the axioms of homology with Steenrod. Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [N20](../volumes/N20-geometric-measure-theory.md), [G5](../volumes/G5-algebraic-topology.md). Số công trình được trích dẫn: 10.
- [Kazimierz Kuratowski](https://mathshistory.st-andrews.ac.uk/Biographies/Kuratowski/) - 1896 đến 1980, Topology and set theory. Defined a topological space by closure axioms, treated a function as a set of ordered pairs, wrote Topologie, and proved that a graph is planar when it has no subgraph homeomorphic to K5 or K3,3. Các tập: [F3](../volumes/F3-set-theory.md), [F14](../volumes/F14-monoidal-categories.md), [N3](../volumes/N3-real-analysis.md), [G1](../volumes/G1-topology.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md). Số công trình được trích dẫn: 6.
- **André Joyal** - Các tập: [F14](../volumes/F14-monoidal-categories.md), [D2](../volumes/D2-combinatorics.md). Số công trình được trích dẫn: 6.
- **G. M. Kelly** - Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 6.
- **Ross Street** - Các tập: [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 5.
- **David E. Radford** - Các tập: [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 3.
- **Richard Gustavus Larson** - Các tập: [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 3.
- **Bob Coecke** - Các tập: [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 2.
- **Christian Kassel** - Các tập: [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 2.
- **James S. Milne** - Các tập: [F14](../volumes/F14-monoidal-categories.md), [G19](../volumes/G19-etale-cohomology.md), [T6](../volumes/T6-class-field-theory.md), [T10](../volumes/T10-abelian-varieties.md). Số công trình được trích dẫn: 6.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Normalization for planar string diagrams and a quadratic equivalence algorithm](https://doi.org/10.46298/lmcs-18(1:10)2022) - Antonin Delpeuch và Jamie Vicary, 2022, bài báo (miễn phí), Logical Methods in Computer Science. Shows that exchanges in one direction terminate for connected string diagrams, and gives a linear algorithm for equality of connected diagrams and a quadratic one in general.
- [A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics](https://doi.org/10.1016/j.aim.2020.107239) - Tobias Fritz, 2020, bài báo (miễn phí), Advances in Mathematics. Defines Markov categories (Definition 2.1) and proves theorems of statistics in them. Free on arXiv as 1908.07021.

## Nghiên cứu gần đây trong kế hoạch

The theory of symmetric tensor categories in positive characteristic, where Verlinde categories take the place of super vector spaces (Coulembier, Etingof and Ostrik); Markov categories as a synthetic probability theory (Fritz, 2020); string diagrams in quantum information (Coecke and Kissinger, 2017); the monoidal coherence tactics and Tannaka duality for finite groups in Mathlib (2025).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`, `Closed`, `Free` for coherence, `Mon.lean`, `Hopf_.lean`, `DayConvolution`), `Mathlib/CategoryTheory/Enriched`, `Mathlib/CategoryTheory/MarkovCategory`, `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/RingTheory/Bialgebra`, `Mathlib/RepresentationTheory/Tannaka.lean` (Tannaka duality for finite groups).

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
