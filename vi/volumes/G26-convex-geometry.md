# G26 Convex Geometry

Trang này bằng tiếng Anh: [English](../../volumes/G26-convex-geometry.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G26

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N6 Độ đo](../volumes/N6-measure.md).

Đọc tiếp: [G39 Tropical Geometry](../volumes/G39-tropical-geometry.md), [G42 Asymptotic Convex Geometry](../volumes/G42-asymptotic-convex-geometry.md).

## Vì sao nên đọc

Of all bodies with a given volume, the ball has the least surface area. This volume proves that, and much more, from one idea: the sum of convex bodies. You will see volume behave like a polynomial whose coefficients obey inequalities.

**Cột mốc.** The Alexandrov-Fenchel inequality for mixed volumes, with the Brunn-Minkowski and isoperimetric inequalities as special cases.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Convex Bodies: The Brunn-Minkowski Theory](https://doi.org/10.1017/CBO9781139003858) - Rolf Schneider, 2013, sách, Cambridge University Press. The second expanded edition of a book on convex bodies, with support functions, mixed volumes, the Alexandrov-Fenchel inequality, the Minkowski problem and valuations.
- [Convex and Discrete Geometry](https://doi.org/10.1007/978-3-540-71133-9) - Peter M. Gruber, 2007, sách, Springer. A survey text on convex functions and bodies, the Brunn-Minkowski theory, symmetrization, polytopes, the geometry of numbers and packings.
- [A Course in Convexity](https://doi.org/10.1090/gsm/054) - Alexander Barvinok, 2002, sách, American Mathematical Society. A graduate course on convex sets, polarity, the theorems of Helly and Carathéodory, ellipsoids and John's theorem, with applications to optimization and lattices.
- [Lectures on Polytopes](https://doi.org/10.1007/978-1-4613-8431-1) - Günter M. Ziegler, 1995, sách, Springer. A graduate text on polytopes, with the Minkowski-Weyl theorem, face lattices, shellings, the Dehn-Sommerville relations, Gale diagrams and fans.

## Các chương trong kế hoạch

1 The theorems of Carathéodory, Radon and Helly; 2 Convex bodies, support functions, the Hausdorff metric and the Blaschke selection theorem; 3 Polytopes and the Minkowski-Weyl theorem; 4 The face lattice, Euler's relation, the Dehn-Sommerville relations and shellings; 5 The Brunn-Minkowski inequality; 6 Mixed volumes and Steiner's formula; 7 The Alexandrov-Fenchel inequality; 8 The isoperimetric inequality and symmetrization; 9 John's theorem on the ellipsoid of maximal volume; 10 Polar bodies and the Blaschke-Santaló inequality; 11 The Minkowski problem; 12 Valuations and Hadwiger's theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Polytopes](https://doi.org/10.1007/978-1-4613-8431-1) - Günter M. Ziegler, 1995, sách, Springer. A graduate text on polytopes, with the Minkowski-Weyl theorem, face lattices, shellings, the Dehn-Sommerville relations, Gale diagrams and fans.
- [A Course in Convexity](https://doi.org/10.1090/gsm/054) - Alexander Barvinok, 2002, sách, American Mathematical Society. A graduate course on convex sets, polarity, the theorems of Helly and Carathéodory, ellipsoids and John's theorem, with applications to optimization and lattices.
- [Convex and Discrete Geometry](https://doi.org/10.1007/978-3-540-71133-9) - Peter M. Gruber, 2007, sách, Springer. A survey text on convex functions and bodies, the Brunn-Minkowski theory, symmetrization, polytopes, the geometry of numbers and packings.
- [Convex Bodies: The Brunn-Minkowski Theory](https://doi.org/10.1017/CBO9781139003858) - Rolf Schneider, 2013, sách, Cambridge University Press. The second expanded edition of a book on convex bodies, with support functions, mixed volumes, the Alexandrov-Fenchel inequality, the Minkowski problem and valuations.

## Nguồn trong kế hoạch

Schneider, Convex Bodies: The Brunn-Minkowski Theory (2014); Ziegler, Lectures on Polytopes (1995); Gruber, Convex and Discrete Geometry (2007); Barvinok, A Course in Convexity (2002).

### Nghiên cứu gần đây trong kế hoạch

A counterexample to the Hirsch conjecture on the diameter of polytopes (Santos, 2012). The g-conjecture for simplicial spheres (Adiprasito, 2018; another proof by Papadakis and Petrotou). The extremal polytopes of the Alexandrov-Fenchel inequality (Shenfeld and van Handel, 2023). The log-Brunn-Minkowski inequality in the plane and its conjecture in higher dimensions (Böröczky, Lutwak, Yang and Zhang, 2012). Mahler's conjecture for symmetric bodies in dimension 3 (Iriyeh and Shibata, 2020). As of December 2026 no refereed proof is known of these two conjectures in every dimension; preprints of OpenAI of September 2026 claim both. G42 continues in high dimension.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Convex` (`Hull`, `Caratheodory.lean`, `Radon.lean` with Helly's theorem, `KreinMilman.lean`, `Body.lean`, `Gauge.lean`, `Cone`, `Exposed.lean`, `Extreme.lean`), `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`. There is no Brunn-Minkowski inequality and there are no mixed volumes.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
