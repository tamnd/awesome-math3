# A22 Constraint Satisfaction

Trang này bằng tiếng Anh: [English](../../volumes/A22-constraint-satisfaction.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A22

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A14 Lattices and Universal Algebra](../volumes/A14-lattices-universal-algebra.md), [D14 Độ phức tạp tính toán](../volumes/D14-computational-complexity.md).

## Vì sao nên đọc

Graph colouring, 2-SAT, linear equations mod 2 and Sudoku are all constraint satisfaction problems. Feder and Vardi conjectured in 1993 that each such problem over a finite template is either solvable in polynomial time or NP-complete. The proof came from universal algebra: the operations that preserve the constraints decide the answer. This volume tells that story and the open problems it left.

**Cột mốc.** The dichotomy theorem (Bulatov; Zhuk, 2017): for a finite relational structure, the constraint satisfaction problem is in P if the structure has a Taylor polymorphism, and NP-complete otherwise.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Constraint Satisfaction Problem: Complexity and Approximability](https://drops.dagstuhl.de/entities/document/10.4230/DFU.Vol7.15301) - 2017, sách (miễn phí), Schloss Dagstuhl, Leibniz-Zentrum für Informatik. [doi](https://doi.org/10.4230/DFU.Vol7.15301). A free collection of surveys on the algebraic approach to the CSP, with chapters on polymorphisms, valued constraints, approximation and infinite templates.
- [Complexity of Infinite-Domain Constraint Satisfaction](https://doi.org/10.1017/9781107337534) - Manuel Bodirsky, 2021, sách, Cambridge University Press. Extends the algebraic method to templates with infinite domains through model theory, Ramsey classes and oligomorphic polymorphism clones.
- [Universal Algebra: Fundamentals and Selected Topics](https://doi.org/10.1201/9781439851302) - Clifford Bergman, 2011, sách, Chapman and Hall/CRC. A modern graduate text on universal algebra, with the clones and relational methods that the algebraic approach to constraint satisfaction uses.

## Các chương trong kế hoạch

1 Constraint problems as homomorphisms of relational structures; 2 Schaefer's theorem for Boolean templates; 3 The Hell-Nešetřil theorem for graphs; 4 Polymorphisms and the Galois connection Pol-Inv; 5 Primitive positive interpretations and the algebraic reduction; 6 Taylor, Siggers and cyclic terms; 7 Local consistency and bounded width; 8 Few subpowers and the Mal'cev algorithm; 9 Absorption theory; 10 The proof of the dichotomy theorem; 11 Promise constraint satisfaction; 12 Valued and infinite-domain constraint problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Constraint Satisfaction Problem: Complexity and Approximability](https://drops.dagstuhl.de/entities/document/10.4230/DFU.Vol7.15301) - 2017, sách (miễn phí), Schloss Dagstuhl, Leibniz-Zentrum für Informatik. [doi](https://doi.org/10.4230/DFU.Vol7.15301). A free collection of surveys on the algebraic approach to the CSP, with chapters on polymorphisms, valued constraints, approximation and infinite templates.
- [Universal Algebra: Fundamentals and Selected Topics](https://doi.org/10.1201/9781439851302) - Clifford Bergman, 2011, sách, Chapman and Hall/CRC. A modern graduate text on universal algebra, with the clones and relational methods that the algebraic approach to constraint satisfaction uses.
- [Complexity of Infinite-Domain Constraint Satisfaction](https://doi.org/10.1017/9781107337534) - Manuel Bodirsky, 2021, sách, Cambridge University Press. Extends the algebraic method to templates with infinite domains through model theory, Ramsey classes and oligomorphic polymorphism clones.
- [Polymorphisms, and How to Use Them](https://drops.dagstuhl.de/entities/document/10.4230/DFU.Vol7.15301.1) - Libor Barto, Andrei Krokhin và cs., 2017, chương sách (miễn phí), The Constraint Satisfaction Problem: Complexity and Approximability. [doi](https://doi.org/10.4230/DFU.Vol7.15301.1). A free survey that explains how polymorphisms decide the complexity of a CSP, with Galois connections, cyclic terms and the bounded width theorem.
- [A Dichotomy Theorem for Nonuniform CSPs](https://doi.org/10.1109/FOCS.2017.37) - Andrei A. Bulatov, 2017, bài báo hội nghị (miễn phí), 2017 IEEE 58th Annual Symposium on Foundations of Computer Science (FOCS). An independent proof of the dichotomy conjecture, found at the same time as Zhuk's, with a different algorithm.
- [A Proof of the CSP Dichotomy Conjecture](https://doi.org/10.1145/3402029) - Dmitriy Zhuk, 2020, bài báo (miễn phí), Journal of the ACM. The full journal proof that every finite-domain CSP is in P or NP-complete, with an algorithm for templates that have a weak near-unanimity polymorphism.

## Nguồn trong kế hoạch

Krokhin and Živný (editors), The Constraint Satisfaction Problem: Complexity and Approximability (2017), with the survey by Barto, Krokhin and Willard; Bodirsky, Complexity of Infinite-Domain Constraint Satisfaction (2021); Bergman, Universal Algebra (2012).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [A Proof of the CSP Dichotomy Conjecture](https://doi.org/10.1145/3402029) - Dmitriy Zhuk, 2020, bài báo (miễn phí), Journal of the ACM. The full journal proof that every finite-domain CSP is in P or NP-complete, with an algorithm for templates that have a weak near-unanimity polymorphism.

### Nghiên cứu gần đây trong kế hoạch

The Siggers term (2010) and cyclic terms (Barto and Kozik, 2012); the characterization of bounded width (Barto and Kozik, 2014); the dichotomy theorem, proved on independent lines by Bulatov and by Zhuk (2017); the complexity classification of finite-valued constraint problems (Thapper and Živný, 2016) and of general-valued ones (Kolmogorov, Krokhin and Rolínek, 2017); the algebraic theory of promise problems (Barto, Bulín, Krokhin and Opršal, 2021) and its topological methods; Schaefer-type theorems for infinite templates (Bodirsky and Pinsker, 2015). As of December 2026 no refereed proof settles the complexity of approximate graph colouring. A preprint of OpenAI of September 2026 claims that it is NP-hard to colour a 3-colourable graph with any fixed number of colours.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/Order`, `Mathlib/Combinatorics/SimpleGraph` for graph homomorphisms. Clones and polymorphisms are not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
