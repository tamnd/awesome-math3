# F8 Lý thuyết mô hình

Trang này bằng tiếng Anh: [English](../../volumes/F8-model-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F8

Sau đại học. Trạng thái: đang viết. Độ dài: 450 trang. Đã viết 4 trong số 13 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f8/) - Tập sách trên trang web, theo từng chương.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F8-model-theory.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F8-model-theory.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [F2 Logic](../volumes/F2-logic.md), [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md), [A5 Lý thuyết Galois](../volumes/A5-galois-theory.md).

Đọc tiếp: [F18 O-Minimality and Diophantine Geometry](../volumes/F18-o-minimality.md), [F19 Stability and Neostability](../volumes/F19-neostability.md).

## Vì sao nên đọc

Model theory studies the sets that a first-order formula can define, and from that it proves theorems in algebra and geometry: an injective polynomial map from $\mathbb{C}^n$ to itself is onto, and every first-order fact about $\mathbb{C}$ is true in algebraically closed fields of large characteristic. It opens the research fields F18 and F19.

**Cột mốc.** Morley's categoricity theorem: a countable theory that has exactly one model of some uncountable size has exactly one model of every uncountable size.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate text from the basic notions to categoricity, Morley rank and stability. Section 8.4 treats elimination of imaginaries.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A graduate text on structures and theories, basic techniques, algebraic examples, types, indiscernible sequences, omega-stable theories and stable groups.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference work on model theory, with chapters on diagrams, games, automorphisms, imaginary elements and categoricity.

## Các chương

### Chương 1. Cấu trúc, lý thuyết và ánh xạ sơ cấp

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f8/structures-theories/).

Khái niệm chính: mở rộng ngôn ngữ của một cấu trúc, thu hẹp của một cấu trúc, sơ đồ nguyên tử, sơ đồ sơ cấp, ánh xạ sơ cấp bộ phận, xích sơ cấp, bao đóng định nghĩa được, bao đóng đại số trong một cấu trúc và 2 khái niệm khác.

- **Undecidable Theories** - Alfred Tarski, Andrzej Mostowski và cs., 1953, sách, North-Holland. Introduces essentially undecidable theories and the finite theory now called Robinson arithmetic, and carries undecidability through interpretations to rings, fields and groups.
- **Classification Theory and the Number of Non-isomorphic Models** - Saharon Shelah, 1990, sách, North-Holland. The second edition of the book of 1978 that develops stability theory and counts the models of a theory in each size.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference work on model theory, with chapters on diagrams, games, automorphisms, imaginary elements and categoricity.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A graduate text on structures and theories, basic techniques, algebraic examples, types, indiscernible sequences, omega-stable theories and stable groups.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate text from the basic notions to categoricity, Morley rank and stability. Section 8.4 treats elimination of imaginaries.
- [An Invitation to Model Theory](https://doi.org/10.1017/9781316683002) - Jonathan Kirby, 2019, sách, Cambridge University Press. An introduction for undergraduates in many short chapters, with vector spaces, linear orders and the successor structure as examples.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, bài báo (miễn phí), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- [On the categoricity in power of elementary deductive systems and some related problems](https://doi.org/10.4064/cm-3-1-58-62) - Jerzy Łoś, 1954, bài báo (miễn phí), Colloquium Mathematicum. Defines categoricity in a power, shows that a system with no finite models that is categorical in one infinite power is complete, and asks if categoricity passes from one uncountable power to the others.
- [Arithmetical extensions of relational systems](http://www.numdam.org/item?id=CM_1956-1958__13__81_0) - Alfred Tarski và Robert L. Vaught, 1957, bài báo (miễn phí), Compositio Mathematica. Introduces elementary extensions under the name arithmetical extensions, and proves the test for them, the theorem on unions of directed families, and the downward and upward theorems for given sizes.
- [Categoricity in power](https://doi.org/10.1090/S0002-9947-1965-0175782-0) - Michael Morley, 1965, bài báo (miễn phí), Transactions of the American Mathematical Society. Proves that a complete theory in a countable language that is categorical in one uncountable power is categorical in every uncountable power.
- [Über Möglichkeiten im Relativkalkül](https://doi.org/10.1007/BF01458217) - Leopold Löwenheim, 1915, bài báo, Mathematische Annalen. Proves, in the calculus of relatives, that a first-order sentence with an infinite model has a countable model, the first form of the downward theorem of Löwenheim and Skolem.
- [Applications of the Löwenheim-Skolem-Tarski theorem to problems of completeness and decidability](https://doi.org/10.1016/S1385-7258(54)50058-2) - Robert L. Vaught, 1954, bài báo, Indagationes Mathematicae (Proceedings). Proves that a theory with no finite models that is categorical in some infinite size is complete, and uses the test to show that several theories are complete and decidable.
- [An application of games to the completeness problem for formalized theories](https://doi.org/10.4064/fm-49-2-129-141) - Andrzej Ehrenfeucht, 1961, bài báo, Fundamenta Mathematicae. Describes the game of two players on two structures and proves that the second player wins the game of n rounds exactly when the structures satisfy the same sentences of quantifier rank at most n.
- [Une théorie de Galois imaginaire](https://doi.org/10.2307/2273680) - Bruno Poizat, 1983, bài báo, Journal of Symbolic Logic. A Galois theory for structures in which the classes of definable equivalence relations have codes by real tuples.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Tính compact và các ứng dụng đầu tiên

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f8/compactness-uses/).

Khái niệm chính: lý thuyết phổ dụng, lý thuyết quy nạp, nhóm sắp thứ tự được, định nghĩa tường minh, định nghĩa ẩn, định lý Beth về tính định nghĩa được, định lý Ramsey vô hạn, dãy không phân biệt được.

- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference work on model theory, with chapters on diagrams, games, automorphisms, imaginary elements and categoricity.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A graduate text on structures and theories, basic techniques, algebraic examples, types, indiscernible sequences, omega-stable theories and stable groups.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate text from the basic notions to categoricity, Morley rank and stability. Section 8.4 treats elimination of imaginaries.
- [Sur l'extension de l'ordre partiel](https://doi.org/10.4064/fm-16-1-386-389) - Edward Szpilrajn, 1930, bài báo (miễn phí), Fundamenta Mathematicae. The paper that proves that each partial order on a set extends to a total order on the same set. Szpilrajn later wrote under the name Edward Marczewski.
- [Some interconnections between modern algebra and mathematical logic](https://doi.org/10.1090/s0002-9947-1953-0055287-x) - Leon Henkin, 1953, bài báo (miễn phí), Transactions of the American Mathematical Society. A paper on connections between modern algebra and mathematical logic.
- [Models of axiomatic theories admitting automorphisms](https://doi.org/10.4064/fm-43-1-50-68) - Andrzej Ehrenfeucht và Andrzej Mostowski, 1956, bài báo (miễn phí), Fundamenta Mathematicae. The paper that builds models from indiscernible sequences.
- [On the extending of models (IV): Infinite sums of models](https://doi.org/10.4064/fm-44-1-52-60) - Jerzy Łoś và Roman Suszko, 1957, bài báo (miễn phí), Fundamenta Mathematicae. The fourth paper of a series on extensions of models, on infinite sums of models.
- [On unions of chains of models](https://doi.org/10.1090/s0002-9939-1959-0103812-3) - Chen Chung Chang, 1959, bài báo (miễn phí), Proceedings of the American Mathematical Society. A paper on unions of chains of models.
- [An interpolation theorem in the predicate calculus](https://doi.org/10.2140/pjm.1959.9.129) - Roger C. Lyndon, 1959, bài báo (miễn phí), Pacific Journal of Mathematics. The interpolation theorem with a control on the positive and negative places of the predicates.
- [Every planar map is four colorable. Part I: Discharging](https://doi.org/10.1215/ijm/1256049011) - Kenneth Appel và Wolfgang Haken, 1977, bài báo (miễn phí), Illinois Journal of Mathematics. The first half of the first proof of the four color theorem. It describes the discharging method that finds an unavoidable set of configurations; Part II, with J. Koch, checks by computer that each of them is reducible.
- [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) - Kurt Gödel, 1930, bài báo, Monatshefte für Mathematik und Physik. The first proof that the axioms and rules of first-order logic derive each valid formula, from Gödel's thesis.
- [On a problem of formal logic](https://doi.org/10.1112/plms/s2-30.1.264) - Frank P. Ramsey, 1930, bài báo, Proceedings of the London Mathematical Society. Ramsey's paper on the decision problem for a class of formulas. Its lemma on colorings of the k-element subsets of an infinite set, and the finite form, became Ramsey's theorem.
- [Ordered groups](https://doi.org/10.1007/bf03174799) - Friedrich W. Levi, 1942, bài báo, Proceedings of the Indian Academy of Sciences, Section A. A paper on ordered groups.
- [A colour problem for infinite graphs and a problem in the theory of relations](https://doi.org/10.1016/s1385-7258(51)50053-7) - N. G. de Bruijn và Paul Erdős, 1951, bài báo, Indagationes Mathematicae (Proceedings). An infinite graph can be coloured with k colours when each of its finite subgraphs can.
- [On Padoa's method in the theory of definition](https://doi.org/10.1016/s1385-7258(53)50042-3) - Evert W. Beth, 1953, bài báo, Indagationes Mathematicae (Proceedings). Beth's theorem that an implicit definition in first-order logic gives an explicit one.
- [A result on consistency and its application to the theory of definition](https://doi.org/10.1016/s1385-7258(56)50008-x) - Abraham Robinson, 1956, bài báo, Indagationes Mathematicae (Proceedings). The joint consistency theorem for two theories, with Beth's theorem on definitions as an application.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, bài báo, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.
- [The four-colour theorem](https://doi.org/10.1006/jctb.1997.1750) - Neil Robertson, Daniel Sanders và cs., 1997, bài báo, Journal of Combinatorial Theory, Series B. A second proof of the four color theorem along the lines of Appel and Haken, with 633 reducible configurations and a simpler discharging rule. The computer part can be checked by anyone with the published programs.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Ultraproducts and Łoś's theorem

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/f8/ultraproducts/).

Khái niệm chính: siêu lũy thừa, siêu lọc chính quy, siêu lọc không đầy đủ đếm được, cấu trúc giả hữu hạn, trường giả hữu hạn, số thực không chuẩn, phần chuẩn.

- **Non-standard Analysis** - Abraham Robinson, 1966, sách, North-Holland. Treats analysis, topology and other fields with nonstandard models of the real numbers, and has a part on the history of the calculus.
- **Model Theory** - C. C. Chang và H. Jerome Keisler, 1990, sách, North-Holland. A graduate text with much space for ultraproducts. The first edition appeared in 1973.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference work on model theory, with chapters on diagrams, games, automorphisms, imaginary elements and categoricity.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A graduate text on structures and theories, basic techniques, algebraic examples, types, indiscernible sequences, omega-stable theories and stable groups.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate text from the basic notions to categoricity, Morley rank and stability. Section 8.4 treats elimination of imaginaries.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, bài báo (miễn phí), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- [Reduced direct products](https://doi.org/10.4064/fm-51-3-195-228) - T. Frayne, A. Morel và cs., 1962, bài báo (miễn phí), Fundamenta Mathematicae. On products modulo a filter, with results on the sizes of ultraproducts.
- [Zeros of p-adic forms](https://doi.org/10.1112/plms/pdp043) - D. R. Heath-Brown, 2010, bài báo (miễn phí), Proceedings of the London Mathematical Society (3). The introduction gives the history of the conjecture of Artin on forms over the p-adic numbers. Preprint arXiv:0805.0534.
- [Stable group theory and approximate subgroups](https://doi.org/10.1090/S0894-0347-2011-00708-X) - Ehud Hrushovski, 2012, bài báo (miễn phí), Journal of the American Mathematical Society. Uses ultraproducts and ideas of stability theory for finite subsets of groups with small doubling. Preprint arXiv:0909.2190.
- [On quasi algebraic closure](https://doi.org/10.2307/1969785) - Serge Lang, 1952, bài báo, Annals of Mathematics. The theory of C_i fields, with the theorem that the field of Laurent series over a finite field is a C_2 field.
- [Number of points of varieties in finite fields](https://doi.org/10.2307/2372655) - Serge Lang và André Weil, 1954, bài báo, American Journal of Mathematics. Estimates the number of points of an irreducible projective variety over a finite field, with an error term that depends only on the dimensions and the degree.
- [Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres](https://doi.org/10.1016/S0049-237X(09)70306-4) - Jerzy Łoś, 1955, chương sách, Mathematical Interpretation of Formal Systems. Introduces the ultraproduct of structures and proves the theorem that a formula holds in an ultraproduct exactly when the set of factors in which it holds lies in the ultrafilter.
- [Ultraproducts and elementary classes](https://doi.org/10.1016/S1385-7258(61)50048-0) - H. Jerome Keisler, 1961, bài báo, Indagationes Mathematicae (Proceedings). Proves under the generalized continuum hypothesis that elementarily equivalent structures have isomorphic ultrapowers.
- [Ultraproducts in the theory of models](https://doi.org/10.2307/1970235) - Simon Kochen, 1961, bài báo, Annals of Mathematics. One of the first papers that use ultraproducts throughout model theory.
- [Non-standard analysis](https://doi.org/10.1016/S1385-7258(61)50044-3) - Abraham Robinson, 1961, bài báo, Indagationes Mathematicae (Proceedings). The paper in which Robinson presents analysis with infinitely small numbers.
- [Good ideals in fields of sets](https://doi.org/10.2307/1970549) - H. Jerome Keisler, 1964, bài báo, Annals of Mathematics. On good ideals of sets, the ideals that belong to good ultrafilters.
- [Diophantine problems over local fields. I](https://doi.org/10.2307/2373065) - James Ax và Simon Kochen, 1965, bài báo, American Journal of Mathematics. Proves with model theory that for a given degree d the conjecture of Artin on forms holds over Q_p for almost all primes p.
- **Un contre-exemple à une conjecture d'Artin** - Guy Terjanian, 1966, bài báo, Comptes rendus hebdomadaires des séances de l'Académie des sciences, Série A. In French. A form of degree 4 in 18 variables over Q_2 with only the trivial zero.
- [The elementary theory of finite fields](https://doi.org/10.2307/1970573) - James Ax, 1968, bài báo, Annals of Mathematics. Gives axioms for the infinite models of the theory of all finite fields, and shows that this theory is decidable.
- [Every two elementarily equivalent models have isomorphic ultrapowers](https://doi.org/10.1007/BF02771574) - Saharon Shelah, 1971, bài báo, Israel Journal of Mathematics. Proves the theorem of the title without the generalized continuum hypothesis.
- [The structure of approximate groups](https://doi.org/10.1007/s10240-012-0043-9) - Emmanuel Breuillard, Ben Green và cs., 2012, bài báo, Publications mathématiques de l'IHÉS. Describes finite approximate groups by finite groups and nilpotent groups. The proof uses the ideas of the solution of the fifth problem of Hilbert.
- [The Ax-Kochen theorem: an application of model theory to algebra](https://arxiv.org/abs/1308.3897) - Alex Kruckman, 2013, bản thảo (miễn phí). An honors thesis with a proof of the theorem of Ax and Kochen under the continuum hypothesis, and with its use for the conjecture of Artin.
- [Notes on the model theory of finite and pseudo-finite fields](https://www.math.ens.psl.eu/~zchatzid/papiers/Helsinki.pdf) - Zoé Chatzidakis, 2009, bài giảng (miễn phí). Notes of a course in Helsinki that derive the theorems of Ax on finite and pseudofinite fields from some quoted results.
- [The ultraproduct construction](https://people.math.wisc.edu/~hkeisler/ultraproducts-web-final.pdf) - H. Jerome Keisler, 2010, bài giảng (miễn phí). A survey of ultraproducts in model theory and set theory, with a history and some proofs.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Quantifier elimination

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/f8/quantifier-elimination/).

Khái niệm chính: lý thuyết đầy đủ theo mô hình, cấu trúc đóng tồn tại, bạn mô hình, nhóm abel chia được có thứ tự, công thức nguyên thủy.

- [A Decision Method for Elementary Algebra and Geometry](https://doi.org/10.1525/9780520348097) - Alfred Tarski, 1951, sách, University of California Press. Second edition of a RAND report of 1948. Gives a procedure that decides every statement of elementary algebra and geometry over the real numbers.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference work on model theory, with chapters on diagrams, games, automorphisms, imaginary elements and categoricity.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A graduate text on structures and theories, basic techniques, algebraic examples, types, indiscernible sequences, omega-stable theories and stable groups.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate text from the basic notions to categoricity, Morley rank and stability. Section 8.4 treats elimination of imaginaries.
- [Introduction to Model Theory](https://library.slmath.org/books/Book39/files/marker.pdf) - David Marker, 2000, chương sách (miễn phí), Model Theory, Algebra, and Geometry. [doi](https://doi.org/10.1017/9781009701464.002). Lecture notes that go from structures and compactness to quantifier elimination, model completeness and types in a few pages.
- [A survival guide to Presburger arithmetic](https://www.cs.ox.ac.uk/people/christoph.haase/home/publication/haa-18/haa-18.pdf) - Christoph Haase, 2018, bài báo (miễn phí), ACM SIGLOG News. [doi](https://doi.org/10.1145/3242953.3242964). A survey of decision procedures for Presburger arithmetic and of their running times, with a short history.
- [Some theorems on deducibility](https://doi.org/10.2307/1968352) - Cooper Harold Langford, 1926, bài báo, Annals of Mathematics. Shows by elimination of quantifiers that the axioms of dense linear order, with each choice of endpoints, decide every sentence about the order.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, bài báo hội nghị, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [On ordered fields and definite functions](https://doi.org/10.1007/bf01343896) - Abraham Robinson, 1955, bài báo, Mathematische Annalen. An early paper on ordered fields and definite functions by one of the founders of model theory.
- [Model-completions and modules](https://doi.org/10.1016/0003-4843(71)90016-7) - Paul Eklof và Gabriel Sabbagh, 1971, bài báo, Annals of Mathematical Logic. A long paper on model completions with modules as the main examples.
- **Theorem proving in arithmetic without multiplication** - D. C. Cooper, 1972, chương sách, Machine Intelligence 7. Gives an elimination of quantifiers for the integers with addition that needs no disjunctive normal form.
- **Super-exponential complexity of Presburger arithmetic** - Michael J. Fischer và Michael O. Rabin, 1974, bài báo hội nghị, Complexity of Computation. Proves that every decision procedure for Presburger arithmetic, even a nondeterministic one, takes more than doubly exponential time on some sentences of each large length, and a singly exponential lower bound for the theory of the real numbers with addition.
- [Presburger arithmetic with bounded quantifier alternation](https://doi.org/10.1145/800133.804361) - C. R. Reddy và D. W. Loveland, 1978, bài báo hội nghị, Proceedings of the Tenth Annual ACM Symposium on Theory of Computing (STOC 1978). Improves Cooper's procedure for Presburger arithmetic and gives better upper bounds for sentences with a bounded number of quantifier alternations.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [C1.1 Model Theory](https://courses.maths.ox.ac.uk/course/view.php?id=6128) - University of Oxford, Jamshid Derakhshan, Michaelmas 2025, bài giảng, bài tập (miễn phí). Lecture notes and four problem sheets on compactness, ultraproducts, types and saturation, omitting types, the Ryll-Nardzewski theorem, model completeness and quantifier elimination, with algebraically and real closed fields as the main examples.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Abraham Robinson** - Các tập: [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 4.
- **H. Jerome Keisler** - Các tập: [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 4.
- [Alfred Tarski](https://mathshistory.st-andrews.ac.uk/Biographies/Tarski/) - 1901 đến 1983, Logic, set theory and measure. Defined truth in formal languages, showed that the first-order theory of the real numbers is decidable, and with Banach proved that a sphere can be cut into finitely many pieces that form two equal spheres. Các tập: [S16](../volumes/S16-euclidean-geometry.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [N6](../volumes/N6-measure.md), [N16](../volumes/N16-ergodic-theory.md) và 1 tập khác. Số công trình được trích dẫn: 10.
- **Jerzy Łoś** - Các tập: [F2](../volumes/F2-logic.md), [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 3.
- **Andrzej Ehrenfeucht** - Các tập: [F2](../volumes/F2-logic.md), [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 2.
- **Andrzej Mostowski** - Các tập: [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 4.
- **David Marker** - Các tập: [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 2.
- **James Ax** - Các tập: [F2](../volumes/F2-logic.md), [F8](../volumes/F8-model-theory.md), [G7](../volumes/G7-algebraic-varieties.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Số công trình được trích dẫn: 3.
- **Robert L. Vaught** - Các tập: [F2](../volumes/F2-logic.md), [F8](../volumes/F8-model-theory.md). Số công trình được trích dẫn: 2.
- [Saharon Shelah](https://mathshistory.st-andrews.ac.uk/Biographies/Shelah/) - Sinh năm 1945, Model theory and set theory. Created stability theory and the theory of proper forcing, showed that the Whitehead problem is independent of the axioms of set theory, and wrote Cardinal Arithmetic on possible cofinalities. Các tập: [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [A10](../volumes/A10-homological-algebra.md), [D7](../volumes/D7-extremal-combinatorics.md), [P8](../volumes/P8-high-dimensional-probability.md). Số công trình được trích dẫn: 10.
- [Serge Lang](https://mathshistory.st-andrews.ac.uk/Biographies/Lang/) - 1927 đến 2005, Algebra, number theory and Diophantine geometry. Wrote the graduate text Algebra that the volumes on rings, fields and modules cite, and worked on quasi-algebraic closure, transcendental numbers and Diophantine geometry. Các tập: [S9](../volumes/S9-ratio-and-rate.md), [S10](../volumes/S10-integers-and-rational-numbers.md), [S19](../volumes/S19-trigonometry.md), [F8](../volumes/F8-model-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md) và 3 tập khác. Số công trình được trích dẫn: 7.
- **Simon Kochen** - Các tập: [F8](../volumes/F8-model-theory.md), [T5](../volumes/T5-local-fields.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Nghiên cứu gần đây trong kế hoạch

Hrushovski's model-theoretic study of approximate subgroups (2012), which led to the structure theorem for approximate groups of Breuillard, Green and Tao (2012); Pila's proof of the André-Oort conjecture for products of modular curves through o-minimality (2011); the Ax-Schanuel theorem for Shimura varieties of Mok, Pila and Tsimerman (2019); the stable regularity lemma of Malliaris and Shelah (2014) and the distal regularity lemma of Chernikov and Starchenko; the non-archimedean tame topology of Hrushovski and Loeser (2016); the library of first-order logic in Mathlib, with compactness, ultraproducts, Fraïssé limits and the Lefschetz principle. F18 and F19 take these further.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/ModelTheory` (`Ultraproducts.lean`, `Satisfiability.lean`, `ElementaryMaps.lean`, `ElementarySubstructures.lean`, `Types.lean`, `Fraisse.lean`, `Algebra/Field/IsAlgClosed.lean` with the Lefschetz principle), `Mathlib/FieldTheory/AxGrothendieck.lean`. Morley rank and stability are not in Mathlib; they are stated with proofs where the library allows.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
