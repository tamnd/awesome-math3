# C38 Quantum Computation

Trang này bằng tiếng Anh: [English](../../volumes/C38-quantum-computation.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C38

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [C14 Quantum Mechanics](../volumes/C14-quantum-mechanics.md), [D5 Lý thuyết mã](../volumes/D5-coding-theory.md), [D14 Độ phức tạp tính toán](../volumes/D14-computational-complexity.md).

## Vì sao nên đọc

A quantum computer can factor integers and simulate physics faster than any known classical method, but only if errors are corrected. This volume treats quantum information, the main algorithms, quantum complexity, and the theory of quantum error correction up to the good quantum LDPC codes of 2022.

**Cột mốc.** The existence of good quantum LDPC codes, with constant rate and linear distance (Panteleev and Kalachev 2022; Leverrier and Zémor 2022).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/) - John Watrous, 2018, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781316848142). A rigorous text on quantum states, channels, measurements, entropy and entanglement, with a manuscript free from the author.

## Các chương trong kế hoạch

1 Qubits, gates and circuits; 2 Density operators, channels and measurement; 3 Entanglement, Bell's theorem and Tsirelson's bound; 4 The quantum Fourier transform, phase estimation and Shor's algorithm; 5 Grover's algorithm and its optimality; 6 Hamiltonian simulation and the quantum singular value transform; 7 BQP, QMA and the local Hamiltonian problem; 8 The Knill-Laflamme conditions and stabilizer codes; 9 CSS codes, the toric code and surface codes; 10 The threshold theorem; 11 Quantum LDPC codes from chain complexes; 12 Good quantum LDPC codes.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/) - John Watrous, 2018, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781316848142). A rigorous text on quantum states, channels, measurements, entropy and entanglement, with a manuscript free from the author.
- [Quantum Low-Density Parity-Check Codes](https://doi.org/10.1103/PRXQuantum.2.040101) - Nikolas P. Breuckmann và Jens Niklas Eberhardt, 2021, bài báo (miễn phí), PRX Quantum. A survey of quantum LDPC codes, from hypergraph and fiber bundle products to the constructions that led to good codes with constant rate and linear distance.

## Nguồn trong kế hoạch

Nielsen and Chuang, *Quantum Computation and Quantum Information* (10th anniversary edition, 2010); Watrous, *The Theory of Quantum Information* (2018); Breuckmann and Eberhardt, "Quantum low-density parity-check codes" (*PRX Quantum*, 2021).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Quantum Low-Density Parity-Check Codes](https://doi.org/10.1103/PRXQuantum.2.040101) - Nikolas P. Breuckmann và Jens Niklas Eberhardt, 2021, bài báo (miễn phí), PRX Quantum. A survey of quantum LDPC codes, from hypergraph and fiber bundle products to the constructions that led to good codes with constant rate and linear distance.

### Nghiên cứu gần đây trong kế hoạch

Panteleev and Kalachev (2022) and Leverrier and Zémor (2022) built good quantum LDPC codes. Anshu, Breuckmann and Nirkhe (2023) proved the NLTS conjecture. Google reported quantum advantage on random circuit sampling (2019) and surface code memory below threshold (2024). Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE, which refutes Connes' embedding conjecture. Regev (2023) gave a factoring circuit with fewer gates than Shor's. Raz and Tal (2019) gave an oracle separation of BQP and PH. Mahadev (2018) gave classical verification of quantum computation. Gilyén, Su, Low and Wiebe (2019) introduced the quantum singular value transform, and Tang (2019) dequantized recommendation systems. Bravyi, Gosset and König (2018) proved an unconditional advantage for shallow circuits. The quantum PCP conjecture is open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/CStarAlgebra/CompletelyPositiveMap.lean`, `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, `Mathlib/InformationTheory/Hamming.lean`; no qubits or quantum codes.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
