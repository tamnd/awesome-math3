# G27 Dimension and Continua

Trang này bằng tiếng Anh: [English](../../volumes/G27-dimension-and-continua.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G27

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md).

Đọc tiếp: [G43 Set-Theoretic Topology](../volumes/G43-set-theoretic-topology.md).

## Vì sao nên đọc

Peano's curve fills a square, so what does dimension mean? This volume gives three answers, shows that they agree for separable metric spaces, and proves that R^n has dimension n. Then it opens the strange compact spaces that topology has found: the pseudo-arc, the Hilbert cube and the spaces built from them.

**Cột mốc.** The Menger-Nöbeling theorem: every compact metric space of dimension n embeds in R^{2n+1}.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **The Infinite-Dimensional Topology of Function Spaces** - Jan van Mill, 2001, sách, North-Holland. A graduate text with chapters on combinatorial topology, dimension theory, ANR theory, infinite-dimensional topology and function spaces, the material of chapters 9 and 12 of the volume.
- **Theory of Dimensions, Finite and Infinite** - Ryszard Engelking, 1995, sách, Heldermann. A reference on dimension theory, with the covering and inductive dimensions of separable metric spaces and of general spaces, and the theory of infinite-dimensional spaces.
- **Continuum Theory: An Introduction** - Sam B. Nadler, Jr., 1992, sách, Marcel Dekker. An introduction to continuum theory, the study of compact connected metric spaces, for the chapters on continua of the volume.
- [Dimension Theory](https://doi.org/10.1515/9781400875665) - Witold Hurewicz và Henry Wallman, 1941, sách, Princeton University Press. The classical text on the dimension of separable metric spaces, with the dimension of Euclidean spaces, the covering and imbedding theorems, mappings into spheres and homology and dimension.

## Các chương trong kế hoạch

1 Peano curves and the invariance of domain; 2 Paracompact spaces and Stone's theorem; 3 The Stone-Čech compactification; 4 Covering dimension; 5 The inductive dimensions and where they agree; 6 R^n has dimension n; 7 The Menger-Nöbeling theorem; 8 Cohomological dimension; 9 Absolute retracts and absolute neighbourhood retracts; 10 Continua, indecomposable continua and the pseudo-arc; 11 Homogeneous continua; 12 The Hilbert cube and the theorems of Anderson and Toruńczyk.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Dimension Theory](https://doi.org/10.1515/9781400875665) - Witold Hurewicz và Henry Wallman, 1941, sách, Princeton University Press. The classical text on the dimension of separable metric spaces, with the dimension of Euclidean spaces, the covering and imbedding theorems, mappings into spheres and homology and dimension.
- **Continuum Theory: An Introduction** - Sam B. Nadler, Jr., 1992, sách, Marcel Dekker. An introduction to continuum theory, the study of compact connected metric spaces, for the chapters on continua of the volume.
- **Theory of Dimensions, Finite and Infinite** - Ryszard Engelking, 1995, sách, Heldermann. A reference on dimension theory, with the covering and inductive dimensions of separable metric spaces and of general spaces, and the theory of infinite-dimensional spaces.
- **The Infinite-Dimensional Topology of Function Spaces** - Jan van Mill, 2001, sách, North-Holland. A graduate text with chapters on combinatorial topology, dimension theory, ANR theory, infinite-dimensional topology and function spaces, the material of chapters 9 and 12 of the volume.

## Nguồn trong kế hoạch

Engelking, Theory of Dimensions, Finite and Infinite (1995); Hurewicz and Wallman, Dimension Theory (1941); Nadler, Continuum Theory (1992); van Mill, The Infinite-Dimensional Topology of Function Spaces (2001).

### Nghiên cứu gần đây trong kế hoạch

The classification of homogeneous plane continua: the point, the circle, the pseudo-arc and the circle of pseudo-arcs (Hoehn and Oversteegen, 2016). The Hilbert-Smith conjecture for 3-manifolds (Pardon, 2013). As of December 2026 no refereed proof is known of the Hilbert-Smith conjecture in dimension 4 and above; a preprint of OpenAI of September 2026 claims one (`openai2026ab`). A compact space whose cohomological dimension differs from its covering dimension (Dranishnikov, 1988) and the later theory of extension dimension.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/Compactification/StoneCech.lean`, `Mathlib/Topology/InductiveDimension`, `Mathlib/Topology/SmallInductiveDimension.lean`, `Mathlib/Topology/PartitionOfUnity.lean`, `Mathlib/Topology/Instances/CantorSet.lean`. There is no covering dimension theory and no continuum theory.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
