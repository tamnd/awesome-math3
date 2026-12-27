# C42 Electromagnetic Waves and Photonics

Trang này bằng tiếng Anh: [English](../../volumes/C42-electromagnetic-waves-and-photonics.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C42

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C18 Continuum Mechanics and Fields](../volumes/C18-continuum-mechanics-and-fields.md), [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md).

## Vì sao nên đọc

Light and radio waves obey Maxwell's equations, and the design of antennas, photonic crystals and metamaterials depends on their mathematics. This volume treats scattering by obstacles, periodic media and band gaps, Dirac points and topological edge states, and the design of cloaks; the inverse conductivity problem is left to N40.

**Cột mốc.** Fefferman and Weinstein's theorem (2012): Schrödinger operators with honeycomb lattice potentials have Dirac points, and the associated wave packets obey a Dirac equation.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Inverse Acoustic and Electromagnetic Scattering Theory](https://doi.org/10.1007/978-3-030-30351-8) - David Colton và Rainer Kress, 2019, sách, Springer. A text on direct and inverse scattering of acoustic and electromagnetic waves, with integral equation methods, uniqueness, and sampling and factorization methods for the inverse problem.
- [Photonic Crystals: Molding the Flow of Light](https://doi.org/10.1515/9781400828241) - John D. Joannopoulos, Steven G. Johnson và cs., 2008, sách, Princeton University Press. An introduction to photonic crystals, with the Maxwell eigenproblem, Bloch modes, band gaps and defect and surface states.
- [Finite Element Methods for Maxwell's Equations](https://doi.org/10.1093/acprof:oso/9780198508885.001.0001) - Peter Monk, 2003, sách, Oxford University Press. A text on the analysis of finite element methods for Maxwell's equations, with the function spaces H(curl) and H(div), edge elements, error estimates and scattering problems.

## Các chương trong kế hoạch

1 Maxwell's equations and their energy; 2 The Helmholtz equation and radiation conditions; 3 Boundary integral equations; 4 Electromagnetic obstacle scattering; 5 High-frequency asymptotics and diffraction; 6 Inverse scattering: sampling and factorization methods; 7 Floquet-Bloch theory; 8 Band gaps in photonic crystals; 9 Dirac points in honeycomb media; 10 Edge states and topological protection; 11 Transformation optics and cloaking; 12 Subwavelength resonators and metamaterials.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Finite Element Methods for Maxwell's Equations](https://doi.org/10.1093/acprof:oso/9780198508885.001.0001) - Peter Monk, 2003, sách, Oxford University Press. A text on the analysis of finite element methods for Maxwell's equations, with the function spaces H(curl) and H(div), edge elements, error estimates and scattering problems.
- [Photonic Crystals: Molding the Flow of Light](https://doi.org/10.1515/9781400828241) - John D. Joannopoulos, Steven G. Johnson và cs., 2008, sách, Princeton University Press. An introduction to photonic crystals, with the Maxwell eigenproblem, Bloch modes, band gaps and defect and surface states.
- [Inverse Acoustic and Electromagnetic Scattering Theory](https://doi.org/10.1007/978-3-030-30351-8) - David Colton và Rainer Kress, 2019, sách, Springer. A text on direct and inverse scattering of acoustic and electromagnetic waves, with integral equation methods, uniqueness, and sampling and factorization methods for the inverse problem.

## Nguồn trong kế hoạch

Colton and Kress, *Inverse Acoustic and Electromagnetic Scattering Theory* (4th edition, 2019); Monk, *Finite Element Methods for Maxwell's Equations* (2003); Kuchment, "An overview of periodic elliptic operators" (*Bull. AMS*, 2016); Joannopoulos, Johnson, Winn and Meade, *Photonic Crystals: Molding the Flow of Light* (2nd edition, 2008).

### Nghiên cứu gần đây trong kế hoạch

Fefferman and Weinstein (2012) proved the existence of Dirac points in honeycomb media, and Fefferman, Lee-Thorp and Weinstein proved the existence of topologically protected edge states. Drouot proved a bulk-edge correspondence for continuum models. Greenleaf, Lassas and Uhlmann (2003) and Pendry, Schurig and Smith (2006) proposed invisibility cloaks by transformation optics. Kirsch and Grinberg (2008) set out the factorization method. Kuchment (2016) surveyed the spectral theory of periodic operators. Ammari and coworkers built a theory of subwavelength resonators for metamaterials. Many questions on band gaps for general periodic media are open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Fourier`; little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
