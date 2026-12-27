# F6 Lý thuyết phạm trù

Trang này bằng tiếng Anh: [English](../../volumes/F6-category-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F6

Đại học, năm 3. Trạng thái: đã phát hành. Độ dài: 450 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f6/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [A4 Vành](../volumes/A4-rings.md), [G1 Tôpô](../volumes/G1-topology.md).

Đọc tiếp: [F10 Topos Theory](../volumes/F10-topos-theory.md), [F14 Phạm trù monoidal](../volumes/F14-monoidal-categories.md), [F15 History of Modern Mathematics](../volumes/F15-history-of-modern-mathematics.md), [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md), [G13 Lược đồ](../volumes/G13-schemes.md).

## Vì sao nên đọc

The same constructions return in algebra, topology and logic: products, quotients, free objects, duals. Category theory names them once, so you prove a fact once and use it everywhere; it is the language of A10, G13 and most of research mathematics.

**Cột mốc.** Freyd's general adjoint functor theorem, with its uses: free groups, abelianization and the Stone-Čech compactification as left adjoints.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, sách (miễn phí), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, sách, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.

## Các chương

### Chương 1. Phạm trù từ nhóm, vành, không gian và thứ tự

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/categories/).

Khái niệm chính: phạm trù, cấu xạ, cấu xạ đồng nhất, tập hom, biểu đồ giao hoán, vị nhóm, tiền thứ tự, phạm trù ma trận và 15 khái niệm khác.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg và Saunders Mac Lane, 1945, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Duality for groups](https://doi.org/10.1090/S0002-9904-1950-09427-0) - Saunders Mac Lane, 1950, bài báo (miễn phí), Bulletin of the American Mathematical Society. States facts about groups by their homomorphisms alone, so that each statement has a dual with the arrows reversed; the first use of the duality principle of categories.
- [Homotopy is not concrete](https://doi.org/10.1007/BFb0058516) - Peter Freyd, 1970, chương sách, The Steenrod Algebra and its Applications: A Conference to Celebrate N. E. Steenrod's Sixtieth Birthday, Lecture Notes in Mathematics 168. Proves that the homotopy category of pointed spaces has no faithful functor to the category of sets.
- [A group epimorphism is surjective](https://doi.org/10.1080/00029890.1970.11992448) - Carl E. Linderholm, 1970, bài báo, The American Mathematical Monthly. A short proof that the epimorphisms of the category of groups are the surjective homomorphisms, by an action of the group on the cosets with one extra point.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Hàm tử và phép biến đổi tự nhiên

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/functors/).

Khái niệm chính: hàm tử, hàm tử quên, hàm tử tự do, hàm tử phản biến, hàm tử Hom, hàm tử trung thành, hàm tử đầy, hàm tử đầy đủ và trung thành và 6 khái niệm khác.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg và Saunders Mac Lane, 1945, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Tương đương phạm trù

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/equivalences/).

Khái niệm chính: đẳng cấu phạm trù, tương đương phạm trù, toàn ánh cốt yếu, phạm trù khung, khung, tương đương đối ngẫu.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson và Kent R. Fuller, 1992, sách, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [The theory of representations for Boolean algebras](https://doi.org/10.1090/S0002-9947-1936-1501865-8) - Marshall H. Stone, 1936, bài báo (miễn phí), Transactions of the American Mathematical Society. Proves that every Boolean algebra is isomorphic to an algebra of sets, and studies Boolean algebras as rings in which each element is its own square.
- [Applications of the theory of Boolean rings to general topology](https://doi.org/10.1090/S0002-9947-1937-1501905-7) - Marshall H. Stone, 1937, bài báo (miễn phí), Transactions of the American Mathematical Society. Studies the rings of continuous functions on compact spaces, and proves that an algebra of continuous functions that contains the constants and separates points is dense, the first form of the Stone-Weierstrass theorem.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg và Saunders Mac Lane, 1945, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Bổ đề Yoneda

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/yoneda/).

Khái niệm chính: tiền bó, hàm tử biểu diễn được, bổ đề Yoneda, phép nhúng Yoneda, phần tử phổ dụng, tính chất phổ dụng, phạm trù các phần tử.

- [Basic Concepts of Enriched Category Theory](http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf) - G. M. Kelly, 1982, sách (miễn phí), Cambridge University Press. The standard account of categories whose hom-sets are objects of a monoidal category. It was reprinted in 2005 as Reprints in Theory and Applications of Categories 10, free online.
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [On the theory of groups, as depending on the symbolic equation θ^n = 1](https://doi.org/10.1080/14786445408647421) - Arthur Cayley, 1854, bài báo, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first definition of an abstract finite group, as a set of symbols closed under an associative product. It gives the first multiplication tables of groups, finds the two groups of order 4, and shows that there are exactly two groups of order 6.
- **On the homology theory of modules** - Nobuo Yoneda, 1954, bài báo, Journal of the Faculty of Science, University of Tokyo, Section I. Studies the groups Ext of modules by classes of extensions, without resolutions. The lemma that carries Yoneda's name appeared in this setting, for the functors of modules to abelian groups.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Giới hạn và đối giới hạn

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/limits/).

Khái niệm chính: vật cuối, vật đầu, tích trong một phạm trù, đối tích, bộ cân bằng, bộ đối cân bằng, hình vuông tích thớ, hình vuông đối tích thớ và 11 khái niệm khác.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- **Foundations of Algebraic Topology** - Samuel Eilenberg và Norman Steenrod, 1952, sách, Princeton University Press. The axioms for homology theories. It treats inverse and direct limits of groups and of spaces, and builds Čech homology as an inverse limit over the open covers of a space.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Phép liên hợp

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/adjunctions/).

Khái niệm chính: phép liên hợp, liên hợp trái, liên hợp phải, đơn vị của phép liên hợp, đối đơn vị của phép liên hợp, các đẳng thức tam giác, mũi tên phổ dụng, phạm trù con phản xạ và 2 khái niệm khác.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, sách (miễn phí), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Galois connexions](https://doi.org/10.1090/S0002-9947-1944-0010555-7) - Øystein Ore, 1944, bài báo (miễn phí), Transactions of the American Mathematical Society. Names and studies Galois connections between partially ordered sets, with their closure operators and closed elements.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Adjointness in foundations](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x) - F. William Lawvere, 1969, bài báo, Dialectica. Reads the quantifiers of logic as the adjoints of substitution, and argues that adjointness is a basic notion of the foundations of mathematics.
- [Homotopy is not concrete](https://doi.org/10.1007/BFb0058516) - Peter Freyd, 1970, chương sách, The Steenrod Algebra and its Applications: A Conference to Celebrate N. E. Steenrod's Sixtieth Birthday, Lecture Notes in Mathematics 168. Proves that the homotopy category of pointed spaces has no faithful functor to the category of sets.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Các định lý hàm tử liên hợp

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/adjoint-functor-theorems/).

Khái niệm chính: tập đầu yếu, phạm trù dấu phẩy, điều kiện tập nghiệm, định lý hàm tử liên hợp tổng quát, vật con, phạm trù lũy thừa tốt, tập đối tách, định lý hàm tử liên hợp đặc biệt.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, sách (miễn phí), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Infinite Boolean polynomials I](https://doi.org/10.4064/fm-54-3-229-250) - Haim Gaifman, 1964, bài báo (miễn phí), Fundamenta Mathematicae. Proves, independently of Hales, that there is no free complete Boolean algebra on countably many generators. Errata in Fundamenta Mathematicae 57 (1965), 117.
- [On the non-existence of free complete Boolean algebras](https://doi.org/10.4064/fm-54-1-45-66) - Alfred W. Hales, 1964, bài báo (miễn phí), Fundamenta Mathematicae. Proves, independently of Gaifman, that complete Boolean algebras generated by countably many elements can be as large as any cardinal, so that the free complete Boolean algebra on countably many generators does not exist.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Đơn tử và các đại số của chúng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/monads/).

Khái niệm chính: đơn tử, đối đơn tử, đại số trên một đơn tử, phạm trù Kleisli, phạm trù Eilenberg-Moore, hàm tử so sánh, bộ đối cân bằng chẻ, hàm tử đơn tử và 1 khái niệm khác.

- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, sách, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors and triples](https://doi.org/10.1215/ijm/1256068141) - Samuel Eilenberg và John C. Moore, 1965, bài báo (miễn phí), Illinois Journal of Mathematics. Shows that every adjunction gives a monad, called a triple there, and that every monad comes from an adjunction through the category of its algebras.
- [Every standard construction is induced by a pair of adjoint functors](https://doi.org/10.1090/S0002-9939-1965-0177024-4) - Heinrich Kleisli, 1965, bài báo (miễn phí), Proceedings of the American Mathematical Society. Builds the category whose morphisms from X to Y are the morphisms from X to TY, and an adjunction through it that gives back the monad T.
- [A triple theoretic construction of compact algebras](https://doi.org/10.1007/BFb0083083) - Ernest G. Manes, 1969, chương sách, Seminar on Triples and Categorical Homology Theory. Shows that the algebras for the ultrafilter monad on sets are the compact Hausdorff spaces.
- [Notions of computation and monads](https://doi.org/10.1016/0890-5401(91)90052-4) - Eugenio Moggi, 1991, bài báo, Information and Computation. Models effects of programs, such as exceptions, state and nondeterminism, by strong monads, and reads a program from A to B as a morphism of the Kleisli category.
- [Monads for functional programming](https://doi.org/10.1007/3-540-59451-5_2) - Philip Wadler, 1995, chương sách, Advanced Functional Programming. Lecture notes that teach monads to programmers through an evaluator with exceptions, state and output, written with bind and return.
- [Triples, algebras and cohomology](http://www.tac.mta.ca/tac/reprints/articles/2/tr2abs.html) - Jonathan Mock Beck, 1967, luận án (miễn phí), Columbia University. The PhD thesis that proves the monadicity theorem with split coequalizers. Reprinted in Reprints in Theory and Applications of Categories 2 (2003).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Phạm trù cộng tính và phạm trù abel

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/abelian-categories/).

Khái niệm chính: vật không, cấu xạ không, phạm trù tiền cộng tính, song tích, phạm trù cộng tính, hàm tử cộng tính, hạt nhân của cấu xạ, đối hạt nhân và 7 khái niệm khác.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, sách (miễn phí), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Duality for groups](https://doi.org/10.1090/S0002-9904-1950-09427-0) - Saunders Mac Lane, 1950, bài báo (miễn phí), Bulletin of the American Mathematical Society. States facts about groups by their homomorphisms alone, so that each statement has a dual with the arrows reversed; the first use of the duality principle of categories.
- [Exact categories and duality](https://doi.org/10.1090/S0002-9947-1955-0074407-6) - David A. Buchsbaum, 1955, bài báo (miễn phí), Transactions of the American Mathematical Society. Buchsbaum's thesis work. It sets axioms for a category with kernels, cokernels and exact sequences, which he calls an exact category, and proves a duality principle for them.
- [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839) - Alexander Grothendieck, 1957, bài báo (miễn phí), Tôhoku Mathematical Journal (2). In French, in two parts. The paper that gives the name abelian category, states the axioms AB3 to AB5 on infinite sums and filtered colimits, and uses them to build derived functors of sheaves.
- [The full imbedding theorem](https://doi.org/10.2307/2373027) - Barry Mitchell, 1964, bài báo, American Journal of Mathematics. Proves that every small abelian category has an exact, full and faithful functor into a category of modules over a ring.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Phạm trù monoidal và phạm trù đóng Descartes

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/monoidal-closed/).

Khái niệm chính: phạm trù monoidal, vật đơn vị, định lý nhất quán, hàm tử monoidal, phạm trù monoidal bện, phạm trù monoidal đối xứng, vật vị nhóm, phạm trù monoidal đóng và 3 khái niệm khác.

- **Introduction to Higher Order Categorical Logic** - J. Lambek và P. J. Scott, 1986, sách, Cambridge University Press. Part I shows that the typed λ-calculi with products are the internal languages of the cartesian closed categories, and Part II treats toposes as models of higher-order logic.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Natural associativity and commutativity](https://hdl.handle.net/1911/62865) - Saunders Mac Lane, 1963, bài báo (miễn phí), Rice University Studies. Defines categories with a natural associative and commutative product, gives the pentagon and the hexagon, and proves that these conditions make every diagram of the structure maps commute. Reprinted in Saunders Mac Lane, Selected Papers, Springer 1979, pages 415-433, DOI 10.1007/978-1-4615-7831-4_19.
- [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22) - Samuel Eilenberg và G. M. Kelly, 1966, chương sách, Proceedings of the Conference on Categorical Algebra, La Jolla 1965. Defines closed and monoidal closed categories, in which the morphisms between two objects form an object of the category, and begins the theory of categories enriched over such a category.
- [Adjointness in foundations](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x) - F. William Lawvere, 1969, bài báo, Dialectica. Reads the quantifiers of logic as the adjoints of substitution, and argues that adjointness is a basic notion of the foundations of mathematics.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Mở rộng Kan

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/kan-extensions/).

Khái niệm chính: mở rộng Kan trái, mở rộng Kan phải, mở rộng Kan theo điểm, định lý trù mật, đối mút.

- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, sách (miễn phí), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Lokal präsentierbare Kategorien](https://doi.org/10.1007/BFb0059396) - Peter Gabriel và Friedrich Ulmer, 1971, sách, Springer. A book in German on locally presentable categories. Its chapters on Kan extensions, pages 24-37, and on dense functors, pages 38-44, treat the extensions of this chapter and the density of the representable presheaves.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, sách, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, bài báo (miễn phí), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 12. Tiền bó và bó trên một không gian tôpô

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/sheaves/).

Khái niệm chính: phạm trù các tập mở, lát cắt của tiền bó, ánh xạ thu hẹp, bó, tiên đề dán, thớ, mầm, không gian étalé và 6 khái niệm khác.

- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, sách, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.
- [Sheaf Theory](https://doi.org/10.1017/CBO9780511661761) - B. R. Tennison, 1975, sách, Cambridge University Press. A short introduction to sheaves on topological spaces. It defines presheaves, sheaves, stalks and étalé spaces, builds the sheaf associated with a presheaf, and goes on to sheaf cohomology.
- **Sheaves in Geometry and Logic: A First Introduction to Topos Theory** - Saunders Mac Lane và Ieke Moerdijk, 1992, sách, Springer. An introduction to topos theory. Chapter II treats sheaves of sets on a topological space, with germs, stalks, étalé spaces, sheafification and the direct and inverse image.
- [L'anneau d'homologie d'une représentation](https://zbmath.org/?q=an:0060.40801) - Jean Leray, 1946, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des Sciences. In French. One of the notes in which Leray introduced sheaves (faisceaux) and spectral sequences to study the homology of a continuous map. His sheaves assign modules to the closed sets of a space.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, bài báo, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 13. Lý thuyết phạm trù trong Mathlib

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f6/mathlib/).

Khái niệm chính: phạm trù đóng gói.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [18.S097 Applied Category Theory](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/) - MIT OpenCourseWare, David I. Spivak và Brendan Fong, January IAP 2019, sách, bài tập, video (miễn phí). Lecture videos, the Seven Sketches textbook and three problem sets on orders and adjunctions, monoidal preorders and enrichment, functors and limits, profunctors, monoidal categories, props, operads and sheaves.
- [Applied Category Theory Course](https://math.ucr.edu/home/baez/act_course/) - Online course, John Baez, bài giảng, bài tập (miễn phí). 77 online lectures with puzzles on the first four chapters of Seven Sketches, from Galois connections and enriched categories to functors, Kan extensions, monoidal categories, string diagrams and compact closed categories.
- [C2.7 Category Theory](https://courses.maths.ox.ac.uk/course/view.php?id=6124) - University of Oxford, Andre Henriques, Michaelmas 2025-26, bài giảng, bài tập (miễn phí). Lecture notes and problem sheets on categories, functors, equivalences, adjunctions, representables and the Yoneda lemma, limits and colimits, and monads with the Barr-Beck theorem.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Saunders Mac Lane](https://mathshistory.st-andrews.ac.uk/Biographies/MacLane/) - 1909 đến 2005, Category theory and homological algebra. Introduced categories, functors and natural transformations with Eilenberg in 1945, and wrote Homology, Categories for the Working Mathematician and, with Moerdijk, Sheaves in Geometry and Logic. Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Số công trình được trích dẫn: 8.
- [Samuel Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/) - 1913 đến 1998, Algebraic topology, homological algebra and category theory. Founded category theory with Mac Lane, wrote Homological Algebra with Cartan, and gave the axioms of homology with Steenrod. Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [N20](../volumes/N20-geometric-measure-theory.md), [G5](../volumes/G5-algebraic-topology.md). Số công trình được trích dẫn: 10.
- [Arthur Cayley](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/) - 1821 đến 1895, Algebra, matrices and invariant theory. Defined abstract groups by their multiplication tables, wrote the first memoir on the algebra of matrices with the Cayley-Hamilton theorem, and counted trees. Các tập: [F6](../volumes/F6-category-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [N2](../volumes/N2-multivariable-calculus.md), [N10](../volumes/N10-dynamical-systems.md), [G2](../volumes/G2-classical-geometry.md), [G17](../volumes/G17-geometric-group-theory.md) và 2 tập khác. Số công trình được trích dẫn: 8.
- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Sinh năm 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Các tập: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) và 11 tập khác. Số công trình được trích dẫn: 14.
- [Joachim Lambek](https://en.wikipedia.org/wiki/Joachim_Lambek) - 1922 đến 2014, Category theory, logic and algebra. Linked typed lambda calculus with cartesian closed categories, wrote with Philip Scott the Introduction to Higher Order Categorical Logic, and described how to program an infinite abacus. Các tập: [F5](../volumes/F5-computability.md), [F6](../volumes/F6-category-theory.md), [F7](../volumes/F7-type-theory.md), [A6](../volumes/A6-modules.md). Số công trình được trích dẫn: 3.
- [Peter Gabriel](https://www.pierre-peter-gabriel-mathematics.ch/biography/) - 1933 đến 2015, Representation theory and category theory. Founded the theory of abelian categories in his thesis and classified the quivers of finite representation type by the Dynkin diagrams. Các tập: [F6](../volumes/F6-category-theory.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md). Số công trình được trích dẫn: 3.
- **G. M. Kelly** - Các tập: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md). Số công trình được trích dẫn: 6.
- **Marshall H. Stone** - Các tập: [F2](../volumes/F2-logic.md), [F6](../volumes/F6-category-theory.md), [F9](../volumes/F9-forcing.md), [N3](../volumes/N3-real-analysis.md), [N7](../volumes/N7-functional-analysis.md), [N12](../volumes/N12-spectral-theory.md), [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 5.
- **Peter Freyd** - Các tập: [F6](../volumes/F6-category-theory.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/CategoryTheory` (`Yoneda.lean`, `Limits`, `Adjunction` with `Adjunction/AdjointFunctorTheorems.lean`, `Monad`, `Abelian`, `Monoidal`, `Closed`, `Sites`), `Mathlib/Topology/Category`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
