# C14 Quantum Mechanics

Trang này bằng tiếng Anh: [English](../../volumes/C14-quantum-mechanics.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C14

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N12 Lý thuyết phổ](../volumes/N12-spectral-theory.md), [A9 Đại số Lie](../volumes/A9-lie-algebras.md), [C8 Cơ học cổ điển](../volumes/C8-classical-mechanics.md).

Đọc tiếp: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [C38 Quantum Computation](../volumes/C38-quantum-computation.md).

## Vì sao nên đọc

Quantum mechanics is the theory of atoms, and its mathematics is the spectral theory of self-adjoint operators and the representations of Lie algebras. This volume states the axioms, solves the standard systems exactly and proves the theorems that make atoms stable.

**Cột mốc.** Kato's theorem that atomic Hamiltonians are self-adjoint, and the HVZ theorem on their essential spectrum.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Quantum Mechanics for Mathematicians](https://doi.org/10.1090/gsm/095) - Leon A. Takhtajan, 2008, sách, American Mathematical Society. A graduate text that goes from classical mechanics to the axioms of quantum mechanics, the harmonic oscillator, the hydrogen atom and the path integral formulation.

## Các chương trong kế hoạch

1 States, observables and measurement; 2 Self-adjoint operators and Stone's theorem; 3 The Schrödinger equation and free motion; 4 The harmonic oscillator; 5 Angular momentum and su(2); 6 The hydrogen atom; 7 Spin and identical particles; 8 Perturbation theory; 9 Scattering theory; 10 Fock space and the Pauli principle; 11 Atoms: Kato's theorem and the HVZ theorem; 12 The semiclassical limit.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Quantum Mechanics for Mathematicians](https://doi.org/10.1090/gsm/095) - Leon A. Takhtajan, 2008, sách, American Mathematical Society. A graduate text that goes from classical mechanics to the axioms of quantum mechanics, the harmonic oscillator, the hydrogen atom and the path integral formulation.
- [Spectral gaps without the pressure condition](https://doi.org/10.4007/annals.2018.187.3.5) - Jean Bourgain và Semyon Dyatlov, 2018, bài báo (miễn phí), Annals of Mathematics. The paper that proves the fractal uncertainty principle for limit sets of Fuchsian groups and uses it to get a spectral gap for convex co-compact hyperbolic surfaces.
- [Semiclassical measures on hyperbolic surfaces have full support](https://doi.org/10.4310/ACTA.2018.v220.n2.a3) - Semyon Dyatlov và Long Jin, 2018, bài báo (miễn phí), Acta Mathematica. The paper that uses the fractal uncertainty principle to prove that every semiclassical limit of Laplace eigenfunctions on a compact hyperbolic surface charges every open set.
- [Mass equidistribution for Hecke eigenforms](https://doi.org/10.4007/annals.2010.172.1517) - Roman Holowinsky và Kannan Soundararajan, 2010, bài báo, Annals of Mathematics. Proves quantum unique ergodicity for holomorphic Hecke eigenforms by two methods that cover each other's failures.
- [Undecidability of the spectral gap](https://doi.org/10.1038/nature16059) - Toby S. Cubitt, David Perez-Garcia và cs., 2015, bài báo, Nature. The paper that proves that no algorithm decides whether a translation-invariant quantum spin Hamiltonian on a two-dimensional lattice is gapped or gapless.

## Nguồn trong kế hoạch

Hall, *Quantum Theory for Mathematicians* (2013); Teschl, *Mathematical Methods in Quantum Mechanics* (2nd edition, 2014); Takhtajan, *Quantum Mechanics for Mathematicians* (2008).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Semyon Dyatlov** - Các tập: [N12](../volumes/N12-spectral-theory.md), [C14](../volumes/C14-quantum-mechanics.md). Số công trình được trích dẫn: 3.

### Nghiên cứu gần đây trong kế hoạch

Frank, Hundertmark, Jex and Nam (2021) improved the constant in the Lieb-Thirring inequality. Bourgain and Dyatlov (2018) proved a fractal uncertainty principle, and Dyatlov and Jin (2018) used it to prove that semiclassical measures on hyperbolic surfaces have full support. Holowinsky and Soundararajan (2010) proved quantum unique ergodicity for holomorphic Hecke eigenforms. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap problem is undecidable. As of December 2026 no refereed proof is known of the ionization conjecture, or of extended states for the Anderson model in three dimensions. Preprints of OpenAI of September 2026 claim both.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Analysis/Fourier/FourierTransform.lean`, `Mathlib/Analysis/Distribution/SchwartzSpace`; little support for unbounded operators in physics.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
