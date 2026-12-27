# N25 Differential and Difference Equations in the Complex Domain

Trang này bằng tiếng Anh: [English](../../volumes/N25-differential-difference-equations-complex-domain.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N25

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N23 Hàm đặc biệt, tiệm cận và xấp xỉ](../volumes/N23-special-functions-asymptotics-approximation.md), [N24 Phương trình tích phân](../volumes/N24-integral-equations.md), [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md).

Đọc tiếp: [N38 Painlevé Equations and Riemann-Hilbert Problems](../volumes/N38-painleve-riemann-hilbert.md).

## Vì sao nên đọc

A linear differential equation in the complex plane is known by its singular points and by how its solutions change when you go around them. This volume studies that monodromy, the divergent series that appear at irregular singular points, and the difference equations that behave in the same way, and it ends with the nonlinear Painlevé equations.

**Cột mốc.** The Riemann-Hilbert correspondence: each representation of the fundamental group of the punctured sphere is the monodromy of a linear system with regular singular points (Plemelj), with Bolibruch's counterexample (1989) to the Fuchsian form of Hilbert's 21st problem.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Lectures on Analytic Differential Equations](https://doi.org/10.1090/gsm/086) - Yulij Ilyashenko và Sergei Yakovenko, 2008, sách, American Mathematical Society. A graduate text on analytic differential equations in the complex domain, from normal forms and singular points of planar vector fields to linear systems, Stokes phenomena and polynomial foliations.
- [Painlevé Transcendents: The Riemann-Hilbert Approach](https://doi.org/10.1090/surv/128) - Athanassios S. Fokas, Alexander R. Its và cs., 2006, sách, American Mathematical Society. Treats the Painlevé equations as isomonodromy deformations and finds the asymptotics of their solutions with the Riemann-Hilbert method and Bäcklund transformations.
- [An Introduction to Difference Equations](https://doi.org/10.1007/0-387-27602-5) - Saber Elaydi, 2005, sách, Springer. An introduction to difference equations, with linear systems, stability, the Z-transform, oscillation and the asymptotic behavior of solutions.

## Các chương trong kế hoạch

1 Linear equations in the complex domain and analytic continuation; 2 Regular singular points and the Frobenius method; 3 Fuchsian equations and the Riemann scheme; 4 Monodromy and the hypergeometric equation; 5 The Riemann-Hilbert correspondence and Hilbert's 21st problem; 6 Irregular singular points and formal solutions; 7 The Stokes phenomenon; 8 Borel summation and resurgence; 9 WKB approximation and turning points; 10 Linear difference equations and Birkhoff's theory; 11 q-difference equations; 12 Painlevé equations and isomonodromic deformation; 13 Discrete Painlevé equations.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [An Introduction to Difference Equations](https://doi.org/10.1007/0-387-27602-5) - Saber Elaydi, 2005, sách, Springer. An introduction to difference equations, with linear systems, stability, the Z-transform, oscillation and the asymptotic behavior of solutions.
- [Painlevé Transcendents: The Riemann-Hilbert Approach](https://doi.org/10.1090/surv/128) - Athanassios S. Fokas, Alexander R. Its và cs., 2006, sách, American Mathematical Society. Treats the Painlevé equations as isomonodromy deformations and finds the asymptotics of their solutions with the Riemann-Hilbert method and Bäcklund transformations.
- [Lectures on Analytic Differential Equations](https://doi.org/10.1090/gsm/086) - Yulij Ilyashenko và Sergei Yakovenko, 2008, sách, American Mathematical Society. A graduate text on analytic differential equations in the complex domain, from normal forms and singular points of planar vector fields to linear systems, Stokes phenomena and polynomial foliations.

## Nguồn trong kế hoạch

Ilyashenko and Yakovenko, *Lectures on Analytic Differential Equations* (2008); Wasow, *Asymptotic Expansions for Ordinary Differential Equations* (1965); Elaydi, *An Introduction to Difference Equations* (3rd edition, 2005); Fokas, Its, Kapaev and Novokshenov, *Painlevé Transcendents* (2006).

## Nghiên cứu gần đây trong kế hoạch

Gamayun, Iorgov and Lisovyy (2012) wrote the tau function of Painlevé VI as a series of conformal blocks. Iwaki and Nakanishi linked exact WKB analysis to cluster algebras. Sakai (2001) classified discrete Painlevé equations by rational surfaces, and this classification guides work on discrete integrable systems.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean`, `Mathlib/Analysis/Complex/CauchyIntegral.lean`; little support for monodromy, Borel summation and difference equations.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
