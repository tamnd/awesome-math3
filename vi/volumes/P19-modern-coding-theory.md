# P19 Modern Coding Theory

Trang này bằng tiếng Anh: [English](../../volumes/P19-modern-coding-theory.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P19

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P5 Lý thuyết thông tin](../volumes/P5-information-theory.md), [D5 Lý thuyết mã](../volumes/D5-coding-theory.md).

## Vì sao nên đọc

Shannon proved that capacity is reachable but gave no practical code. This volume shows the codes that close the gap (LDPC codes with belief propagation, spatially coupled codes and polar codes), the codes that can be read or tested from a few symbols, and the quantum codes found in 2022.

**Cột mốc.** Polar codes achieve capacity (Arıkan, 2009): channel polarization turns n uses of a binary symmetric memoryless channel into channels that are almost perfect or almost useless, which gives capacity-achieving codes with encoding and decoding in O(n log n) time.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Essential Coding Theory](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/) - Venkatesan Guruswami, Atri Rudra và cs., 2025, sách (miễn phí). A free draft textbook on codes from the combinatorial and algorithmic view, with bounds, Reed-Solomon codes, list decoding, concatenation, expander codes and local decoding.
- [Modern Coding Theory](https://doi.org/10.1017/CBO9780511791338) - Tom Richardson và Rüdiger Urbanke, 2008, sách, Cambridge University Press. A text on LDPC and turbo codes under iterative decoding, with density evolution, EXIT charts and threshold computations on the erasure and general channels.

## Các chương trong kế hoạch

1 Capacity revisited and the gap to practical codes; 2 Factor graphs and belief propagation; 3 LDPC codes on the erasure channel and density evolution; 4 Thresholds and EXIT charts; 5 Spatial coupling and threshold saturation; 6 Finite blocklength and the normal approximation; 7 List decoding to capacity: folded Reed-Solomon codes; 8 Locally decodable and locally testable codes; 9 Quantum error correction and good quantum LDPC codes; 10 Reed-Muller codes and symmetry; 11 Channel polarization; 12 Polar codes achieve capacity.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Essential Coding Theory](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/) - Venkatesan Guruswami, Atri Rudra và cs., 2025, sách (miễn phí). A free draft textbook on codes from the combinatorial and algorithmic view, with bounds, Reed-Solomon codes, list decoding, concatenation, expander codes and local decoding.
- [Modern Coding Theory](https://doi.org/10.1017/CBO9780511791338) - Tom Richardson và Rüdiger Urbanke, 2008, sách, Cambridge University Press. A text on LDPC and turbo codes under iterative decoding, with density evolution, EXIT charts and threshold computations on the erasure and general channels.
- [Asymptotically good Quantum and locally testable classical LDPC codes](https://doi.org/10.1145/3519935.3520017) - Pavel Panteleev và Gleb Kalachev, 2022, bài báo hội nghị (miễn phí), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing. Constructs quantum LDPC codes with linear dimension and distance and classical LDPC codes that are locally testable with constant rate, distance and locality.

## Nguồn trong kế hoạch

Richardson and Urbanke, Modern Coding Theory (2008); Guruswami, Rudra and Sudan, Essential Coding Theory (book draft, 2023); Arıkan, Channel polarization (IEEE Trans. Inform. Theory, 2009).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Asymptotically good Quantum and locally testable classical LDPC codes](https://doi.org/10.1145/3519935.3520017) - Pavel Panteleev và Gleb Kalachev, 2022, bài báo hội nghị (miễn phí), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing. Constructs quantum LDPC codes with linear dimension and distance and classical LDPC codes that are locally testable with constant rate, distance and locality.

### Nghiên cứu gần đây trong kế hoạch

Kudekar, Richardson and Urbanke (2013) proved that spatially coupled LDPC codes reach capacity under belief propagation. Guruswami and Rudra (2008) list decoded folded Reed-Solomon codes to capacity, and Brakensiek, Gopi and Makam (2023) proved that generic Reed-Solomon codes do so too. Reed-Muller codes reach capacity on binary symmetric memoryless channels (Abbe and Sandon, 2023). Panteleev and Kalachev (2022) built good quantum LDPC codes, with later constructions by Leverrier and Zémor. Alrabiah, Guruswami, Kothari and Manohar (2023) proved a near-cubic lower bound for 3-query locally decodable codes. The right length of locally decodable codes with a constant number of queries is open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/InformationTheory/Hamming.lean`; modern codes have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
