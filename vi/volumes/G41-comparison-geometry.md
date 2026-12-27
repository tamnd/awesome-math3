# G41 Comparison Geometry

Trang này bằng tiếng Anh: [English](../../volumes/G41-comparison-geometry.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G41

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N21 Optimal Transport](../volumes/N21-optimal-transport.md).

## Vì sao nên đọc

A lower bound on curvature gives you control of volume, diameter and topology, and that control survives limits of spaces that are no longer manifolds. This volume teaches you comparison geometry from Bishop-Gromov to the structure of limits of manifolds with Ricci curvature bounded below.

**Cột mốc.** The almost splitting theorem of Cheeger and Colding, and with it their structure theory for limits of manifolds with Ricci curvature bounded below.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [A Course in Metric Geometry](https://doi.org/10.1090/gsm/033) - Dmitri Burago, Yuri Burago và cs., 2001, sách, American Mathematical Society. A graduate text on length spaces, Gromov-Hausdorff convergence and Alexandrov spaces with curvature bounded below and above, the metric side of comparison geometry.
- **Metric Structures for Riemannian and Non-Riemannian Spaces** - Mikhail Gromov, 1999, sách, Birkhäuser Boston. The English edition of Gromov's book on length structures, Gromov-Hausdorff convergence, the precompactness theorem, pinching and collapse, and concentration of measure, with appendices by M. Katz and S. Semmes.

## Các chương trong kế hoạch

1 Rauch, Toponogov and Bochner from G8; 2 Laplacian comparison and the Bishop-Gromov inequality; 3 The splitting theorem of Cheeger and Gromoll; 4 The soul theorem; 5 Gromov-Hausdorff convergence and Gromov's precompactness theorem; 6 Alexandrov spaces with curvature bounded below; 7 Finiteness theorems and collapsing; 8 Almost splitting and the volume cone theorem; 9 Regularity of Ricci limit spaces and the codimension 4 theorem of Cheeger and Naber; 10 Milnor's conjecture on fundamental groups and its counterexample; 11 Ricci limit spaces as RCD spaces; 12 Positive sectional curvature: the conjectures of Hopf and what is known.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- **Metric Structures for Riemannian and Non-Riemannian Spaces** - Mikhail Gromov, 1999, sách, Birkhäuser Boston. The English edition of Gromov's book on length structures, Gromov-Hausdorff convergence, the precompactness theorem, pinching and collapse, and concentration of measure, with appendices by M. Katz and S. Semmes.
- [A Course in Metric Geometry](https://doi.org/10.1090/gsm/033) - Dmitri Burago, Yuri Burago và cs., 2001, sách, American Mathematical Society. A graduate text on length spaces, Gromov-Hausdorff convergence and Alexandrov spaces with curvature bounded below and above, the metric side of comparison geometry.
- [Metric measure spaces with Riemannian Ricci curvature bounded from below](https://arxiv.org/abs/1109.0222) - Luigi Ambrosio, Nicola Gigli và cs., 2014, bài báo (miễn phí), Duke Mathematical Journal. [doi](https://doi.org/10.1215/00127094-2681605). Defines the RCD condition, a lower Ricci bound for metric measure spaces with a linear heat flow, and shows that it is stable under measured Gromov-Hausdorff convergence.
- [Regularity of Einstein manifolds and the codimension 4 conjecture](https://arxiv.org/abs/1406.6534) - Jeff Cheeger và Aaron Naber, 2015, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2015.182.3.5). Proves that noncollapsed limits of manifolds with bounded Ricci curvature are smooth off a closed set of codimension 4, the theorem of chapter 9.

## Nguồn trong kế hoạch

Petersen, Riemannian Geometry (2016); Burago, Burago and Ivanov, A Course in Metric Geometry (2001); Cheeger and Ebin, Comparison Theorems in Riemannian Geometry (1975); Gromov, Metric Structures for Riemannian and Non-Riemannian Spaces (1999).

### Nghiên cứu gần đây trong kế hoạch

Regularity of Einstein manifolds and the codimension 4 conjecture (Cheeger and Naber, 2015). The structure of fundamental groups under a lower Ricci bound (Kapovitch and Wilking). A complete manifold with nonnegative Ricci curvature and a fundamental group that is not finitely generated (Bruè, Naber and Semola, 2023). The theory of RCD spaces (Ambrosio, Gigli and Savaré, 2014) and their structure (Mondino and Naber, 2019). Constant dimension of RCD spaces (Bruè and Semola). Open: the Hopf conjectures on S^2 × S^2 and on the Euler characteristic of manifolds of positive curvature.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/MetricSpace/GromovHausdorff.lean`, `Mathlib/Topology/MetricSpace/HausdorffDistance.lean`. Little support for curvature.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
