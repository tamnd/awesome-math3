# D26 Fine-Grained Complexity

Trang này bằng tiếng Anh: [English](../../volumes/D26-fine-grained-complexity.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D26

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [D14 Độ phức tạp tính toán](../volumes/D14-computational-complexity.md), [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md).

## Vì sao nên đọc

P is too coarse for practice: an n^2 algorithm and an n^1.5 algorithm differ by a factor of a thousand on a million inputs. Fine-grained complexity asks for the exact exponent of each problem, proves the best algorithms (for flows and shortest paths, almost linear since 2022), and links the problems that resist improvement through a small set of conjectures.

**Cột mốc.** The subcubic equivalences of Vassilevska Williams and Williams (2010, J. ACM 2018): all-pairs shortest paths, negative triangle detection, the min-plus product and several other problems either all have truly subcubic algorithms or none does.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Parameterized Algorithms](https://parameterized-algorithms.mimuw.edu.pl/) - Marek Cygan, Fedor V. Fomin và cs., 2015, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-319-21275-3). A graduate text on parameterized algorithms, with kernels, treewidth, important separators and algebraic methods, and lower bounds under ETH and SETH, free as a PDF from the authors.

## Các chương trong kế hoạch

1 Exponents of problems: what is known; 2 Matrix multiplication as a black box: what the exponent omega gives (its theory is in A28); 3 Triangles and all-pairs shortest paths; 4 Shortest paths with negative weights in near-linear time; 5 Maximum flow in almost-linear time; 6 SETH and the orthogonal vectors problem; 7 Edit distance and longest common subsequence; 8 3SUM and its reductions in geometry; 9 Dynamic problems and the OMv conjecture; 10 Parameterized complexity and the exponential time hypothesis; 11 The subcubic equivalences.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Parameterized Algorithms](https://parameterized-algorithms.mimuw.edu.pl/) - Marek Cygan, Fedor V. Fomin và cs., 2015, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-319-21275-3). A graduate text on parameterized algorithms, with kernels, treewidth, important separators and algebraic methods, and lower bounds under ETH and SETH, free as a PDF from the authors.
- [Edit Distance Cannot Be Computed in Strongly Subquadratic Time (Unless SETH is False)](https://doi.org/10.1137/15M1053128) - Arturs Backurs và Piotr Indyk, 2018, bài báo (miễn phí), SIAM Journal on Computing. Reduces satisfiability to edit distance and shows that a strongly subquadratic algorithm for edit distance would refute the Strong Exponential Time Hypothesis.
- [Negative-Weight Single-Source Shortest Paths in Near-linear Time](https://doi.org/10.1109/FOCS54457.2022.00063) - Aaron Bernstein, Danupon Nanongkai và cs., 2022, bài báo hội nghị (miễn phí), 2022 IEEE 63rd Annual Symposium on Foundations of Computer Science (FOCS). A combinatorial algorithm for single-source shortest paths with negative integer weights in near-linear time, by a graph decomposition and elementary combinatorial tools.
- [Subcubic Equivalences Between Path, Matrix, and Triangle Problems](https://doi.org/10.1145/3186893) - Virginia Vassilevska Williams và R. Ryan Williams, 2018, bài báo, Journal of the ACM. Proves that all-pairs shortest paths, negative triangle detection, min-plus product and several other problems either all have truly subcubic algorithms or none does, the milestone of the volume.
- [On some fine-grained questions in algorithms and complexity](https://doi.org/10.1142/9789813272880_0188) - Virginia Vassilevska Williams, 2019, bài báo hội nghị, Proceedings of the International Congress of Mathematicians (ICM 2018). A survey of fine-grained complexity that covers SETH, the 3SUM and APSP hypotheses, the reductions between them and the conditional lower bounds they give.

## Nguồn trong kế hoạch

Vassilevska Williams, On some fine-grained questions in algorithms and complexity (Proc. ICM, 2018); Cygan and others, Parameterized Algorithms (2015).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Virginia Vassilevska Williams** - Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A28](../volumes/A28-tensor-rank.md), [D26](../volumes/D26-fine-grained-complexity.md). Số công trình được trích dẫn: 6.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Negative-Weight Single-Source Shortest Paths in Near-linear Time](https://doi.org/10.1109/FOCS54457.2022.00063) - Aaron Bernstein, Danupon Nanongkai và cs., 2022, bài báo hội nghị (miễn phí), 2022 IEEE 63rd Annual Symposium on Foundations of Computer Science (FOCS). A combinatorial algorithm for single-source shortest paths with negative integer weights in near-linear time, by a graph decomposition and elementary combinatorial tools.

### Nghiên cứu gần đây trong kế hoạch

Backurs and Indyk (2015) showed that edit distance has no strongly subquadratic algorithm unless SETH fails. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Bernstein, Nanongkai and Wulff-Nilsen (2022) computed single-source shortest paths with negative weights in near-linear time. Duan, Mao, Mao, Shu and Yin (2025) broke the sorting barrier for directed single-source shortest paths. The bound on omega was lowered below 2.372 by work of 2023 and 2024. As of December 2026 no refereed proof settles whether omega = 2 or whether SETH holds. A preprint of OpenAI of October 2026 claims that ETH is false, and then SETH is false too. Another, of November 2026, claims omega = 9/4.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
