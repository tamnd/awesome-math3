# C30 Topological Data Analysis

Trang này bằng tiếng Anh: [English](../../volumes/C30-topological-data-analysis.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C30

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md), [C5 Phân tích dữ liệu](../volumes/C5-data-analysis.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md).

## Vì sao nên đọc

Data often have shape, such as loops, voids and branches, that statistics of points do not see. Persistent homology measures this shape at every scale at once, and its stability theorems make it a tool that is safe to apply to noisy data.

**Cột mốc.** The isometry theorem: the interleaving distance between persistence modules equals the bottleneck distance between their barcodes.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Computational Topology for Data Analysis](https://www.cs.purdue.edu/homes/tamaldey/book/CTDAbook/CTDAbook.html) - Tamal Krishna Dey và Yusu Wang, 2022, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781009099950). A text on persistent homology and its algorithms, with zigzag and multiparameter persistence, Reeb graphs, Mapper, discrete Morse theory and graph data; the authors give a free pre-publication copy.
- [The Structure and Stability of Persistence Modules](https://doi.org/10.1007/978-3-319-42545-0) - Frédéric Chazal, Vin de Silva và cs., 2016, sách (miễn phí), Springer. A short book on persistence modules over the real line, with measures on rectangles, decomposition into intervals and a full proof that interleaving distance equals bottleneck distance, the milestone of the volume.
- [Persistence Theory: From Quiver Representations to Data Analysis](https://doi.org/10.1090/surv/209) - Steve Oudot, 2015, sách, American Mathematical Society. A monograph that derives barcodes from quiver representations, proves the isometry theorem, and treats zigzag persistence and the use of persistence for data analysis.
- [Computational Topology: An Introduction](https://doi.org/10.1090/mbk/069) - Herbert Edelsbrunner và John Harer, 2010, sách, American Mathematical Society. A course text on complexes, homology, Morse functions and persistent homology, with the persistence algorithm and the stability of persistence diagrams.

## Các chương trong kế hoạch

1 The shape of point clouds; 2 Čech, Rips, Delaunay and alpha complexes, and the nerve theorem; 3 Homology by matrix reduction; 4 Persistence modules and the structure theorem; 5 Computing persistence: clearing, cohomology and Ripser; 6 Stability and the isometry theorem; 7 Zigzag persistence and quiver representations; 8 Statistics on barcodes; 9 Vectorizations and kernels; 10 Mapper and Reeb graphs; 11 Random complexes; 12 Multiparameter persistence.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Structure and Stability of Persistence Modules](https://doi.org/10.1007/978-3-319-42545-0) - Frédéric Chazal, Vin de Silva và cs., 2016, sách (miễn phí), Springer. A short book on persistence modules over the real line, with measures on rectangles, decomposition into intervals and a full proof that interleaving distance equals bottleneck distance, the milestone of the volume.
- [Computational Topology for Data Analysis](https://www.cs.purdue.edu/homes/tamaldey/book/CTDAbook/CTDAbook.html) - Tamal Krishna Dey và Yusu Wang, 2022, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781009099950). A text on persistent homology and its algorithms, with zigzag and multiparameter persistence, Reeb graphs, Mapper, discrete Morse theory and graph data; the authors give a free pre-publication copy.
- [Computational Topology: An Introduction](https://doi.org/10.1090/mbk/069) - Herbert Edelsbrunner và John Harer, 2010, sách, American Mathematical Society. A course text on complexes, homology, Morse functions and persistent homology, with the persistence algorithm and the stability of persistence diagrams.
- [Persistence Theory: From Quiver Representations to Data Analysis](https://doi.org/10.1090/surv/209) - Steve Oudot, 2015, sách, American Mathematical Society. A monograph that derives barcodes from quiver representations, proves the isometry theorem, and treats zigzag persistence and the use of persistence for data analysis.
- [Stability of Persistence Diagrams](https://doi.org/10.1007/s00454-006-1276-5) - David Cohen-Steiner, Herbert Edelsbrunner và cs., 2007, bài báo, Discrete & Computational Geometry. Proves that the persistence diagrams of two tame functions differ in bottleneck distance by at most the sup-norm distance of the functions.

## Nguồn trong kế hoạch

Edelsbrunner and Harer, *Computational Topology* (2010); Oudot, *Persistence Theory: From Quiver Representations to Data Analysis* (2015); Chazal, de Silva, Glisse and Oudot, *The Structure and Stability of Persistence Modules* (2016); Dey and Wang, *Computational Topology for Data Analysis* (2022).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Herbert Edelsbrunner** - Các tập: [C30](../volumes/C30-topological-data-analysis.md). Số công trình được trích dẫn: 2.
- **John Harer** - Các tập: [C30](../volumes/C30-topological-data-analysis.md). Số công trình được trích dẫn: 2.
- **Steve Oudot** - Các tập: [C30](../volumes/C30-topological-data-analysis.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Cohen-Steiner, Edelsbrunner and Harer (2007) proved the stability theorem, and Chazal, Cohen-Steiner, Glisse, Guibas and Oudot (2009) proved it for interleavings. Lesnick (2015) proved the isometry theorem for multiparameter modules, and Bauer and Lesnick (2015) gave a proof by induced matchings. Bauer (2021) built Ripser. Bubenik (2015) gave a vectorization of barcodes for statistics, and Fasy, Lecci, Rinaldo, Wasserman, Balakrishnan and Singh (2014) gave confidence sets. Singh, Mémoli and Carlsson (2007) introduced Mapper. Kahle and others found the homology of random complexes, and Hiraoka, Shirai and Trinh found limit theorems for persistence diagrams. Carlsson, Ishkhanov, de Silva and Zomorodian (2008) found a Klein bottle in natural images, and Gardner et al. (2022) found a torus in grid cell activity. Mischaikow and Nanda (2013) used discrete Morse theory to speed up computation. Signed barcodes are a new invariant for multiparameter persistence.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/AlgebraicTopology/SingularHomology`, `Mathlib/Analysis/Convex/SimplicialComplex`; no persistent homology.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
