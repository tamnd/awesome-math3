# G1 Tôpô

Trang này bằng tiếng Anh: [English](../../volumes/G1-topology.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G1

Đại học, năm 2. Trạng thái: đã phát hành. Độ dài: 400 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/g1/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/G1-topology-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/G1-topology-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/G1-topology.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/G1-topology.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [N3 Giải tích thực](../volumes/N3-real-analysis.md), [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md).

Đọc tiếp: [F6 Lý thuyết phạm trù](../volumes/F6-category-theory.md), [F9 Phương pháp forcing](../volumes/F9-forcing.md), [F20 Reverse Mathematics](../volumes/F20-reverse-mathematics.md), [A14 Lattices and Universal Algebra](../volumes/A14-lattices-universal-algebra.md), [N6 Độ đo](../volumes/N6-measure.md), [N10 Hệ động lực](../volumes/N10-dynamical-systems.md), [G4 Đa tạp](../volumes/G4-manifolds.md), [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md), [G7 Đa tạp đại số](../volumes/G7-algebraic-varieties.md), [T5 Trường địa phương](../volumes/T5-local-fields.md).

## Vì sao nên đọc

Continuity, limits and compactness appear in every branch of mathematics. This volume gives you their general setting, so that one proof covers the real line, spaces of functions and the spaces of geometry at the same time, and you learn to see which property of a space makes a theorem true.

**Cột mốc.** Tychonoff's theorem: every product of compact spaces is compact, proved with ultrafilters.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **Counterexamples in Topology** - Lynn Arthur Steen và J. Arthur Seebach, Jr., 1978, sách, Springer-Verlag. A catalogue of topological spaces, from finite spaces to the Stone-Čech compactification, each with the separation, countability, compactness and connectedness properties it has, and charts that compare them.

## Các chương

### Chương 1. Không gian tôpô và cơ sở

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/spaces-and-bases/).

Khái niệm chính: tôpô, không gian tôpô, tập mở trong không gian tôpô, tôpô rời rạc, tôpô thô, tôpô đối hữu hạn, tôpô đối đếm được, không gian Sierpiński và 13 khái niệm khác.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Sur l'opération Ā de l'Analysis Situs](https://eudml.org/doc/213290) - Casimir Kuratowski, 1922, bài báo (miễn phí), Fundamenta Mathematicae. [doi](https://doi.org/10.4064/fm-3-1-182-199). In French. The first part of the author's thesis of 1920. Takes four properties of the closure as axioms and derives results from them; it also shows that closure and complement make at most fourteen sets from one set.
- [On the topological product of paracompact spaces](https://www.ams.org/journals/bull/1947-53-06/S0002-9904-1947-08858-3/) - R. H. Sorgenfrey, 1947, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/S0002-9904-1947-08858-3). Gives the real line with the half-open intervals [a, b) as a basis, and shows that the product of this space with itself is not normal, so a product of two paracompact spaces need not be paracompact.
- [Sur quelques points du calcul fonctionnel](https://doi.org/10.1007/BF03018603) - Maurice Fréchet, 1906, bài báo, Rendiconti del Circolo Matematico di Palermo. In French. Fréchet's thesis, which defines a distance on an abstract set by its properties and so starts the theory of metric spaces.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Ánh xạ liên tục và phép đồng phôi

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/maps-and-homeomorphisms/).

Khái niệm chính: ánh xạ liên tục, phép đồng phôi, phép nhúng, ánh xạ mở, ánh xạ đóng, tôpô đầu, tôpô cuối.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, bài báo (miễn phí), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Sur quelques points du calcul fonctionnel](https://doi.org/10.1007/BF03018603) - Maurice Fréchet, 1906, bài báo, Rendiconti del Circolo Matematico di Palermo. In French. Fréchet's thesis, which defines a distance on an abstract set by its properties and so starts the theory of metric spaces.
- [Les dimensions d'un ensemble abstrait](https://doi.org/10.1007/BF01474158) - Maurice Fréchet, 1910, bài báo, Mathematische Annalen. In French. Calls two sets of an abstract space homeomorphic when a bijection that is continuous in both directions joins them; the first use of the concept beyond Euclidean space.
- [The evolution of the concept of homeomorphism](https://doi.org/10.1016/j.hm.2006.07.006) - Gregory H. Moore, 2007, bài báo, Historia Mathematica. A short history of the word and the concept, from Poincaré's diffeomorphisms of 1895 to Fréchet's bicontinuous bijections of 1910 and Hausdorff's continuous maps of 1914.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Không gian con, tích và thương

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/subspaces-products-quotients/).

Khái niệm chính: tôpô con, tôpô tích, tôpô hộp, tôpô thương, ánh xạ thương, tổng nêm, không gian dán, nhóm tôpô và 1 khái niệm khác.

- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Der Census räumlicher Complexe, oder Verallgemeinerung des Euler'schen Satzes von den Polyëdern](https://eudml.org/doc/135737) - Johann Benedict Listing, 1862, bài báo (miễn phí), Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen. In German. A generalization of Euler's formula for polyhedra to complexes in space, one of the first works of topology. It contains the one-sided band that Möbius described at the same time.
- [Über die Bestimmung des Inhaltes eines Polyëders](http://sites.mathdoc.fr/cgi-bin/oeitem?id=OE_MOBIUS__2_473_0) - August Ferdinand Möbius, 1865, bài báo (miễn phí), Berichte über die Verhandlungen der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig, Mathematisch-physische Classe. In German. On the determination of the volume of a polyhedron. It contains Möbius's printed description of the surface with one side that carries his name. Reprinted in his Gesammelte Werke, volume 2, pages 473 to 512.
- [Über die topologische Erweiterung von Räumen](https://eudml.org/doc/159396) - Andrey Tychonoff, 1930, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01782364). In German. On the topological extension of spaces. Tychonoff names the completely regular spaces, takes products of any family of copies of the closed interval, and proves such a product compact, the first case of the theorem that carries his name.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Tính liên thông và liên thông đường

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/connected-spaces/).

Khái niệm chính: không gian liên thông, thành phần liên thông, tựa thành phần, không gian liên thông đường, thành phần liên thông đường, liên thông địa phương, liên thông đường địa phương.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Sur les ensembles connexes](https://doi.org/10.4064/fm-2-1-206-255) - Bronisław Knaster và Kazimierz Kuratowski, 1921, bài báo (miễn phí), Fundamenta Mathematicae. In French. The first long study of connected sets for their own sake, with components and cut points. It contains a connected set of the plane that becomes totally disconnected when one point is removed, now called the Knaster-Kuratowski fan.
- [Curves in Non-Metrical Analysis Situs with an Application in the Calculus of Variations](https://doi.org/10.2307/2369995) - N. J. Lennes, 1911, bài báo, American Journal of Mathematics. A study of curves in the plane without a distance. It defines a connected set as one that is not the union of two nonempty sets of which neither contains a limit point of the other, which is the definition used today.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Tính compact

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/compact-spaces/).

Khái niệm chính: không gian compact, không gian Hausdorff, compact theo điểm tụ, compact đếm được, compact địa phương, compact hóa một điểm, ánh xạ riêng.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Über die Metrisation der im Kleinen kompakten topologischen Räume](https://eudml.org/doc/159072) - Paul Alexandroff, 1924, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01448011). In German. On the metrization of locally compact spaces. The one-point compactification, also called the Alexandroff compactification, carries his name after this paper.
- [Zur Theorie der topologischen Räume](https://eudml.org/doc/159069) - Paul Alexandroff và Paul Urysohn, 1924, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01448008). In German. On the theory of topological spaces. The paper defines bicompact spaces, those in which every open cover has a finite subcover, the compact spaces of today. Tychonoff cites it for this definition in 1935.
- [Sur quelques points du calcul fonctionnel](https://doi.org/10.1007/BF03018603) - Maurice Fréchet, 1906, bài báo, Rendiconti del Circolo Matematico di Palermo. In French. Fréchet's thesis, which defines a distance on an abstract set by its properties and so starts the theory of metric spaces.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Các tiên đề đếm được và tiên đề tách

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/countability-separation/).

Khái niệm chính: không gian thỏa tiên đề đếm được thứ nhất, không gian thỏa tiên đề đếm được thứ hai, không gian Lindelöf, không gian T_0, không gian T_1, không gian chính quy, không gian chuẩn tắc, mặt phẳng Moore.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- **Counterexamples in Topology** - Lynn Arthur Steen và J. Arthur Seebach, Jr., 1978, sách, Springer-Verlag. A catalogue of topological spaces, from finite spaces to the Stone-Čech compactification, each with the separation, countability, compactness and connectedness properties it has, and charts that compare them.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Concerning normal and completely normal spaces](https://www.ams.org/journals/bull/1937-43-10/S0002-9904-1937-06622-5/) - F. Burton Jones, 1937, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/S0002-9904-1937-06622-5). Proves that a separable normal space has no closed discrete subset as large as the continuum when 2 to the power aleph-one exceeds 2 to the power aleph-null, and from this that a separable normal Moore space is then metrizable. The counting argument is now called Jones's lemma.
- [On the topological product of paracompact spaces](https://www.ams.org/journals/bull/1947-53-06/S0002-9904-1947-08858-3/) - R. H. Sorgenfrey, 1947, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/S0002-9904-1947-08858-3). Gives the real line with the half-open intervals [a, b) as a basis, and shows that the product of this space with itself is not normal, so a product of two paracompact spaces need not be paracompact.
- **Sur quelques points de la théorie des ensembles** - Ernst Lindelöf, 1903, bài báo, Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. A short note on point sets in Euclidean space. It shows that every family of open sets has a countable subfamily with the same union, the result that later gave the name Lindelöf space.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Bổ đề Urysohn và định lý mở rộng Tietze

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/urysohn-tietze/).

Khái niệm chính: không gian chính quy hoàn toàn, phân hoạch đơn vị, giá, đa tạp tôpô.

- **Counterexamples in Topology** - Lynn Arthur Steen và J. Arthur Seebach, Jr., 1978, sách, Springer-Verlag. A catalogue of topological spaces, from finite spaces to the Stone-Čech compactification, each with the separation, countability, compactness and connectedness properties it has, and charts that compare them.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Über die Mächtigkeit der zusammenhängenden Mengen](https://eudml.org/doc/159111) - Paul Urysohn, 1925, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01208659). In German. On the cardinality of connected sets. The paper proves the lemma on normal spaces that now carries Urysohn's name, and uses completely regular spaces without a name for them. It appeared after Urysohn's death in August 1924.
- [Über die topologische Erweiterung von Räumen](https://eudml.org/doc/159396) - Andrey Tychonoff, 1930, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01782364). In German. On the topological extension of spaces. Tychonoff names the completely regular spaces, takes products of any family of copies of the closed interval, and proves such a product compact, the first case of the theorem that carries his name.
- [Über Funktionen, die auf einer abgeschlossenen Menge stetig sind](https://doi.org/10.1515/crll.1915.145.9) - Heinrich Tietze, 1915, bài báo, Journal für die reine und angewandte Mathematik. In German. Proves that a continuous real function on a closed set of a metric space extends to a continuous function on the whole space, with the same bounds when it is bounded. Brouwer and Lebesgue had proved special cases in Euclidean space.
- [On two problems of Urysohn](https://doi.org/10.2307/1969089) - Edwin Hewitt, 1946, bài báo, Annals of Mathematics. Answers two questions of Urysohn's paper of 1925. Hewitt builds regular spaces on which each continuous real function is constant, so regular spaces need not be completely regular, and a countable connected space in which two points have disjoint closed neighbourhoods.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Bộ lọc và lưới

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/filters-nets/).

Khái niệm chính: không gian dãy, tập định hướng, lưới, lưới con, điểm tụ, cơ sở lọc, bộ lọc lân cận, sự hội tụ của bộ lọc và 1 khái niệm khác.

- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [A General Theory of Limits](https://archive.org/details/jstor-2370388) - E. H. Moore và H. L. Smith, 1922, bài báo (miễn phí), American Journal of Mathematics. [doi](https://doi.org/10.2307/2370388). The paper defines limits along a directed system of indices, the Moore-Smith sequences now called nets, and shows that the limits of analysis, as the Riemann integral and the sum of a series, are of this form.
- [Théorie des filtres](http://gallica.bnf.fr/ark:/12148/bpt6k3157c/f594.image) - Henri Cartan, 1937, bài báo (miễn phí), Comptes Rendus de l'Académie des Sciences de Paris. In French. The first of two short notes; the second, "Filtres et ultrafiltres", is on pages 777-779 of the same volume. The notes define filters and ultrafilters on a set, the convergence of a filter in a topological space, and characterize compact spaces by the convergence of ultrafilters.
- [Note on Convergence in Topology](https://doi.org/10.2307/3028991) - Richard Arens, 1950, bài báo, Mathematics Magazine. A note on the use of sequences in topology. It gives a countable space, now called the Arens space, in which sequences find the closed sets although a point has no countable neighbourhood basis.
- [Convergence in topology](https://doi.org/10.1215/S0012-7094-50-01726-1) - John L. Kelley, 1950, bài báo, Duke Mathematical Journal. The paper gives the definition of a subnet that this handbook uses, introduces universal nets, and proves that each net has a universal subnet.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Định lý Tychonoff

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/tychonoff/).

Khái niệm chính: khối lập phương Cantor, compact hóa Stone-Čech.

- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Über die topologische Erweiterung von Räumen](https://eudml.org/doc/159396) - Andrey Tychonoff, 1930, bài báo (miễn phí), Mathematische Annalen. [doi](https://doi.org/10.1007/BF01782364). In German. On the topological extension of spaces. Tychonoff names the completely regular spaces, takes products of any family of copies of the closed interval, and proves such a product compact, the first case of the theorem that carries his name.
- [Über einen Funktionenraum](https://doi.org/10.1007/BF01472255) - Andrey Tychonoff, 1935, bài báo (miễn phí), Mathematische Annalen. In German. On a function space. A short paper in which Tychonoff says that the proof of his paper of 1930 shows that any product of compact spaces is compact.
- [Théorie des filtres](http://gallica.bnf.fr/ark:/12148/bpt6k3157c/f594.image) - Henri Cartan, 1937, bài báo (miễn phí), Comptes Rendus de l'Académie des Sciences de Paris. In French. The first of two short notes; the second, "Filtres et ultrafiltres", is on pages 777-779 of the same volume. The notes define filters and ultrafilters on a set, the convergence of a filter in a topological space, and characterize compact spaces by the convergence of ultrafilters.
- [Applications of the theory of Boolean rings to general topology](https://doi.org/10.1090/S0002-9947-1937-1501905-7) - Marshall H. Stone, 1937, bài báo (miễn phí), Transactions of the American Mathematical Society. Studies the rings of continuous functions on compact spaces, and proves that an algebra of continuous functions that contains the constants and separates points is dense, the first form of the Stone-Weierstrass theorem.
- [Ordered sets, complexes and the problem of compactification](https://doi.org/10.1073/pnas.25.6.296) - James W. Alexander, 1939, bài báo (miễn phí), Proceedings of the National Academy of Sciences. A short note that contains the subbase lemma, that a space is compact when each cover by sets of a subbase has a finite subcover.
- [The Tychonoff product theorem implies the axiom of choice](https://doi.org/10.4064/fm-37-1-75-76) - John L. Kelley, 1950, bài báo (miễn phí), Fundamenta Mathematicae. A two-page note. From a family of nonempty sets it builds compact spaces whose product, if compact, holds a choice function.
- [On bicompact spaces](https://doi.org/10.2307/1968839) - Eduard Čech, 1937, bài báo, Annals of Mathematics. Čech builds, for each completely regular space, the compact space now called its Stone-Čech compactification, and gives a proof that any product of compact spaces is compact.
- [Convergence in topology](https://doi.org/10.1215/S0012-7094-50-01726-1) - John L. Kelley, 1950, bài báo, Duke Mathematical Journal. The paper gives the definition of a subnet that this handbook uses, introduces universal nets, and proves that each net has a universal subnet.
- [A colour problem for infinite graphs and a problem in the theory of relations](https://doi.org/10.1016/s1385-7258(51)50053-7) - N. G. de Bruijn và Paul Erdős, 1951, bài báo, Indagationes Mathematicae (Proceedings). An infinite graph can be coloured with k colours when each of its finite subgraphs can.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Các định lý mêtric hóa

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/metrization/).

Khái niệm chính: không gian khả mêtric, họ hữu hạn địa phương, không gian paracompact, σ-hữu hạn địa phương.

- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Zum Metrisationsproblem](https://doi.org/10.1007/BF01208661) - Paul Urysohn, 1925, bài báo (miễn phí), Mathematische Annalen. In German. On the metrization problem. Published after Urysohn's death in 1924. It proves that a normal second countable space embeds in the Hilbert cube, and so is metrizable.
- [Über einen Metrisationssatz von P. Urysohn](https://doi.org/10.1007/BF01206602) - Andrey Tychonoff, 1926, bài báo (miễn phí), Mathematische Annalen. In German. On a metrization theorem of P. Urysohn. Tychonoff shows that Urysohn's theorem holds for regular second countable spaces, because such spaces are normal.
- [Une généralisation des espaces compacts](https://www.numdam.org/volume/JMPA_1944_9_23_/) - Jean Dieudonné, 1944, bài báo (miễn phí), Journal de Mathématiques Pures et Appliquées. In French. A generalization of compact spaces. Dieudonné defines the paracompact spaces and proves that a paracompact Hausdorff space is normal.
- [Paracompactness and product spaces](https://doi.org/10.1090/S0002-9904-1948-09118-2) - Arthur H. Stone, 1948, bài báo (miễn phí), Bulletin of the American Mathematical Society. Proves that each metric space is paracompact, and that a Hausdorff space is paracompact exactly when each open cover has an open star refinement.
- [Metrization of topological spaces](https://doi.org/10.4153/CJM-1951-022-3) - R. H. Bing, 1951, bài báo (miễn phí), Canadian Journal of Mathematics. A regular space is metrizable exactly when it has a sigma-discrete basis. Found at the same time as the theorem of Nagata and Smirnov.
- [A new proof that metric spaces are paracompact](https://doi.org/10.1090/S0002-9939-1969-0236876-3) - Mary Ellen Rudin, 1969, bài báo (miễn phí), Proceedings of the American Mathematical Society. A one-page proof of A. H. Stone's theorem, with a well-ordering of the cover and balls of radius 1/2^n.
- **On a necessary and sufficient condition of metrizability** - Jun-iti Nagata, 1950, bài báo, Journal of the Institute of Polytechnics, Osaka City University, Series A. A regular space is metrizable exactly when it has a sigma-locally finite basis.
- **On metrization of topological spaces** - Yu. M. Smirnov, 1951, bài báo, Uspekhi Matematicheskikh Nauk. In Russian; translated as American Mathematical Society Translation 91 (1953). It proves that a paracompact Hausdorff space that is locally metrizable is metrizable.
- **A necessary and sufficient condition for metrizability of a topological space** - Yu. M. Smirnov, 1951, bài báo, Doklady Akademii Nauk SSSR. In Russian. A regular space is metrizable exactly when it has a sigma-locally finite basis, found at the same time as Nagata.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Không gian mêtric đầy đủ và định lý phạm trù Baire

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/complete-baire/).

Khái niệm chính: không gian khả mêtric đầy đủ, không gian Ba Lan, không gian Baire của các dãy, không gian đều, lân cận đều, bộ lọc Cauchy.

- **Sur les espaces à structure uniforme et sur la topologie générale** - André Weil, 1937, sách, Hermann. In French. On spaces with a uniform structure and on general topology. The first definition of a uniform space, and proofs for uniform spaces of results that were known before only for metric spaces.
- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- [Classical Descriptive Set Theory](https://doi.org/10.1007/978-1-4612-4190-4) - Alexander S. Kechris, 1995, sách, Springer. The standard text on the Borel and analytic sets of complete separable metric spaces. Its first chapter proves that each uncountable closed set contains a copy of the Cantor set, and the theorem of Cantor and Bendixson.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- **Sur les ensembles de la première classe et les espaces abstraits** - Paul Alexandroff, 1924, bài báo (miễn phí), Comptes Rendus de l'Académie des Sciences de Paris. In French. On the sets of the first class and abstract spaces. Alexandroff shows that a G-delta subset of a complete separable metric space is homeomorphic to a complete metric space.
- [Die Mengen G_δ in vollständigen Räumen](https://doi.org/10.4064/fm-6-1-146-148) - Felix Hausdorff, 1924, bài báo (miễn phí), Fundamenta Mathematicae. In German. The sets G-delta in complete spaces. Hausdorff proves, with no separability assumption, that a G-delta subset of a complete metric space carries an equivalent complete metric.
- [75 lat nazwy „przestrzeń polska”](https://doi.org/10.14708/am.v18i1.7321) - Lech Maligranda và Małgorzata Terepeta, 2024, bài báo (miễn phí), Antiquitates Mathematicae. In Polish. 75 years of the name Polish space. The authors trace the name to Roger Godement of the Bourbaki group in 1949, and find its first use in print in Bourbaki's Topologie générale of 1958.
- [Sur les fonctions de variables réelles](https://doi.org/10.1007/BF02419243) - René Baire, 1899, bài báo, Annali di Matematica Pura ed Applicata. The thesis of Baire. It classifies the functions that are limits of continuous functions and proves that such a limit is continuous at the points of a dense set, which applies to each derivative.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 12. Không gian hàm và tôpô compact-mở

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g1/function-spaces/).

Khái niệm chính: tôpô hội tụ điểm, tôpô hội tụ compact, tôpô compact-mở, ánh xạ lấy giá trị, đồng luân.

- **General Topology** - Ryszard Engelking, 1989, sách, Heldermann Verlag. The revised and completed edition of a reference work on general topology, translated from the Polish by the author. Theorem 6.1.23 is the Šura-Bura lemma, that components and quasi-components agree in a compact Hausdorff space.
- **Topology** - James R. Munkres, 2000, sách, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [On topologies for function spaces](https://doi.org/10.1090/S0002-9904-1945-08370-0) - Ralph H. Fox, 1945, bài báo (miễn phí), Bulletin of the American Mathematical Society. Introduces the compact-open topology on spaces of continuous maps, and studies it with a view to homotopy, where a homotopy becomes a path in a space of maps.
- **Le curve limiti di una varietà data di curve** - Giulio Ascoli, 1884, bài báo, Atti della R. Accademia dei Lincei, Memorie della Classe di Scienze Fisiche, Matematiche e Naturali. In Italian. Defines the equal continuity of a family of curves, and proves that a bounded family of functions with this property has a uniformly convergent subsequence. The volume is dated 1883-84.
- **Sulle funzioni di linee** - Cesare Arzelà, 1895, bài báo, Memorie della R. Accademia delle Scienze dell'Istituto di Bologna. In Italian. Read on 16 December 1894. Proves that a family of continuous functions on an interval has the property that each sequence in it has a uniformly convergent subsequence exactly when it is bounded and equicontinuous. The volume is dated 1895-96; offprints carry the pages 55-74.
- [Sur les fonctions de variables réelles](https://doi.org/10.1007/BF02419243) - René Baire, 1899, bài báo, Annali di Matematica Pura ed Applicata. The thesis of Baire. It classifies the functions that are limits of continuous functions and proves that such a limit is continuous at the points of a dense set, which applies to each derivative.
- [A topology for spaces of transformations](https://doi.org/10.2307/1969087) - Richard F. Arens, 1946, bài báo, Annals of Mathematics (2). Studies the compact-open topology under the name k-topology. For a locally compact space it shows that evaluation is jointly continuous, and that the k-topology is the coarsest topology with this property.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [18.901 Introduction to Topology](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/) - MIT OpenCourseWare, James Munkres, Fall 2004, bài giảng, bài tập (miễn phí). Lecture notes and problem sets on point-set topology, with connectedness, compactness, countability and separation axioms, taught by Munkres, the author of the textbook Topology.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Kazimierz Kuratowski](https://mathshistory.st-andrews.ac.uk/Biographies/Kuratowski/) - 1896 đến 1980, Topology and set theory. Defined a topological space by closure axioms, treated a function as a set of ordered pairs, wrote Topologie, and proved that a graph is planar when it has no subgraph homeomorphic to K5 or K3,3. Các tập: [F3](../volumes/F3-set-theory.md), [F14](../volumes/F14-monoidal-categories.md), [N3](../volumes/N3-real-analysis.md), [G1](../volumes/G1-topology.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md). Số công trình được trích dẫn: 6.
- [Gregory H. Moore](https://russell.humanities.mcmaster.ca/our-work/collected-papers/) - History of logic and set theory. Wrote the history of Zermelo's axiom of choice that the set theory volume cites, and papers on the history of the axioms of linear algebra, of homeomorphism and of open and closed sets. Các tập: [F3](../volumes/F3-set-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N3](../volumes/N3-real-analysis.md), [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 5.
- **Andrey Tychonoff** - Các tập: [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 4.
- **Paul Alexandroff** - Các tập: [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 3.
- **Paul Urysohn** - Các tập: [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 3.
- [Felix Hausdorff](https://mathshistory.st-andrews.ac.uk/Biographies/Hausdorff/) - 1868 đến 1942, Set theory, topology and measure theory. Defined topological and metric spaces in the Grundzüge der Mengenlehre, and introduced the Hausdorff measure and dimension that the measure and geometric measure volumes use. Các tập: [F3](../volumes/F3-set-theory.md), [F9](../volumes/F9-forcing.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md), [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md) và 5 tập khác. Số công trình được trích dẫn: 7.
- **John L. Kelley** - Các tập: [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 2.
- **Maurice Fréchet** - Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md), [N7](../volumes/N7-functional-analysis.md), [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 6.
- **Richard F. Arens** - Các tập: [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 2.
- **Yu. M. Smirnov** - Các tập: [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [75 lat nazwy „przestrzeń polska”](https://doi.org/10.14708/am.v18i1.7321) - Lech Maligranda và Małgorzata Terepeta, 2024, bài báo (miễn phí), Antiquitates Mathematicae. In Polish. 75 years of the name Polish space. The authors trace the name to Roger Godement of the Bourbaki group in 1949, and find its first use in print in Bourbaki's Topologie générale of 1958.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology` (`Separation`, `Compactness`, `Connected`, `Metrizable`, `UrysohnsLemma.lean`, `TietzeExtension.lean`, `Baire`, `CompactOpen.lean`, `UniformSpace`), `Mathlib/Order/Filter` (`Ultrafilter`). Tychonoff's theorem is `isCompact_univ_pi` in `Mathlib/Topology/Compactness`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
