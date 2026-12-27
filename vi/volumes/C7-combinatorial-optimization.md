# C7 Tối ưu tổ hợp

Trang này bằng tiếng Anh: [English](../../volumes/C7-combinatorial-optimization.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C7

Sau đại học. Trạng thái: đang viết. Độ dài: 450 trang. Đã viết 3 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/c7/) - Tập sách trên trang web, theo từng chương.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/C7-combinatorial-optimization.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/C7-combinatorial-optimization.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [C4 Tối ưu hóa](../volumes/C4-optimization.md), [D3 Lý thuyết đồ thị](../volumes/D3-graph-theory.md), [D12 Thuật toán](../volumes/D12-algorithms.md).

Đọc tiếp: [C32 Semidefinite Programming and Sums of Squares](../volumes/C32-semidefinite-programming-and-sums-of-squares.md), [C33 Integer Programming](../volumes/C33-integer-programming.md), [C34 Mechanism Design](../volumes/C34-mechanism-design.md).

## Vì sao nên đọc

Paths, flows, matchings, tours and schedules are discrete problems, but the best methods for them come from polyhedra and linear programming. This volume teaches the polyhedral method, the exact algorithms it gives, and the approximation algorithms for the problems that are NP-hard.

**Cột mốc.** The Christofides-Serdyukov algorithm gives a tour at most 3/2 times the optimum for the metric travelling salesman problem, with the analysis through the subtour polytope.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Combinatorial Optimization: Theory and Algorithms](https://doi.org/10.1007/978-3-662-56039-6) - Bernhard Korte và Jens Vygen, 2018, sách, Springer (Algorithms and Combinatorics 21). A graduate textbook on the subject of this volume. Chapter 1 is an introduction with enumeration, running times and sorting.
- [Combinatorial Optimization: Polyhedra and Efficiency](https://zbmath.org/1041.90001) - Alexander Schrijver, 2003, sách, Springer (Algorithms and Combinatorics 24). The reference work of the subject, in three volumes.
- [Geometric Algorithms and Combinatorial Optimization](https://doi.org/10.1007/978-3-642-97881-4) - Martin Grötschel, László Lovász và cs., 1988, sách, Springer (Algorithms and Combinatorics 2). The ellipsoid method and its consequences for combinatorial optimization. Chapter 1 fixes the sizes of numbers and the meaning of polynomial and strongly polynomial time.

## Các chương

### Chương 1. Các bài toán đồ thị và thế nào là một thuật toán tốt

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/c7/graph-problems/).

Khái niệm chính: bài toán tối ưu tổ hợp, thuật toán đa thức mạnh, đặc trưng tốt, bài toán nới lỏng, bao đóng mêtric của đồ thị, sơ đồ xấp xỉ hoàn toàn đa thức.

- **Computers and Intractability: A Guide to the Theory of NP-Completeness** - Michael R. Garey và David S. Johnson, 1979, sách, W. H. Freeman. The standard catalogue of NP-complete problems, with the methods of proof and a list of several hundred problems by area.
- [Geometric Algorithms and Combinatorial Optimization](https://doi.org/10.1007/978-3-642-97881-4) - Martin Grötschel, László Lovász và cs., 1988, sách, Springer (Algorithms and Combinatorics 2). The ellipsoid method and its consequences for combinatorial optimization. Chapter 1 fixes the sizes of numbers and the meaning of polynomial and strongly polynomial time.
- [Combinatorial Optimization: Polyhedra and Efficiency](https://zbmath.org/1041.90001) - Alexander Schrijver, 2003, sách, Springer (Algorithms and Combinatorics 24). The reference work of the subject, in three volumes.
- [Combinatorial Optimization: Theory and Algorithms](https://doi.org/10.1007/978-3-662-56039-6) - Bernhard Korte và Jens Vygen, 2018, sách, Springer (Algorithms and Combinatorics 21). A graduate textbook on the subject of this volume. Chapter 1 is an introduction with enumeration, running times and sorting.
- [Minimum partition of a matroid into independent subsets](https://doi.org/10.6028/jres.069b.004) - Jack Edmonds, 1965, bài báo (miễn phí), Journal of Research of the National Bureau of Standards Section B. Gives a good characterization of the matroids whose elements can be covered by k independent sets, and explains what a good characterization is.
- [Sylvester's identity and multistep integer-preserving Gaussian elimination](https://doi.org/10.1090/S0025-5718-1968-0226829-0) - Erwin H. Bareiss, 1968, bài báo (miễn phí), Mathematics of Computation. Gives Gaussian elimination for integer matrices in which each division is exact, so that all intermediate entries are integers.
- [On the history of combinatorial optimization (till 1960)](https://homepages.cwi.nl/~lex/files/histco.pdf) - Alexander Schrijver, 2005, bài báo hội nghị (miễn phí), Handbook of Discrete Optimization (Handbooks in Operations Research and Management Science 12). [doi](https://doi.org/10.1016/S0927-0507(05)12001-5). A history with quotations from the sources, of matchings and the assignment problem (Frobenius, Kőnig, Egerváry), shortest paths (Moore) and minimum spanning trees (Borůvka, Jarník, Kruskal, Prim).
- [Theorie der einfachen Ungleichungen](https://doi.org/10.1515/crll.1902.124.1) - Julius Farkas, 1902, bài báo, Journal für die reine und angewandte Mathematik. In German. Proves that a system of homogeneous linear inequalities implies a further inequality exactly when that inequality is a nonnegative combination of the system, the lemma that now carries the name of Farkas.
- [Dynamic programming treatment of the travelling salesman problem](https://doi.org/10.1145/321105.321111) - Richard Bellman, 1962, bài báo, Journal of the ACM. Solves the traveling salesman problem by a dynamic program over the subsets of the cities, in time about 2^n n^2.
- [A dynamic programming approach to sequencing problems](https://doi.org/10.1137/0110015) - Michael Held và Richard M. Karp, 1962, bài báo, Journal of the Society for Industrial and Applied Mathematics. The dynamic program over subsets for the traveling salesman problem and other problems of ordering, found independently of Bellman.
- **The intrinsic computational difficulty of functions** - Alan Cobham, 1965, bài báo hội nghị, Logic, Methodology and Philosophy of Science: Proceedings of the 1964 International Congress. Proposes the class of functions computable in time polynomial in the length of the input as a natural class, independent of the model of computation.
- [Paths, trees, and flowers](https://doi.org/10.4153/CJM-1965-045-4) - Jack Edmonds, 1965, bài báo, Canadian Journal of Mathematics. Gives the first polynomial algorithm for maximum matchings in all graphs, by shrinking odd cycles called blossoms, and argues that an algorithm is good when its time is bounded by a polynomial.
- [Reducibility among combinatorial problems](https://doi.org/10.1007/978-1-4684-2001-2_9) - Richard M. Karp, 1972, bài báo hội nghị, Complexity of Computer Computations. Shows that 21 combinatorial problems, among them the chromatic number, the Hamiltonian cycle and the clique, are NP-complete, by reductions from satisfiability.
- [Fast Approximation Algorithms for the Knapsack and Sum of Subset Problems](https://doi.org/10.1145/321906.321909) - Oscar H. Ibarra và Chul E. Kim, 1975, bài báo, Journal of the ACM. Approximation algorithms for the knapsack problem and the sum of subsets problem.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Tập đa diện và tính đối ngẫu của quy hoạch tuyến tính

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/c7/polyhedra-duality/).

Khái niệm chính: vectơ liên thuộc, bất đẳng thức hợp lệ, mặt của tập đa diện, mặt tối đa, tập đa diện nguyên, hệ nguyên đối ngẫu hoàn toàn, bài toán tách, phương pháp ellipsoid.

- **Geometrie der Zahlen** - Hermann Minkowski, 1896, sách (miễn phí), B. G. Teubner, Leipzig. In German. Minkowski studies lattices of points with convex bodies, and finds that each convex body with a centre gives a norm. The first part appeared in 1896 and the complete book in 1910.
- **Theory of Linear and Integer Programming** - Alexander Schrijver, 1986, sách, John Wiley and Sons. Lattices and linear diophantine equations, polyhedra and their faces, the simplex method and the ellipsoid method, integral polyhedra, totally dual integral systems and cutting planes, with long historical notes.
- [Geometric Algorithms and Combinatorial Optimization](https://doi.org/10.1007/978-3-642-97881-4) - Martin Grötschel, László Lovász và cs., 1988, sách, Springer (Algorithms and Combinatorics 2). The ellipsoid method and its consequences for combinatorial optimization. Chapter 1 fixes the sizes of numbers and the meaning of polynomial and strongly polynomial time.
- **Introduction to Linear Optimization** - Dimitris Bertsimas và John N. Tsitsiklis, 1997, sách, Athena Scientific. A textbook of linear programming. Chapters 2 to 5 treat the geometry of polyhedra, the simplex method with degeneracy and Bland's rule, duality and sensitivity; later chapters treat networks, the ellipsoid method and interior point methods.
- [Combinatorial Optimization: Theory and Algorithms](https://doi.org/10.1007/978-3-662-56039-6) - Bernhard Korte và Jens Vygen, 2018, sách, Springer (Algorithms and Combinatorics 21). A graduate textbook on the subject of this volume. Chapter 1 is an introduction with enumeration, running times and sorting.
- [Sur l'introduction des variables continues dans la théorie des nombres](https://doi.org/10.1515/crll.1851.41.191) - Charles Hermite, 1851, bài báo, Journal für die reine und angewandte Mathematik. In French. Brings a matrix of integers to a triangular form by unimodular operations on its rows, the form now called the Hermite normal form, as a step in the reduction of quadratic forms.
- [Theorie der einfachen Ungleichungen](https://doi.org/10.1515/crll.1902.124.1) - Julius Farkas, 1902, bài báo, Journal für die reine und angewandte Mathematik. In German. Proves that a system of homogeneous linear inequalities implies a further inequality exactly when that inequality is a nonnegative combination of the system, the lemma that now carries the name of Farkas.
- [Elementare Theorie der konvexen Polyeder](https://doi.org/10.1007/BF01292722) - Hermann Weyl, 1935, bài báo, Commentarii Mathematici Helvetici. In German. Weyl proves that a cone with finitely many generators is cut out by finitely many linear inequalities, and the converse, with an elementary elimination.
- [Matroids and the greedy algorithm](https://doi.org/10.1007/BF01584082) - Jack Edmonds, 1971, bài báo, Mathematical Programming. Shows that the greedy algorithm finds an independent set of largest weight for every choice of weights exactly when the system of independent sets is a matroid, and describes the matroid polytope.
- [A generalization of max flow-min cut](https://doi.org/10.1007/BF01580250) - Alan J. Hoffman, 1974, bài báo, Mathematical Programming. A theorem with an integer min-max relation that generalizes the theorem of the largest flow and the smallest cut.
- [A min-max relation for submodular functions on graphs](https://doi.org/10.1016/S0167-5060(08)70734-9) - Jack Edmonds và Rick Giles, 1977, bài báo hội nghị, Studies in Integer Programming. A min-max equality for certain large linear programs with integer optimal solutions, which contains the matroid intersection theorem and the theorem of Lucchesi and Younger on directed cuts.
- [A polynomial algorithm in linear programming](https://www.mathnet.ru/eng/dan42319) - L. G. Khachiyan, 1979, bài báo, Doklady Akademii Nauk SSSR. In Russian. Shows with the ellipsoid method that a linear program with integer data can be solved in time polynomial in the length of the data.
- [The ellipsoid method and its consequences in combinatorial optimization](https://doi.org/10.1007/BF02579273) - Martin Grötschel, László Lovász và cs., 1981, bài báo, Combinatorica. Uses the ellipsoid method to show that a class of optimization problems over convex sets and the separation problems for the same sets are solvable in polynomial time together.
- [Strongly polynomial linear programming](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims a deterministic strongly polynomial algorithm for linear programming. Not refereed.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Shortest paths and spanning trees

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/c7/paths-trees/).

Khái niệm chính: thế chấp nhận được, tìm kiếm A*, chu trình có trung bình nhỏ nhất, đa diện cây khung, bài toán nới lỏng theo lát cắt, cây có hướng từ gốc có chi phí nhỏ nhất.

- [Combinatorial Optimization: Polyhedra and Efficiency](https://zbmath.org/1041.90001) - Alexander Schrijver, 2003, sách, Springer (Algorithms and Combinatorics 24). The reference work of the subject, in three volumes.
- [Combinatorial Optimization: Theory and Algorithms](https://doi.org/10.1007/978-3-662-56039-6) - Bernhard Korte và Jens Vygen, 2018, sách, Springer (Algorithms and Combinatorics 21). A graduate textbook on the subject of this volume. Chapter 1 is an introduction with enumeration, running times and sorting.
- [On the shortest spanning subtree of a graph and the traveling salesman problem](https://doi.org/10.1090/S0002-9939-1956-0078686-7) - Joseph B. Kruskal, 1956, bài báo (miễn phí), Proceedings of the American Mathematical Society. Takes the edges from the lightest up and keeps each edge that closes no cycle, the algorithm of Chapter 11, and proves that it gives the unique minimum spanning tree when the weights are different.
- [Optimum branchings](https://doi.org/10.6028/jres.071B.032) - Jack Edmonds, 1967, bài báo (miễn phí), Journal of Research of the National Bureau of Standards, Section B: Mathematics and Mathematical Physics. A good algorithm for a spanning arborescence with a prescribed root and the largest or smallest total weight.
- [On two minimax theorems in graph](https://doi.org/10.1016/0095-8956(76)90049-6) - László Lovász, 1976, bài báo (miễn phí), Journal of Combinatorial Theory, Series B. Two minimax theorems on directed graphs, one of them on disjoint arborescences.
- [On the history of combinatorial optimization (till 1960)](https://homepages.cwi.nl/~lex/files/histco.pdf) - Alexander Schrijver, 2005, bài báo hội nghị (miễn phí), Handbook of Discrete Optimization (Handbooks in Operations Research and Management Science 12). [doi](https://doi.org/10.1016/S0927-0507(05)12001-5). A history with quotations from the sources, of matchings and the assignment problem (Frobenius, Kőnig, Egerváry), shortest paths (Moore) and minimum spanning trees (Borůvka, Jarník, Kruskal, Prim).
- [Letter to the Editor. A Comment on the Shortest-Route Problem](https://doi.org/10.1287/opre.5.5.724) - George J. Minty, 1957, bài báo, Operations Research. A letter that proposes to build the travel network of strings and to pull two knots apart. Quoted in full in Schrijver's history of combinatorial optimization.
- [A note on two problems in connexion with graphs](https://doi.org/10.1007/BF01386390) - Edsger W. Dijkstra, 1959, bài báo, Numerische Mathematik. Gives in under three pages an algorithm for the shortest spanning tree and the algorithm for the shortest paths from one vertex that now carries his name.
- [On the shortest arborescence of a directed graph](https://zbmath.org/3285076) - Yoeng-jin Chu và Tseng-hong Liu, 1965, bài báo, Scientia Sinica. A paper on a shortest arborescence of a digraph, two years before the paper of Edmonds.
- [A Formal Basis for the Heuristic Determination of Minimum Cost Paths](https://doi.org/10.1109/TSSC.1968.300136) - Peter E. Hart, Nils J. Nilsson và cs., 1968, bài báo, IEEE Transactions on Systems Science and Cybernetics. The paper that introduced the A* search. A correction of the same authors appeared in the SIGART Bulletin 37 (1972), pages 28-29.
- [An algorithm to construct a minimum directed spanning tree in a directed network](https://zbmath.org/3373559) - Frederick Bock, 1971, bài báo hội nghị, Developments in Operations Research, Volume 1, Proceedings of the Third Annual Israel Conference on Operations Research, Tel-Aviv 1969. An algorithm for a cheapest spanning tree with directions, from a conference of July 1969.
- [Matroids and the greedy algorithm](https://doi.org/10.1007/BF01584082) - Jack Edmonds, 1971, bài báo, Mathematical Programming. Shows that the greedy algorithm finds an independent set of largest weight for every choice of weights exactly when the system of independent sets is a matroid, and describes the matroid polytope.
- [Edge-disjoint branchings](https://zbmath.org/3427360) - Jack Edmonds, 1973, bài báo hội nghị, Combinatorial Algorithms (editor R. Rustin), New York. The theorem on arborescences without a common arc.
- [Packing rooted directed cuts in a weighted directed graph](https://doi.org/10.1007/BF01580218) - Delbert R. Fulkerson, 1974, bài báo, Mathematical Programming. On packings of the cuts around a root in a digraph with weights on the arcs.
- [A characterization of the minimum cycle mean in a digraph](https://doi.org/10.1016/0012-365X(78)90011-0) - Richard M. Karp, 1978, bài báo, Discrete Mathematics. A formula for the smallest mean cost of a cycle in a digraph.
- [Covering branchings](https://zbmath.org/3659627) - András Frank, 1979, bài báo, Acta Scientiarum Mathematicarum. On digraphs whose arcs are covered by k branchings.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [18.433 Combinatorial Optimization](https://ocw.mit.edu/courses/18-433-combinatorial-optimization-fall-2003/) - MIT OpenCourseWare, Santosh Vempala, Fall 2003, bài giảng, bài tập (miễn phí). Lecture notes and problem sets on matching algorithms, polyhedral combinatorics, matching polytopes, flows and cuts, linear programming, the ellipsoid method, NP-completeness and approximation algorithms.
- [18.453 Combinatorial Optimization](https://math.mit.edu/~goemans/18453S17/18453.html) - Massachusetts Institute of Technology, Michel Goemans, Spring 2017, bài giảng, bài tập (miễn phí). Lecture notes on bipartite and general matching, linear programming and polyhedral combinatorics, maximum flows and minimum cuts, matroids, matroid intersection and the ellipsoid method, with five problem sets.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Charles Hermite](https://mathshistory.st-andrews.ac.uk/Biographies/Hermite/) - 1822 đến 1901, Number theory, algebra and analysis. Proved that e is transcendental, solved the quintic equation with elliptic modular functions, and studied the forms with conjugate symmetry that carry his name. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [G12](../volumes/G12-lie-groups.md), [T2](../volumes/T2-algebraic-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 6.
- [Hermann Minkowski](https://mathshistory.st-andrews.ac.uk/Biographies/Minkowski/) - 1864 đến 1909, Geometry of numbers and quadratic forms. Founded the geometry of numbers with lattices and convex bodies, used it to bound the ideals of a number field, and gave the invariants of rational quadratic forms. Các tập: [N2](../volumes/N2-multivariable-calculus.md), [N6](../volumes/N6-measure.md), [G2](../volumes/G2-classical-geometry.md), [G12](../volumes/G12-lie-groups.md), [G13](../volumes/G13-schemes.md), [T2](../volumes/T2-algebraic-number-theory.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md) và 4 tập khác. Số công trình được trích dẫn: 4.
- **Jack Edmonds** - Các tập: [F5](../volumes/F5-computability.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md), [D12](../volumes/D12-algorithms.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 7.
- [Alexander Schrijver](https://homepages.cwi.nl/~lex/) - Combinatorial optimization. Wrote Theory of Linear and Integer Programming and Combinatorial Optimization: Polyhedra and Efficiency, and showed with Grötschel and Lovász how the ellipsoid method solves combinatorial problems. Các tập: [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md), [D12](../volumes/D12-algorithms.md), [C4](../volumes/C4-optimization.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 6.
- [László Lovász](https://mathshistory.st-andrews.ac.uk/Biographies/Lovasz/) - Sinh năm 1948, Combinatorics, graph theory and combinatorial optimization. Proved the local lemma with Erdős and the weak perfect graph theorem, and built the theory of graph limits; D1 follows his textbook with Pelikán and Vesztergombi, and D3, D4 and D7 use his theorems. Các tập: [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md), [D4](../volumes/D4-probabilistic-method.md), [D7](../volumes/D7-extremal-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md), [D14](../volumes/D14-computational-complexity.md) và 4 tập khác. Số công trình được trích dẫn: 23.
- [Richard M. Karp](https://www2.eecs.berkeley.edu/Faculty/Homepages/karp.html) - Algorithms and computational complexity. Showed in 1972 that many combinatorial problems are NP-complete by reductions from satisfiability; D12 proves these reductions and teaches his flow algorithm with Edmonds and his matching algorithm with Hopcroft. Các tập: [F5](../volumes/F5-computability.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md), [D4](../volumes/D4-probabilistic-method.md), [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md), [D14](../volumes/D14-computational-complexity.md), [C6](../volumes/C6-signal-processing.md) và 1 tập khác. Số công trình được trích dẫn: 10.
- **Martin Grötschel** - Các tập: [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Strongly polynomial linear programming](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims a deterministic strongly polynomial algorithm for linear programming. Not refereed.

### Nghiên cứu gần đây trong kế hoạch

Karlin, Klein and Oveis Gharan (2021) gave the first algorithm for metric TSP with a ratio below 3/2. Fiorini, Massar, Pokutta, Tiwary and de Wolf (2012) proved that the TSP polytope has no small extended formulation, and Rothvoss (2014) proved the same for the matching polytope. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost linear time. Svensson, Tarnawski and Végh (2018) gave the first constant-factor algorithm for asymmetric TSP. Fenner, Gurjar and Thierauf (2016) put bipartite perfect matching in quasi-NC. The 4/3 conjecture for the subtour relaxation is open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/SimpleGraph/Matching.lean`, `Mathlib/Combinatorics/Hall`, `Mathlib/Combinatorics/Matroid`, `Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`, `Mathlib/Analysis/Convex/Birkhoff.lean`; no flow or matching algorithms.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
