# C17 Convex Analysis

Trang này bằng tiếng Anh: [English](../../volumes/C17-convex-analysis.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C17

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [C4 Tối ưu hóa](../volumes/C4-optimization.md), [N7 Giải tích hàm](../volumes/N7-functional-analysis.md).

Đọc tiếp: [C31 First-Order Methods](../volumes/C31-first-order-methods.md), [C32 Semidefinite Programming and Sums of Squares](../volumes/C32-semidefinite-programming-and-sums-of-squares.md).

## Vì sao nên đọc

Convex analysis is the theory behind duality, nonsmooth optimization and interior point methods. This volume develops conjugate functions, subdifferentials and monotone operators, then conic programming and the theory of self-concordant barriers that gives polynomial-time algorithms.

**Cột mốc.** Path-following interior point methods with a ν-self-concordant barrier reach accuracy ε in O(√ν log(ν/ε)) Newton steps (Nesterov and Nemirovski).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Convex Analysis and Monotone Operator Theory in Hilbert Spaces](https://doi.org/10.1007/978-3-319-48311-5) - Heinz H. Bauschke và Patrick L. Combettes, 2017, sách, Springer. A graduate text on convex analysis in Hilbert space, with conjugates, subdifferentials, Fenchel-Rockafellar duality, monotone operators, proximal maps and splitting algorithms.
- [Lectures on Modern Convex Optimization: Analysis, Algorithms, and Engineering Applications](https://doi.org/10.1137/1.9780898718829) - Aharon Ben-Tal và Arkadi Nemirovski, 2001, sách, Society for Industrial and Applied Mathematics. Lectures on conic programming, with conic duality, second-order cone and semidefinite programs, their applications and the complexity of interior point methods.

## Các chương trong kế hoạch

1 Convex sets and separation in infinite dimension; 2 Convex functions and conjugates; 3 Subdifferentials; 4 Fenchel-Rockafellar duality; 5 Monotone operators and proximal maps; 6 Nonsmooth and variational analysis; 7 Polyhedra and the complexity of linear programming; 8 Conic programs; 9 Conic duality and facial reduction; 10 Hyperbolic polynomials and hyperbolic programming; 11 Self-concordant barriers; 12 Path-following interior point methods.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Modern Convex Optimization: Analysis, Algorithms, and Engineering Applications](https://doi.org/10.1137/1.9780898718829) - Aharon Ben-Tal và Arkadi Nemirovski, 2001, sách, Society for Industrial and Applied Mathematics. Lectures on conic programming, with conic duality, second-order cone and semidefinite programs, their applications and the complexity of interior point methods.
- [Convex Analysis and Monotone Operator Theory in Hilbert Spaces](https://doi.org/10.1007/978-3-319-48311-5) - Heinz H. Bauschke và Patrick L. Combettes, 2017, sách, Springer. A graduate text on convex analysis in Hilbert space, with conjugates, subdifferentials, Fenchel-Rockafellar duality, monotone operators, proximal maps and splitting algorithms.
- [A counterexample to the Hirsch Conjecture](https://doi.org/10.4007/annals.2012.176.1.7) - Francisco Santos, 2012, bài báo (miễn phí), Annals of Mathematics. The paper that builds a 43-dimensional polytope with 86 facets whose diameter is larger than 43, and so disproves the Hirsch conjecture on the diameter of polytopes.
- [Log-Barrier Interior Point Methods Are Not Strongly Polynomial](https://doi.org/10.1137/17M1142132) - Xavier Allamigeon, Pascal Benchimol và cs., 2018, bài báo (miễn phí), SIAM Journal on Applied Algebra and Geometry. The paper that uses tropical geometry to build linear programs on which every log-barrier path-following method needs exponentially many iterations in the dimension.
- [Solving linear programs in the current matrix multiplication time](https://doi.org/10.1145/3313276.3316303) - Michael B. Cohen, Yin Tat Lee và cs., 2019, bài báo hội nghị (miễn phí), Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing. The paper that solves linear programs in the time of matrix multiplication with a stochastic central path method and fast updates of the inverse of the system matrix.

## Nguồn trong kế hoạch

Rockafellar, *Convex Analysis* (1970); Bauschke and Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces* (2nd edition, 2017); Nesterov and Nemirovski, *Interior-Point Polynomial Algorithms in Convex Programming* (1994); Ben-Tal and Nemirovski, *Lectures on Modern Convex Optimization* (2001).

### Nghiên cứu gần đây trong kế hoạch

Santos (2012) disproved the Hirsch conjecture. Cohen, Lee and Song (2019) solved linear programs in the time of matrix multiplication. Scheiderer (2018) proved that not every convex semialgebraic set is a spectrahedral shadow. Bubeck and Eldan (2019) proved that the entropic barrier is self-concordant with near-optimal parameter. Allamigeon, Benchimol, Gaubert and Joswig (2018) proved that log-barrier interior point methods are not strongly polynomial. As of December 2026 no refereed proof settles Smale's ninth problem, a strongly polynomial algorithm for linear programming, or the generalized Lax conjecture. Preprints of OpenAI claim such an algorithm (November 2026) and a counterexample to the Lax conjecture (September 2026).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Convex` (cones and dual cones, strong convexity, extreme points, Krein-Milman), `Mathlib/Analysis/LocallyConvex`, `Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`; no subdifferentials or barriers.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
