# N27 Smooth Dynamical Systems

Trang này bằng tiếng Anh: [English](../../volumes/N27-smooth-dynamical-systems.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N27

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N16 Lý thuyết ergodic](../volumes/N16-ergodic-theory.md), [G4 Đa tạp](../volumes/G4-manifolds.md).

Đọc tiếp: [N42 Smooth Ergodic Theory and Rigidity](../volumes/N42-smooth-ergodic-theory-rigidity.md), [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md).

## Vì sao nên đọc

N10 shows chaos in examples. This volume gives the general theory for smooth maps and flows: hyperbolic systems, which are chaotic and stable at the same time, the symbolic codings that make them computable, and the invariant measures that describe their statistics.

**Cột mốc.** Anosov's theorem that Anosov diffeomorphisms are structurally stable, with Bowen's Markov partitions and the unique equilibrium states they give.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms](https://doi.org/10.1007/BFb0081279) - Rufus Bowen, 1975, sách, Springer. A short text that builds Gibbs measures and equilibrium states for Axiom A diffeomorphisms with Markov partitions and symbolic dynamics.

## Các chương trong kế hoạch

1 Hyperbolic fixed points and the stable manifold theorem; 2 Hyperbolic sets and shadowing; 3 Anosov diffeomorphisms and flows; 4 Structural stability; 5 Axiom A and Smale's spectral decomposition; 6 Markov partitions and symbolic coding; 7 Thermodynamic formalism: pressure and equilibrium states; 8 SRB measures; 9 Circle diffeomorphisms and Denjoy's theorem; 10 Normal forms and center manifolds; 11 Local bifurcations; 12 KAM theory; 13 Partial hyperbolicity.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms](https://doi.org/10.1007/BFb0081279) - Rufus Bowen, 1975, sách, Springer. A short text that builds Gibbs measures and equilibrium states for Axiom A diffeomorphisms with Markov partitions and symbolic dynamics.
- [Symbolic dynamics for surface diffeomorphisms with positive entropy](https://arxiv.org/abs/1105.1650) - Omri Sarig, 2013, bài báo (miễn phí), Journal of the American Mathematical Society. [doi](https://doi.org/10.1090/S0894-0347-2012-00758-9). Builds countable Markov partitions for surface diffeomorphisms with positive topological entropy and uses them to count periodic points and measures of maximal entropy.
- [Measures of maximal entropy for surface diffeomorphisms](https://arxiv.org/abs/1811.02240) - Jérôme Buzzi, Sylvain Crovisier và cs., 2022, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.2.2). Proves that a smooth surface diffeomorphism with positive entropy has finitely many ergodic measures of maximal entropy, and only one in the topologically transitive case.
- [Smooth mixing Anosov flows in dimension three are exponentially mixing](https://arxiv.org/abs/2006.04293) - Masato Tsujii và Zhiyuan Zhang, 2023, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2023.197.1.2). Proves that a smooth topologically mixing Anosov flow on a 3-manifold mixes at an exponential rate, with transfer operators on anisotropic spaces.

## Nguồn trong kế hoạch

Katok and Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems* (1995); Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms* (1975); Palis and de Melo, *Geometric Theory of Dynamical Systems* (1982); Guckenheimer and Holmes, *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields* (1983).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Omri Sarig** - Các tập: [N27](../volumes/N27-smooth-dynamical-systems.md), [N42](../volumes/N42-smooth-ergodic-theory-rigidity.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Smooth mixing Anosov flows in dimension three are exponentially mixing](https://arxiv.org/abs/2006.04293) - Masato Tsujii và Zhiyuan Zhang, 2023, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2023.197.1.2). Proves that a smooth topologically mixing Anosov flow on a 3-manifold mixes at an exponential rate, with transfer operators on anisotropic spaces.
- [Measures of maximal entropy for surface diffeomorphisms](https://arxiv.org/abs/1811.02240) - Jérôme Buzzi, Sylvain Crovisier và cs., 2022, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.2.2). Proves that a smooth surface diffeomorphism with positive entropy has finitely many ergodic measures of maximal entropy, and only one in the topologically transitive case.

### Nghiên cứu gần đây trong kế hoạch

Sarig (Journal of the AMS, 2013) built countable Markov partitions for surface diffeomorphisms with positive entropy. Buzzi, Crovisier and Sarig (Annals of Mathematics, 2022) proved that C^∞ surface diffeomorphisms with positive entropy have finitely many ergodic measures of maximal entropy. Tsujii and Zhang proved exponential mixing for 3-dimensional Anosov flows that are not suspensions.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Dynamics` (`Flow.lean`, `Circle/RotationNumber`, `TopologicalEntropy`), `Mathlib/Geometry/Manifold`; little support for hyperbolic dynamics.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
