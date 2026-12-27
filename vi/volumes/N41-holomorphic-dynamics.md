# N41 Holomorphic Dynamics

Trang này bằng tiếng Anh: [English](../../volumes/N41-holomorphic-dynamics.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N41

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N10 Hệ động lực](../volumes/N10-dynamical-systems.md), [N29 Geometric Function Theory](../volumes/N29-geometric-function-theory.md).

## Vì sao nên đọc

Iterating z ↦ z² + c gives the Mandelbrot set, one of the most studied objects in mathematics. Complex analysis makes the dynamics rigid enough to prove strong theorems, and quasiconformal maps let you cut and paste dynamical systems. The main open problem, whether the Mandelbrot set is locally connected, drives the field.

**Cột mốc.** Density of hyperbolicity in the real quadratic family, proved by Lyubich and by Graczyk and Świątek (1997).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Complex Dynamics and Renormalization](https://people.math.harvard.edu/~ctm/papers/home/text/papers/real/real.pdf) - Curtis T. McMullen, 1994, sách (miễn phí), Princeton University Press. The renormalization of quadratic polynomials and the rigidity of their Julia sets, with quasiconformal maps, polynomial-like maps and the Sullivan dictionary to Kleinian groups.
- [Quasiconformal Surgery in Holomorphic Dynamics](https://doi.org/10.1017/CBO9781107337602) - Bodil Branner và Núria Fagella, 2014, sách, Cambridge University Press. The method of quasiconformal surgery, with the measurable Riemann mapping theorem and many worked surgeries that build new holomorphic maps from old ones.

## Các chương trong kế hoạch

1 Fatou and Julia sets; 2 Fixed points and local linearization: Koenigs, Böttcher and Siegel; 3 Sullivan's theorem on wandering domains; 4 Classification of Fatou components; 5 The Mandelbrot set: connectedness and external rays; 6 Yoccoz puzzles and local connectivity; 7 Quasiconformal surgery; 8 Renormalization and Feigenbaum universality; 9 Density of hyperbolicity in the real quadratic family; 10 Thurston's characterization of rational maps; 11 Julia sets of positive area; 12 Transcendental dynamics; 13 Holomorphic dynamics in several variables.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Complex Dynamics and Renormalization](https://people.math.harvard.edu/~ctm/papers/home/text/papers/real/real.pdf) - Curtis T. McMullen, 1994, sách (miễn phí), Princeton University Press. The renormalization of quadratic polynomials and the rigidity of their Julia sets, with quasiconformal maps, polynomial-like maps and the Sullivan dictionary to Kleinian groups.
- [Quasiconformal Surgery in Holomorphic Dynamics](https://doi.org/10.1017/CBO9781107337602) - Bodil Branner và Núria Fagella, 2014, sách, Cambridge University Press. The method of quasiconformal surgery, with the measurable Riemann mapping theorem and many worked surgeries that build new holomorphic maps from old ones.
- [Quadratic Julia sets with positive area](https://arxiv.org/abs/math/0605514) - Xavier Buff và Arnaud Chéritat, 2012, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2012.176.2.1). The proof that some quadratic polynomials have Julia sets of positive Lebesgue measure, with Siegel disks, Cremer points and parabolic implosion.

## Nguồn trong kế hoạch

Milnor, *Dynamics in One Complex Variable* (3rd edition, 2006); Carleson and Gamelin, *Complex Dynamics* (1993); McMullen, *Complex Dynamics and Renormalization* (1994); Branner and Fagella, *Quasiconformal Surgery in Holomorphic Dynamics* (2014).

### Nghiên cứu gần đây trong kế hoạch

Kozlovski, Shen and van Strien (Annals of Mathematics, 2007): density of hyperbolicity for real polynomials. Rottenfusser, Rückert, Rempe and Schleicher (Annals of Mathematics, 2011): dynamic rays of entire functions of bounded type. Buff and Chéritat (Annals of Mathematics, 2012): quadratic Julia sets of positive area. Bishop (Acta Mathematica, 2015): quasiconformal folding and an entire function with a wandering domain in the Eremenko-Lyubich class. Astorg, Buff, Dujardin, Peters and Raissy (Annals of Mathematics, 2016): a polynomial map of ℂ^2 with a wandering Fatou component. Avila and Lyubich (Annals of Mathematics, 2022): Feigenbaum Julia sets of positive area. Open: local connectivity of the Mandelbrot set (MLC).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Dynamics` (`PeriodicPts`, `FixedPoints`); little support for complex dynamics.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
