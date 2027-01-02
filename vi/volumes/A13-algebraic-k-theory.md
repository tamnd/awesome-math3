# A13 Algebraic K-Theory

Trang này bằng tiếng Anh: [English](../../volumes/A13-algebraic-k-theory.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A13

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [A7 Đại số giao hoán](../volumes/A7-commutative-algebra.md), [G10 Lý thuyết đồng luân](../volumes/G10-homotopy-theory.md).

Đọc tiếp: [A33 Trace Methods](../volumes/A33-trace-methods.md), [X9 Motives](../volumes/X9-motives.md).

## Vì sao nên đọc

$K_0$ counts projective modules, $K_1$ measures determinants, $K_2$ holds the reciprocity laws. Quillen's higher K-groups join them into one invariant of a ring that sees number theory, topology and geometry at once. This volume takes you from the first definitions to Quillen's computation for finite fields.

**Cột mốc.** Quillen's computation of the K-theory of a finite field: $K_{2i-1}(\mathbb{F}_q) \cong \mathbb{Z}/(q^i - 1)$ and $K_{2i}(\mathbb{F}_q) = 0$ for $i \geq 1$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The K-book](https://sites.math.rutgers.edu/~weibel/Kbook.html) - Charles Weibel, 2013, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/145). Goes from K0 of rings and the Milnor K-groups to the Quillen constructions and the fundamental theorems; the author gives each chapter as a free PDF.
- [Algebraic K-Theory and Its Applications](https://doi.org/10.1007/978-1-4612-4314-4) - Jonathan Rosenberg, 1994, sách, Springer. A first text on K0, K1 and K2 with many applications to topology and number theory, and a chapter on the higher K-theory of Quillen.
- [Introduction to Algebraic K-Theory](https://doi.org/10.1515/9781400881796) - John Milnor, 1972, sách, Princeton University Press. The short classical course on K1 and K2 of rings, with the Steinberg group, the Matsumoto theorem and the symbols on fields that became Milnor K-theory.

## Các chương trong kế hoạch

1 $K_0$ of a ring and the Grothendieck group; 2 $K_0$ of Dedekind domains and class groups; 3 $K_1$, the Whitehead lemma and $SK_1$; 4 $K_2$, Steinberg symbols and Matsumoto's theorem; 5 Milnor K-theory and the tame symbol; 6 Classifying spaces and the plus construction; 7 Exact categories and Quillen's Q-construction; 8 Resolution, localization and dévissage; 9 Quillen's computation of the K-theory of finite fields; 10 Waldhausen K-theory; 11 The norm residue theorem and the Quillen-Lichtenbaum conjecture, as statements; 12 The K-groups of the integers: what is known.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The K-book](https://sites.math.rutgers.edu/~weibel/Kbook.html) - Charles Weibel, 2013, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/145). Goes from K0 of rings and the Milnor K-groups to the Quillen constructions and the fundamental theorems; the author gives each chapter as a free PDF.
- [Introduction to Algebraic K-Theory](https://doi.org/10.1515/9781400881796) - John Milnor, 1972, sách, Princeton University Press. The short classical course on K1 and K2 of rings, with the Steinberg group, the Matsumoto theorem and the symbols on fields that became Milnor K-theory.
- [Algebraic K-Theory and Its Applications](https://doi.org/10.1007/978-1-4612-4314-4) - Jonathan Rosenberg, 1994, sách, Springer. A first text on K0, K1 and K2 with many applications to topology and number theory, and a chapter on the higher K-theory of Quillen.

## Nguồn trong kế hoạch

Weibel, The K-book (2013); Rosenberg, Algebraic K-Theory and Its Applications (1994); Milnor, Introduction to Algebraic K-Theory (1971).

## Nghiên cứu gần đây trong kế hoạch

The norm residue theorem of Rost and Voevodsky, completed around 2011, which settles the Bloch-Kato and Quillen-Lichtenbaum conjectures (proof on X9); the universal characterization of K-theory among localizing invariants by Blumberg, Gepner and Tabuada (2013); the vanishing of negative K-theory below minus the dimension, Weibel's conjecture (Kerz, Strunk and Tamme, 2018); the comparison of K-theory with topological cyclic homology (A33); the open question of $K_{4n}(\mathbb{Z})$ for large $n$, tied to the Vandiver conjecture.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/GroupTheory/MonoidLocalization/GrothendieckGroup.lean` for the Grothendieck group. Higher K-theory is not in Mathlib; the main theorems are stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
