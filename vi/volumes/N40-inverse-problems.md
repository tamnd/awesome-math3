# N40 Inverse Problems

Trang này bằng tiếng Anh: [English](../../volumes/N40-inverse-problems.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N40

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md), [N24 Phương trình tích phân](../volumes/N24-integral-equations.md).

## Vì sao nên đọc

A CT scanner measures integrals of the density of the body along lines and must recover the density. Electrical impedance imaging measures voltages on the skin and must recover the conductivity inside. Inverse problems ask whether such data fix the unknown, how stably, and how to compute it; microlocal analysis and complex geometrical optics give the answers.

**Cột mốc.** The theorem of Sylvester and Uhlmann (1987): in dimension 3 and higher, the Dirichlet-to-Neumann map determines a smooth conductivity, proved by complex geometrical optics solutions.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Geometric Inverse Problems](https://doi.org/10.1017/9781009039901) - Gabriel P. Paternain, Mikko Salo và cs., 2023, sách, Cambridge University Press. The X-ray transform and tensor tomography on simple surfaces, with the transport equation, Fourier analysis on the circle bundle and boundary rigidity.

## Các chương trong kế hoạch

1 Ill-posed problems and regularization; 2 The Radon transform and computed tomography; 3 The X-ray transform on manifolds; 4 Calderón's problem; 5 Complex geometrical optics solutions; 6 Calderón's problem in the plane; 7 Conductivities of low regularity; 8 Boundary rigidity and lens rigidity; 9 Local inversion by microlocal analysis; 10 Inverse problems for hyperbolic equations and the boundary control method; 11 Nonlinear interactions and the recovery of spacetime; 12 Stability and statistical methods.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Geometric Inverse Problems](https://doi.org/10.1017/9781009039901) - Gabriel P. Paternain, Mikko Salo và cs., 2023, sách, Cambridge University Press. The X-ray transform and tensor tomography on simple surfaces, with the transport equation, Fourier analysis on the circle bundle and boundary rigidity.
- [Uniqueness in Calderón's problem with Lipschitz conductivities](https://arxiv.org/abs/1108.6068) - Boaz Haberman và Daniel Tataru, 2013, bài báo (miễn phí), Duke Mathematical Journal. [doi](https://doi.org/10.1215/00127094-2019591). The proof of uniqueness in the Calderón problem for Lipschitz conductivities close to constant in dimension three and higher, with Bourgain type spaces for complex geometric optics.
- [The inverse problem for the local geodesic ray transform](https://arxiv.org/abs/1210.2084) - Gunther Uhlmann và András Vasy, 2016, bài báo (miễn phí), Inventiones Mathematicae. [doi](https://doi.org/10.1007/s00222-015-0631-7). The proof that the geodesic ray transform is locally invertible near a strictly convex boundary point, with the scattering calculus of Melrose and an artificial boundary.
- [Calderón's inverse conductivity problem in the plane](https://doi.org/10.4007/annals.2006.163.265) - Kari Astala và Lassi Päivärinta, 2006, bài báo, Annals of Mathematics. The proof that the Dirichlet to Neumann map fixes any bounded measurable conductivity in a plane domain, with quasiconformal maps and complex geometric optics solutions.

## Nguồn trong kế hoạch

Natterer, *The Mathematics of Computerized Tomography* (1986); Isakov, *Inverse Problems for Partial Differential Equations* (3rd edition, 2017); Paternain, Salo and Uhlmann, *Geometric Inverse Problems* (2023).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Gunther Uhlmann** - Các tập: [N40](../volumes/N40-inverse-problems.md). Số công trình được trích dẫn: 2.

## Nghiên cứu gần đây trong kế hoạch

Astala and Päivärinta (Annals of Mathematics, 2006): Calderón's problem in the plane for bounded conductivities. Haberman and Tataru (Duke, 2013) and Haberman (2015): uniqueness for conductivities of low regularity. Caro and Rogers: uniqueness for Lipschitz conductivities. Uhlmann and Vasy (Inventiones, 2016): local inversion of the geodesic X-ray transform. Kurylev, Lassas and Uhlmann (Inventiones, 2018): nonlinear waves determine the topology and geometry of a spacetime. Stefanov, Uhlmann and Vasy (2021): local and global boundary rigidity. Paternain, Salo and Uhlmann (2023): a book on geometric inverse problems in dimension 2.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
