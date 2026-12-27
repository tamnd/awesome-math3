# G5 Algebraic Topology

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G5

Undergraduate, year 3. Status: released. Size: 500 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/g5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/G5-algebraic-topology.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/G5-algebraic-topology.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G5-algebraic-topology-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G5-algebraic-topology-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [G1 Topology](../volumes/G1-topology.md), [A4 Rings](../volumes/A4-rings.md).

Read next: [F11 Homotopy Type Theory](../volumes/F11-homotopy-type-theory.md), [N25 Differential and Difference Equations in the Complex Domain](../volumes/N25-differential-difference-equations-complex-domain.md), [G6 Riemann Surfaces](../volumes/G6-riemann-surfaces.md), [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md), [G9 Differential Topology](../volumes/G9-differential-topology.md), [G10 Homotopy Theory](../volumes/G10-homotopy-theory.md), [G12 Lie Groups](../volumes/G12-lie-groups.md), [G16 Symplectic Geometry](../volumes/G16-symplectic-geometry.md), [G17 Geometric Group Theory](../volumes/G17-geometric-group-theory.md), [G27 Dimension and Continua](../volumes/G27-dimension-and-continua.md), [D10 Structural Graph Theory](../volumes/D10-structural-graph-theory.md), [D23 Incidence Geometry and the Polynomial Method](../volumes/D23-polynomial-method.md), [C30 Topological Data Analysis](../volumes/C30-topological-data-analysis.md).

## Why read it

How do you prove that a sphere is not a torus, or that every continuous map of a disc to itself has a fixed point? You attach algebra to spaces: groups that do not change when the space is deformed. This volume builds the fundamental group, covering spaces, homology and cohomology, and you will compute them for the spaces of the rest of mathematics.

**Milestone.** Poincaré duality for closed oriented manifolds: cap product with the fundamental class gives an isomorphism from H^k(M) to H_{n-k}(M).

## Start here

The books that most chapters of this volume cite.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Classical Topology and Combinatorial Group Theory](https://doi.org/10.1007/978-1-4612-4372-4) - John Stillwell, 1993, book, Springer. Fundamental groups, free products, surfaces, knots and the word problem, taught with the history of each idea.
- **Topology** - James R. Munkres, 2000, book, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Algebraic Topology: A First Course](https://doi.org/10.1007/978-1-4612-4180-5) - William Fulton, 1995, book, Springer New York. A first course in topology that starts with calculus in the plane. Its first part studies closed and exact forms on plane sets, line integrals and winding numbers, and uses them for the fundamental theorem of algebra and the Jordan curve theorem.

## Chapters

### 1. Homotopy and homotopy equivalence

[Read the chapter online](https://math3.tamnd.com/read/g5/homotopy/).

Key ideas: homotopy relative to a subspace, homotopy class, nullhomotopic map, homotopy equivalence, homotopy type, contractible space, retraction onto a subspace, deformation retraction and 7 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Topology** - James R. Munkres, 2000, book, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Algebraic Topology of Finite Topological Spaces and Applications](https://doi.org/10.1007/978-3-642-22003-6) - Jonathan A. Barmak, 2011, book, Springer. A book on finite spaces. Chapter 1 gives the order of a finite space, beat points, cores and the theorem of Stong; Chapter 4 studies collapses of finite spaces and simplicial complexes.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Finite topological spaces](https://doi.org/10.1090/S0002-9947-1966-0195042-2) - R. E. Stong, 1966, article (free), Transactions of the American Mathematical Society. Studies finite T0 spaces as partial orders, defines the core of a finite space by the removal of points that are now called beat points, and proves that two finite T0 spaces have the same homotopy type exactly when their cores are homeomorphic.
- [Über Abbildung von Mannigfaltigkeiten](https://doi.org/10.1007/BF01456931) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Defines the degree of a continuous map between manifolds, and proves that each continuous map of a closed ball of R^n into itself has a fixed point.
- **Beiträge zur Topologie der Deformationen. I. Höherdimensionale Homotopiegruppen** - Witold Hurewicz, 1935, article, Proceedings of the Koninklijke Akademie van Wetenschappen te Amsterdam. In German. Defines the homotopy groups of all dimensions and proves that they are abelian above dimension 1. The first of four notes on the topology of deformations; the later notes introduce homotopy type.
- [Singular homology groups and homotopy groups of finite topological spaces](https://doi.org/10.1215/S0012-7094-66-03352-7) - Michael C. McCord, 1966, article, Duke Mathematical Journal. Proves that for each finite simplicial complex there is a finite space, the space of its faces, with a weak homotopy equivalence from the complex to it, and the converse. So finite spaces have the singular homology of all finite polyhedra.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. The fundamental group

[Read the chapter online](https://math3.tamnd.com/read/g5/fundamental-group/).

Key ideas: loop at a point, path homotopy, fundamental group, change of basepoint, simply connected space, induced homomorphism, degree of a loop.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Algebraic Topology: A First Course](https://doi.org/10.1007/978-1-4612-4180-5) - William Fulton, 1995, book, Springer New York. A first course in topology that starts with calculus in the plane. Its first part studies closed and exact forms on plane sets, line integrals and winding numbers, and uses them for the fundamental theorem of algebra and the Jordan curve theorem.
- **Topology** - James R. Munkres, 2000, book, Prentice Hall. A first course in general topology, with a chapter on compact spaces, the finite intersection property and the theorem of Tychonoff, followed by an introduction to algebraic topology.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Drei Sätze über die n-dimensionale euklidische Sphäre](https://doi.org/10.4064/fm-20-1-177-190) - Karol Borsuk, 1933, article (free), Fundamenta Mathematicae. In German. Proves that each map of the sphere S^n to R^n takes the same value at two antipodal points, the theorem that Ulam had conjectured, and that a cover of S^n by n + 1 closed sets has a set that contains two antipodal points.
- [Cinquième complément à l'Analysis situs](https://doi.org/10.1007/BF03014091) - Henri Poincaré, 1904, article, Rendiconti del Circolo Matematico di Palermo. In French. Builds a manifold of dimension 3 with the homology of the sphere and a fundamental group that is not trivial, and asks whether a simply connected closed manifold of dimension 3 is a sphere.
- [Über Abbildung von Mannigfaltigkeiten](https://doi.org/10.1007/BF01456931) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Defines the degree of a continuous map between manifolds, and proves that each continuous map of a closed ball of R^n into itself has a fixed point.
- **Beiträge zur Topologie der Deformationen. I. Höherdimensionale Homotopiegruppen** - Witold Hurewicz, 1935, article, Proceedings of the Koninklijke Akademie van Wetenschappen te Amsterdam. In German. Defines the homotopy groups of all dimensions and proves that they are abelian above dimension 1. The first of four notes on the topology of deformations; the later notes introduce homotopy type.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. The Seifert-van Kampen theorem

[Read the chapter online](https://math3.tamnd.com/read/g5/van-kampen/).

Key ideas: free product, amalgamated free product, Seifert-van Kampen theorem, topological graph, maximal tree of a graph, bouquet of circles, attaching a cell.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Trees](https://doi.org/10.1007/978-3-642-61856-7) - Jean-Pierre Serre, 1980, book, Springer. Translated from the French by John Stillwell. Amalgamated products and their actions on trees. Chapter I proves that SL(2, Z) is the amalgam of Z/4 and Z/6 over Z/2.
- [Classical Topology and Combinatorial Group Theory](https://doi.org/10.1007/978-1-4612-4372-4) - John Stillwell, 1993, book, Springer. Fundamental groups, free products, surfaces, knots and the word problem, taught with the history of each idea.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Über unendliche diskontinuierliche Gruppen](https://doi.org/10.1007/BF01456932) - Max Dehn, 1911, article, Mathematische Annalen. In German. Poses the word problem, the conjugacy problem and the isomorphism problem for groups given by generators and relations.
- **Om regning med ikke-kommutative faktorer og dens anvendelse i gruppeteorien** - Jakob Nielsen, 1921, article, Matematisk Tidsskrift B. In Danish. Proves that each finitely generated subgroup of a free group is free, by a reduction process on its generators.
- [Die Untergruppen der freien Gruppen](https://doi.org/10.1007/BF02952517) - Otto Schreier, 1927, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Proves that a subgroup of a free group is free. The proof writes generators of a subgroup from generators of the group and a set of coset representatives, the lemma of Schreier used in Chapter 6 of A3.
- **Konstruktion dreidimensionaler geschlossener Räume** - Herbert Seifert, 1931, article, Berichte über die Verhandlungen der Sächsischen Akademie der Wissenschaften zu Leipzig, Mathematisch-Physische Klasse. In German. Builds closed 3-manifolds by gluing, and computes their fundamental groups from the groups of the pieces. Its gluing rule for groups is the theorem of Seifert and van Kampen for a union of two complexes.
- [On the connection between the fundamental groups of some related spaces](https://doi.org/10.2307/2371129) - Egbert R. van Kampen, 1933, article, American Journal of Mathematics. Gives the fundamental group of a union of two spaces whose intersection need not be connected, in the language of generators and relations.
- [Groupoids and van Kampen's theorem](https://doi.org/10.1112/plms/s3-17.3.385) - Ronald Brown, 1967, article, Proceedings of the London Mathematical Society (3). Replaces the fundamental group by the fundamental groupoid on a set of base points, and proves a van Kampen theorem for a union whose intersection has more than one path component. The fundamental group of the circle follows from it.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Covering spaces

[Read the chapter online](https://math3.tamnd.com/read/g5/covering-spaces/).

Key ideas: covering space, covering map, evenly covered, lift of a map, homotopy lifting property, path lifting property, lifting criterion, deck transformation and 5 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Classical Topology and Combinatorial Group Theory](https://doi.org/10.1007/978-1-4612-4372-4) - John Stillwell, 1993, book, Springer. Fundamental groups, free products, surfaces, knots and the word problem, taught with the history of each idea.
- [Algebraic Topology: A First Course](https://doi.org/10.1007/978-1-4612-4180-5) - William Fulton, 1995, book, Springer New York. A first course in topology that starts with calculus in the plane. Its first part studies closed and exact forms on plane sets, line integrals and winding numbers, and uses them for the fundamental theorem of algebra and the Jordan curve theorem.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Über die topologischen Invarianten mehrdimensionaler Mannigfaltigkeiten](https://doi.org/10.1007/BF01736688) - Heinrich Tietze, 1908, article, Monatshefte für Mathematik und Physik. In German. Introduces the lens spaces and the Tietze transformations of presentations, and asks whether the fundamental group determines a manifold of dimension 3.
- **Om regning med ikke-kommutative faktorer og dens anvendelse i gruppeteorien** - Jakob Nielsen, 1921, article, Matematisk Tidsskrift B. In Danish. Proves that each finitely generated subgroup of a free group is free, by a reduction process on its generators.
- [Theorie der Zöpfe](https://doi.org/10.1007/BF02950718) - Emil Artin, 1925, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Introduces the braid groups.
- [Die Untergruppen der freien Gruppen](https://doi.org/10.1007/BF02952517) - Otto Schreier, 1927, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Proves that a subgroup of a free group is free. The proof writes generators of a subgroup from generators of the group and a set of coset representatives, the lemma of Schreier used in Chapter 6 of A3.
- [Homotopieringe und Linsenräume](https://doi.org/10.1007/BF02940717) - Kurt Reidemeister, 1935, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Classifies the lens spaces up to combinatorial equivalence by a torsion invariant, and so finds manifolds with the same homotopy type that are not equivalent.
- [Subgroups of finite index in free groups](https://doi.org/10.4153/CJM-1949-017-2) - Marshall Hall Jr., 1949, article, Canadian Journal of Mathematics. Gives the recursion for the number of subgroups of index n in a free group of finite rank, by counting the transitive actions on n points.
- [Topology of finite graphs](https://doi.org/10.1007/BF02095993) - John R. Stallings, 1983, article, Inventiones Mathematicae. Studies the subgroups of free groups by maps of finite graphs, introduces the folding of graphs, and reproves the theorems of Howson and Marshall Hall.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. CW complexes and the classification of surfaces

[Read the chapter online](https://math3.tamnd.com/read/g5/cw-complexes-surfaces/).

Key ideas: CW complex, n-skeleton of a CW complex, characteristic map, attaching map, subcomplex of a CW complex, complex projective space, closed manifold, Klein bottle and 3 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Vorlesungen über Topologie. I: Flächentopologie** - Béla Kerékjártó, 1923, book, Springer. In German. The first book on topology, on the topology of surfaces. It classifies the closed surfaces and also the open surfaces, by their ends.
- [Geometric Topology in Dimensions 2 and 3](https://doi.org/10.1007/978-1-4612-9906-6) - Edwin E. Moise, 1977, book, Springer. Proves the Schoenflies theorem and the triangulation of surfaces (Radó's theorem) in Sections 8 to 10, and the triangulation of 3-manifolds.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Classical Topology and Combinatorial Group Theory](https://doi.org/10.1007/978-1-4612-4372-4) - John Stillwell, 1993, book, Springer. Fundamental groups, free products, surfaces, knots and the word problem, taught with the history of each idea.
- [Theorie der Abel'schen Functionen](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1857, article (free), Journal für die reine und angewandte Mathematik. [doi](https://doi.org/10.1515/crll.1857.54.115). In German. The theory of Abelian functions on Riemann surfaces. It counts the cuts that make a surface simply connected, the order of connectivity, which is twice the genus for a closed surface. Reprinted in his Gesammelte mathematische Werke, pages 88 to 144.
- [Der Census räumlicher Complexe, oder Verallgemeinerung des Euler'schen Satzes von den Polyëdern](https://eudml.org/doc/135737) - Johann Benedict Listing, 1862, article (free), Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen. In German. A generalization of Euler's formula for polyhedra to complexes in space, one of the first works of topology. It contains the one-sided band that Möbius described at the same time.
- **Theorie der elementaren Verwandtschaft** - August Ferdinand Möbius, 1863, article (free), Berichte über die Verhandlungen der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig, Mathematisch-physische Classe. In German. On the elementary relationship of figures. It shows that each closed orientable surface in space is related in this sense to a sphere with a number of handles. Reprinted in his Gesammelte Werke, volume 2, pages 433 to 471.
- **Analysis situs** - Max Dehn and Poul Heegaard, 1907, chapter (free), Encyklopädie der mathematischen Wissenschaften mit Einschluss ihrer Anwendungen, Band III, Teil 1, Hälfte 1. In German. A survey of topology for the encyclopedia of Klein. It builds complexes from cells, states the classification of closed surfaces, and gives a normal form for the polygon of a surface by cutting and pasting.
- **Über den Begriff der Riemannschen Fläche** - Tibor Radó, 1925, article (free), Acta Litterarum ac Scientiarum Regiae Universitatis Hungaricae Francisco-Josephinae, Sectio Scientiarum Mathematicarum. In German. Proves that every surface, in particular every Riemann surface, has a triangulation.
- [Combinatorial homotopy. I](https://doi.org/10.1090/S0002-9904-1949-09175-9) - J. H. C. Whitehead, 1949, article (free), Bulletin of the American Mathematical Society. Defines the CW complexes, with the closure finite and weak topology conditions that give them their name, and proves that a map between them that induces isomorphisms on all homotopy groups is a homotopy equivalence.
- [Orientability of hypersurfaces in R^n](https://doi.org/10.1090/S0002-9939-1969-0245026-9) - Hans Samelson, 1969, article (free), Proceedings of the American Mathematical Society. A two-page note that proves that each hypersurface of R^n that is a closed subset is orientable.
- [Systems of circuits on two-dimensional manifolds](https://doi.org/10.2307/1968030) - Henry R. Brahana, 1921, article, Annals of Mathematics. Gives the first complete proof of the classification of closed surfaces that are given by polygons, by the reduction of a word to a normal form, with the Betti numbers and the torsion coefficients as invariants.
- [The Jordan-Schönflies theorem and the classification of surfaces](https://doi.org/10.2307/2324180) - Carsten Thomassen, 1992, article, The American Mathematical Monthly. A short proof of the Jordan-Schönflies theorem, of the triangulation of surfaces, and of the classification of closed surfaces, with graph theory.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Simplicial and singular homology

[Read the chapter online](https://math3.tamnd.com/read/g5/singular-homology/).

Key ideas: chain complex of abelian groups, boundary homomorphism, homology group of a chain complex, chain map, chain homotopy, standard simplex, simplicial complex, Delta complex and 7 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Foundations of Algebraic Topology** - Samuel Eilenberg and Norman Steenrod, 1952, book, Princeton University Press. The axioms for homology theories. It treats inverse and direct limits of groups and of spaces, and builds Čech homology as an inverse limit over the open covers of a space.
- [A History of Algebraic and Differential Topology, 1900-1960](https://doi.org/10.1007/978-0-8176-4907-4) - Jean Dieudonné, 1989, book, Birkhäuser.
- [Elementa doctrinae solidorum](https://scholarlycommons.pacific.edu/euler-works/230/) - Leonhard Euler, 1758, article (free), Novi Commentarii academiae scientiarum Petropolitanae. In Latin, number E230 in the index of Eneström. States the relation V - E + F = 2 between the numbers of vertices, edges and faces of a polyhedron.
- [Theorie der Abel'schen Functionen](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1857, article (free), Journal für die reine und angewandte Mathematik. [doi](https://doi.org/10.1515/crll.1857.54.115). In German. The theory of Abelian functions on Riemann surfaces. It counts the cuts that make a surface simply connected, the order of connectivity, which is twice the genus for a closed surface. Reprinted in his Gesammelte mathematische Werke, pages 88 to 144.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [A proof of the invariance of certain constants of analysis situs](https://doi.org/10.1090/S0002-9947-1915-1501007-5) - James W. Alexander, 1915, article (free), Transactions of the American Mathematical Society. Proves that the Betti numbers and the torsion coefficients of a simplicial complex depend only on its space.
- [Sopra gli spazi di un numero qualunque di dimensioni](https://doi.org/10.1007/BF02420029) - Enrico Betti, 1871, article, Annali di Matematica Pura ed Applicata (2). In Italian. Defines the orders of connectivity of a space in each dimension, the forerunners of the Betti numbers.
- [Complément à l'Analysis situs](https://doi.org/10.1007/BF03024461) - Henri Poincaré, 1899, article, Rendiconti del Circolo Matematico di Palermo. In French. The first complement; computes the Betti numbers from the incidence matrices of a cutting into cells.
- [Second complément à l'Analysis situs](https://doi.org/10.1112/plms/s1-32.1.277) - Henri Poincaré, 1900, article, Proceedings of the London Mathematical Society. In French. Introduces the torsion coefficients as the invariant factors of the incidence matrices.
- **Ableitung der Elementarteilertheorie aus der Gruppentheorie** - Emmy Noether, 1925, article, Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. A short report of a talk; derives the elementary divisors from the structure of finitely generated abelian groups, the step from Betti numbers to homology groups.
- [Singular homology theory](https://doi.org/10.2307/1969185) - Samuel Eilenberg, 1944, article, Annals of Mathematics (2). Defines singular homology with ordered singular simplices, the definition in use today.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Exact sequences and excision

[Read the chapter online](https://math3.tamnd.com/read/g5/exact-sequences-excision/).

Key ideas: long exact sequence in homology, relative homology group, excision theorem, good pair, barycentric subdivision, Mayer-Vietoris sequence in homology, local homology group, invariance of domain.

- [Cours d'analyse de l'École polytechnique, Tome III: Calcul intégral, équations différentielles](https://gallica.bnf.fr/ark:/12148/bpt6k9665680k) - Camille Jordan, 1887, book (free), Gauthier-Villars, Paris. In French. Pages 587 to 594 state and prove the theorem that a simple closed curve in the plane cuts it into an inside and an outside. In the second edition the proof is in volume 1 (1893), pages 90 to 99.
- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Foundations of Algebraic Topology** - Samuel Eilenberg and Norman Steenrod, 1952, book, Princeton University Press. The axioms for homology theories. It treats inverse and direct limits of groups and of spaces, and builds Čech homology as an inverse limit over the open covers of a space.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Theory on plane curves in non-metrical analysis situs](https://doi.org/10.2307/1986378) - Oswald Veblen, 1905, article (free), Transactions of the American Mathematical Society. A proof of the Jordan curve theorem that was long taken as the first complete one.
- [A proof and extension of the Jordan-Brouwer separation theorem](https://doi.org/10.1090/S0002-9947-1922-1501206-6) - James W. Alexander, 1922, article (free), Transactions of the American Mathematical Society. Proves the separation theorem with homology mod 2, and computes the homology of the complement of a closed set in a sphere from the set itself, the first form of Alexander duality.
- [Beweis der Invarianz der Dimensionenzahl](https://doi.org/10.1007/BF01461154) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Proves that open sets of R^m and R^n are not homeomorphic when m and n differ, the invariance of dimension.
- [Beweis des Jordanschen Satzes für den n-dimensionalen Raum](https://doi.org/10.1007/BF01456847) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Proves that a subset of R^n homeomorphic to the sphere S^(n-1) cuts R^n into two components, with the degree of maps. The issue appeared in September 1911, and the paper is often cited with the year 1912.
- [Beweis der Invarianz des n-dimensionalen Gebiets](https://doi.org/10.1007/BF01456846) - Luitzen Egbertus Jan Brouwer, 1912, article, Mathematische Annalen. In German. Proves that a continuous injective map from an open set of R^n to R^n has an open image, the invariance of domain, with the degree of maps and the separation theorem of the same issue. The issue appeared in September 1911, and the volume is dated 1912.
- [Über abstrakte Topologie](https://doi.org/10.1007/BF02307601) - Walther Mayer, 1929, article, Monatshefte für Mathematik und Physik. In German. Defines homology from abstract chain complexes, and relates the Betti numbers of two complexes, of their union and of their intersection. The second part, Abstrakte Topologie II, is on pages 219-258 of the same volume.
- [Über die Homologiegruppen der Vereinigung zweier Komplexe](https://doi.org/10.1007/BF01696765) - Leopold Vietoris, 1930, article, Monatshefte für Mathematik und Physik. In German. Gives the relation of Mayer for the homology groups of two complexes, their union and their intersection, which later became the exact Mayer-Vietoris sequence.
- [Singular homology groups and homotopy groups of finite topological spaces](https://doi.org/10.1215/S0012-7094-66-03352-7) - Michael C. McCord, 1966, article, Duke Mathematical Journal. Proves that for each finite simplicial complex there is a finite space, the space of its faces, with a weak homotopy equivalence from the complex to it, and the converse. So finite spaces have the singular homology of all finite polyhedra.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. Cellular homology and the Euler characteristic

[Read the chapter online](https://math3.tamnd.com/read/g5/cellular-homology/).

Key ideas: degree of a map of spheres, local degree, cellular chain complex, cellular homology, Euler characteristic of a CW complex, cellular map, cellular approximation theorem.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Topology from the Differentiable Viewpoint** - John W. Milnor, 1965, book, University Press of Virginia. A short book on smooth maps, with a proof of Sard's theorem, the degree modulo 2, Brouwer's fixed point theorem and the theorem of Hopf on the degree. The ISBN is that of the Princeton reprint of 1997.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Elementa doctrinae solidorum](https://scholarlycommons.pacific.edu/euler-works/230/) - Leonhard Euler, 1758, article (free), Novi Commentarii academiae scientiarum Petropolitanae. In Latin, number E230 in the index of Eneström. States the relation V - E + F = 2 between the numbers of vertices, edges and faces of a polyhedron.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [Über die Drehung der Tangenten und Sehnen ebener Kurven](https://www.numdam.org/item/CM_1935__2__50_0/) - Heinz Hopf, 1935, article (free), Compositio Mathematica. In German. Proves that the tangent of a simple closed plane curve turns once, with the secant map on a triangle of pairs of parameters, and treats curves with corners.
- [Combinatorial homotopy. I](https://doi.org/10.1090/S0002-9904-1949-09175-9) - J. H. C. Whitehead, 1949, article (free), Bulletin of the American Mathematical Society. Defines the CW complexes, with the closure finite and weak topology conditions that give them their name, and proves that a map between them that induces isomorphisms on all homotopy groups is a homotopy equivalence.
- [Complément à l'Analysis situs](https://doi.org/10.1007/BF03024461) - Henri Poincaré, 1899, article, Rendiconti del Circolo Matematico di Palermo. In French. The first complement; computes the Betti numbers from the incidence matrices of a cutting into cells.
- [Über Abbildung von Mannigfaltigkeiten](https://doi.org/10.1007/BF01456931) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Defines the degree of a continuous map between manifolds, and proves that each continuous map of a closed ball of R^n into itself has a fixed point.
- [Über die Curvatura integra geschlossener Hyperflächen](https://doi.org/10.1007/BF01206615) - Heinz Hopf, 1926, article, Mathematische Annalen. In German. Proves that the degree of the Gauss map of a closed hypersurface of even dimension in Euclidean space is half its Euler characteristic.
- [Vektorfelder in n-dimensionalen Mannigfaltigkeiten](https://doi.org/10.1007/BF01209164) - Heinz Hopf, 1927, article, Mathematische Annalen. In German. Proves that the sum of the indices of a vector field with isolated zeros on a closed manifold of any dimension is the Euler characteristic of the manifold.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Cohomology and the universal coefficient theorem

[Read the chapter online](https://math3.tamnd.com/read/g5/cohomology/).

Key ideas: tensor product of abelian groups, homology with coefficients, free resolution of an abelian group, Ext group, Tor group, cochain complex of abelian groups, singular cohomology, cohomology group and 1 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Homological Algebra](https://doi.org/10.1515/9781400883844) - Henri Cartan and Samuel Eilenberg, 1956, book, Princeton University Press. The book that founded homological algebra as a subject. It defines derived functors of modules over any ring and proves the long exact sequences.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg and Saunders Mac Lane, 1945, article (free), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [On the connectivity ring of an abstract space](https://doi.org/10.2307/1968484) - James W. Alexander, 1936, article, Annals of Mathematics. Defines cohomology groups and their product for any space with functions on tuples of points, found at the same time by Kolmogorov.
- [Tensor products of Abelian groups](https://doi.org/10.1215/S0012-7094-38-00442-9) - Hassler Whitney, 1938, article, Duke Mathematical Journal. Defines the tensor product of two abelian groups as a quotient of a free group, the construction that this chapter uses for vector spaces.
- [Group extensions and homology](https://doi.org/10.2307/1968966) - Samuel Eilenberg and Saunders Mac Lane, 1942, article, Annals of Mathematics. Classifies the extensions of abelian groups by the group Ext and shows that the same group gives the cohomology of a space with coefficients.
- [Cohomology theories](https://doi.org/10.2307/1970209) - Edgar H. Brown, 1962, article, Annals of Mathematics. Proves that a contravariant functor on connected CW complexes with the wedge and Mayer-Vietoris conditions is represented by a space.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. Cup products

[Read the chapter online](https://math3.tamnd.com/read/g5/cup-products/).

Key ideas: cup product, cohomology ring, graded commutative ring, cross product in cohomology, Künneth formula, Borsuk-Ulam theorem, Hopf invariant.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Differential Forms in Algebraic Topology](https://doi.org/10.1007/978-1-4757-3951-0) - Raoul Bott and Loring W. Tu, 1982, book, Springer. Builds algebraic topology from de Rham cohomology. Its Section 5 proves the finiteness of the cohomology, Poincaré duality and the Künneth formula by induction on a good cover, the Mayer-Vietoris argument.
- [A Basic Course in Algebraic Topology](https://doi.org/10.1007/978-1-4939-9063-4) - William S. Massey, 1991, book, Springer. A text on the fundamental group, covering spaces and homology. Its Chapter 2 builds the fundamental group, and its Chapter 5 treats covering spaces.
- [Drei Sätze über die n-dimensionale euklidische Sphäre](https://doi.org/10.4064/fm-20-1-177-190) - Karol Borsuk, 1933, article (free), Fundamenta Mathematicae. In German. Proves that each map of the sphere S^n to R^n takes the same value at two antipodal points, the theorem that Ulam had conjectured, and that a cover of S^n by n + 1 closed sets has a set that contains two antipodal points.
- [Über die Bettischen Zahlen einer Produktmannigfaltigkeit](https://doi.org/10.1007/BF01456242) - Hermann Künneth, 1923, article, Mathematische Annalen. In German. Computes the Betti numbers of a product of two manifolds from those of the factors, the first form of the Künneth formula.
- [Über die Torsionszahlen von Produktmannigfaltigkeiten](https://doi.org/10.1007/BF01498384) - Hermann Künneth, 1924, article, Mathematische Annalen. In German. Computes the torsion numbers of a product of manifolds.
- [Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche](https://doi.org/10.1007/BF01457962) - Heinz Hopf, 1931, article, Mathematische Annalen. Defines the map of S^3 onto S^2 whose fibres are circles, any two of them linked once, and proves with a linking invariant that it is not homotopic to a constant map.
- [On the connectivity ring of an abstract space](https://doi.org/10.2307/1968484) - James W. Alexander, 1936, article, Annals of Mathematics. Defines cohomology groups and their product for any space with functions on tuples of points, found at the same time by Kolmogorov.
- [On products in a complex](https://doi.org/10.2307/1968795) - Hassler Whitney, 1938, article, Annals of Mathematics. Gives the cup product of cochains on a complex by the front and back faces of a simplex, proves its properties, and links it to the cap product and to the products of Alexander and Čech.
- [Generalized "sandwich" theorems](https://doi.org/10.1215/S0012-7094-42-00925-6) - Arthur H. Stone and John W. Tukey, 1942, article, Duke Mathematical Journal. Proves that n measures in R^n can be bisected by one hyperplane, the ham sandwich theorem, with the Borsuk-Ulam theorem, and gives general forms for other families of cuts.
- [On the non-existence of elements of Hopf invariant one](https://doi.org/10.2307/1970147) - John Frank Adams, 1960, article, Annals of Mathematics. Proves with secondary operations in cohomology that a map S^(2n-1) -> S^n of Hopf invariant one exists only for n = 2, 4 and 8. So R^n carries the product of a division algebra and S^(n-1) is parallelizable only for n = 1, 2, 4 and 8.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Poincaré duality

[Read the chapter online](https://math3.tamnd.com/read/g5/poincare-duality/).

Key ideas: dual cell decomposition, homological orientation, orientation with coefficients in a ring, fundamental class, cap product, direct limit, cohomology with compact supports, Poincaré duality map and 1 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Analysis Situs** - Oswald Veblen, 1922, book, American Mathematical Society. The first book on combinatorial topology. It writes the homology of a complex by incidence matrices and proves the duality of Betti numbers and torsion numbers of a manifold with the dual cells of Poincaré.
- [Topology and Geometry](https://doi.org/10.1007/978-1-4757-6848-0) - Glen E. Bredon, 1993, book, Springer. A text on topology, smooth manifolds, homology and cohomology. Its Chapter VI proves Poincaré duality with the cap product and treats the intersection product.
- [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198) - Henri Poincaré, 1895, article (free), Journal de l'École Polytechnique (2). In French. The paper that starts algebraic topology; its section 2 coins the words homéomorphisme and homéomorphe, for maps with strong conditions of smoothness.
- [A proof and extension of the Jordan-Brouwer separation theorem](https://doi.org/10.1090/S0002-9947-1922-1501206-6) - James W. Alexander, 1922, article (free), Transactions of the American Mathematical Society. Proves the separation theorem with homology mod 2, and computes the homology of the complement of a closed set in a sphere from the set itself, the first form of Alexander duality.
- [Intersections and transformations of complexes and manifolds](https://doi.org/10.1090/S0002-9947-1926-1501331-3) - Solomon Lefschetz, 1926, article (free), Transactions of the American Mathematical Society. Defines the intersection of cycles on a manifold, proves Poincaré duality for manifolds with boundary, and gives the fixed point formula that now carries his name.
- [Sur l'analysis situs des variétés à n dimensions](https://www.numdam.org/item/JMPA_1931_9_10__115_0/) - Georges de Rham, 1931, article (free), Journal de Mathématiques Pures et Appliquées, série 9. De Rham's thesis. On a closed manifold, a closed form whose integrals over all cycles are 0 is exact, and there are closed forms with any given integrals over independent cycles. This is the theorem that now carries his name.
- [Complément à l'Analysis situs](https://doi.org/10.1007/BF03024461) - Henri Poincaré, 1899, article, Rendiconti del Circolo Matematico di Palermo. In French. The first complement; computes the Betti numbers from the incidence matrices of a cutting into cells.
- [On products in a complex](https://doi.org/10.2307/1968795) - Hassler Whitney, 1938, article, Annals of Mathematics. Gives the cup product of cochains on a complex by the front and back faces of a simplex, proves its properties, and links it to the cap product and to the products of Alexander and Čech.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. The Lefschetz fixed point theorem

[Read the chapter online](https://math3.tamnd.com/read/g5/lefschetz/).

Key ideas: Lefschetz number, carrier of a point, simplicial map, open star, simplicial approximation, simplicial approximation theorem, Lefschetz fixed point theorem, fixed point property and 1 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **The Lefschetz Fixed Point Theorem** - Robert F. Brown, 1971, book, Scott, Foresman and Company. A short text on the Lefschetz number of a map of a retract of a polyhedron, the fixed point index and the Nielsen number.
- [A proof of the invariance of certain constants of analysis situs](https://doi.org/10.1090/S0002-9947-1915-1501007-5) - James W. Alexander, 1915, article (free), Transactions of the American Mathematical Society. Proves that the Betti numbers and the torsion coefficients of a simplicial complex depend only on its space.
- [Intersections and transformations of complexes and manifolds](https://doi.org/10.1090/S0002-9947-1926-1501331-3) - Solomon Lefschetz, 1926, article (free), Transactions of the American Mathematical Society. Defines the intersection of cycles on a manifold, proves Poincaré duality for manifolds with boundary, and gives the fixed point formula that now carries his name.
- [Differentiable dynamical systems](https://doi.org/10.1090/S0002-9904-1967-11798-1) - S. Smale, 1967, article (free), Bulletin of the American Mathematical Society. The survey that set the programme of hyperbolic dynamics. It introduces the horseshoe and Axiom A, and proposes hyperbolicity of the nonwandering set as the condition for structural stability, as in Section 4.6.
- [Über Abbildung von Mannigfaltigkeiten](https://doi.org/10.1007/BF01456931) - Luitzen Egbertus Jan Brouwer, 1911, article, Mathematische Annalen. In German. Defines the degree of a continuous map between manifolds, and proves that each continuous map of a closed ball of R^n into itself has a fixed point.
- [Vektorfelder in n-dimensionalen Mannigfaltigkeiten](https://doi.org/10.1007/BF01209164) - Heinz Hopf, 1927, article, Mathematische Annalen. In German. Proves that the sum of the indices of a vector field with isolated zeros on a closed manifold of any dimension is the Euler characteristic of the manifold.
- [Über die algebraische Anzahl von Fixpunkten](https://doi.org/10.1007/BF01180550) - Heinz Hopf, 1929, article, Mathematische Zeitschrift. In German. Proves the trace formula for the alternating sum of chain traces and extends the Lefschetz fixed point theorem to all finite polyhedra by simplicial approximation.
- [On Periodic Points](https://doi.org/10.2307/1970384) - Michael Artin and Barry Mazur, 1965, article, Annals of Mathematics. Introduces the zeta function exp of the sum of N_n t^n / n, where N_n counts the points of period n, and proves that for a dense set of diffeomorphisms the counts N_n grow at most exponentially.
- [Axiom A diffeomorphisms have rational zeta functions](https://doi.org/10.1112/blms/3.2.215) - Anthony Manning, 1971, article, Bulletin of the London Mathematical Society. Proves that the zeta function of the periodic points of an Axiom A diffeomorphism is rational, answering the question of Smale, by writing the counts as alternating sums over shifts of finite type.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Saunders Mac Lane](https://mathshistory.st-andrews.ac.uk/Biographies/MacLane/) - 1909 to 2005, Category theory and homological algebra. Introduced categories, functors and natural transformations with Eilenberg in 1945, and wrote Homology, Categories for the Working Mathematician and, with Moerdijk, Sheaves in Geometry and Logic. Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 8.
- **Heinz Hopf** - Volumes: [F14](../volumes/F14-monoidal-categories.md), [A10](../volumes/A10-homological-algebra.md), [N4](../volumes/N4-ordinary-differential-equations.md), [G3](../volumes/G3-curves-and-surfaces.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G8](../volumes/G8-riemannian-geometry.md), [G9](../volumes/G9-differential-topology.md) and 2 more. Cited works: 14.
- **Samuel Eilenberg** - Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [N20](../volumes/N20-geometric-measure-theory.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 10.
- **Henri Poincaré** - Volumes: [A9](../volumes/A9-lie-algebras.md), [N2](../volumes/N2-multivariable-calculus.md), [N4](../volumes/N4-ordinary-differential-equations.md), [N10](../volumes/N10-dynamical-systems.md), [N16](../volumes/N16-ergodic-theory.md), [G1](../volumes/G1-topology.md), [G2](../volumes/G2-classical-geometry.md), [G3](../volumes/G3-curves-and-surfaces.md) and 8 more. Cited works: 18.
- **Luitzen Egbertus Jan Brouwer** - Volumes: [N3](../volumes/N3-real-analysis.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G9](../volumes/G9-differential-topology.md). Cited works: 4.
- **James W. Alexander** - Volumes: [G1](../volumes/G1-topology.md), [G5](../volumes/G5-algebraic-topology.md), [G17](../volumes/G17-geometric-group-theory.md). Cited works: 5.
- **Hassler Whitney** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A6](../volumes/A6-modules.md), [N11](../volumes/N11-elliptic-equations.md), [N20](../volumes/N20-geometric-measure-theory.md), [G3](../volumes/G3-curves-and-surfaces.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G8](../volumes/G8-riemannian-geometry.md) and 4 more. Cited works: 13.
- **Hermann Künneth** - Volumes: [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 2.
- [Max Dehn](https://mathshistory.st-andrews.ac.uk/Biographies/Dehn/) - Volumes: [S16](../volumes/S16-euclidean-geometry.md), [A3](../volumes/A3-groups.md), [G5](../volumes/G5-algebraic-topology.md), [G9](../volumes/G9-differential-topology.md), [G17](../volumes/G17-geometric-group-theory.md). Cited works: 6.
- **Oswald Veblen** - Volumes: [N2](../volumes/N2-multivariable-calculus.md), [N4](../volumes/N4-ordinary-differential-equations.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Homotopy`, `Mathlib/AlgebraicTopology/FundamentalGroupoid`, `Mathlib/Topology/Covering` (with `FundamentalGroupCircle.lean`), `Mathlib/Topology/Homotopy/Lifting.lean`, `Mathlib/Topology/CWComplex`, `Mathlib/AlgebraicTopology/SingularHomology`, `Mathlib/AlgebraicTopology/EilenbergSteenrod.lean`. There is no cup product and no Poincaré duality.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
