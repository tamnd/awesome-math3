# G24 Olympiad Geometry

Trang này bằng tiếng Anh: [English](../../volumes/G24-olympiad-geometry.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G24

Trung học phổ thông, lớp 10 đến 12. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [S24 Tiền giải tích](../volumes/S24-precalculus.md).

Đọc tiếp: [G2 Hình học cổ điển](../volumes/G2-classical-geometry.md).

## Vì sao nên đọc

An olympiad problem asks you to prove that three points lie on one line, or that four points lie on one circle, in a figure where no school theorem gives the answer. This volume gives you the tools that solve such problems, from angle chasing to inversion, and teaches you to choose the right tool for the figure in front of you.

**Cột mốc.** Feuerbach's theorem: the nine-point circle of a triangle touches the incircle and the three excircles. The volume proves it by an inversion that fixes the incircle and one excircle, and again in barycentric coordinates.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Задачи по планиметрии](https://old.mccme.ru/free-books/prasolov/planim5.pdf) - Viktor V. Prasolov, 2006, sách (miễn phí), MCCME. Prasolov's Problems in Plane Geometry, fifth Russian edition, about 1900 problems above the school level with full solutions; the plan names its English translation, Problems in Plane and Solid Geometry.
- [Euclidean Geometry in Mathematical Olympiads](https://doi.org/10.5948/9781614444114) - Evan Chen, 2016, sách, American Mathematical Society. An olympiad text with chapters on angle chasing, circles, lengths and ratios, complex numbers, barycentric coordinates, inversion, projective geometry and complete quadrilaterals, with hints and selected solutions.
- **Modern Geometry: An Elementary Treatise on the Geometry of the Triangle and the Circle** - Roger A. Johnson, 1929, sách, Houghton Mifflin. A classical treatise on the geometry of the triangle and the circle, reprinted by Dover as Advanced Euclidean Geometry; the ISBN is the 2007 Dover printing.

## Các chương trong kế hoạch

1 What the school course gives you, and directed angles; 2 Cyclic quadrilaterals and angle chasing; 3 The power of a point and the radical axis; 4 Ceva and Menelaus; 5 The circles of a triangle: the Euler line, the nine-point circle, the incircle, the excircles and the Simson line; 6 Homothety and spiral similarity; 7 Lengths by trigonometry: Ptolemy, Stewart and Ceva in sines; 8 Complex numbers as coordinates; 9 Barycentric coordinates; 10 Inversion; 11 Poles, polars, cross ratio and harmonic division; 12 Pascal, Brianchon and Feuerbach.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Задачи по планиметрии](https://old.mccme.ru/free-books/prasolov/planim5.pdf) - Viktor V. Prasolov, 2006, sách (miễn phí), MCCME. Prasolov's Problems in Plane Geometry, fifth Russian edition, about 1900 problems above the school level with full solutions; the plan names its English translation, Problems in Plane and Solid Geometry.
- **Modern Geometry: An Elementary Treatise on the Geometry of the Triangle and the Circle** - Roger A. Johnson, 1929, sách, Houghton Mifflin. A classical treatise on the geometry of the triangle and the circle, reprinted by Dover as Advanced Euclidean Geometry; the ISBN is the 2007 Dover printing.
- [Euclidean Geometry in Mathematical Olympiads](https://doi.org/10.5948/9781614444114) - Evan Chen, 2016, sách, American Mathematical Society. An olympiad text with chapters on angle chasing, circles, lengths and ratios, complex numbers, barycentric coordinates, inversion, projective geometry and complete quadrilaterals, with hints and selected solutions.

## Nguồn trong kế hoạch

Coxeter and Greitzer, Geometry Revisited (1967); Chen, Euclidean Geometry in Mathematical Olympiads (2016); Johnson, Advanced Euclidean Geometry (1929); Prasolov, Problems in Plane and Solid Geometry.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Geometry/Euclidean` (`Circumcenter.lean`, `Incenter`, `NinePointCircle.lean`, `MongePoint.lean`, `Inversion`, `Sphere/Power.lean`, `Sphere/PolePolar.lean`, `Sphere/Ptolemy.lean`, `Sphere/Tangent.lean`, `Angle/Oriented`), `Mathlib/LinearAlgebra/AffineSpace/Ceva.lean`. Feuerbach's theorem is not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
