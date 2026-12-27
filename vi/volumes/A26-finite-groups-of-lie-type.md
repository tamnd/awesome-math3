# A26 Representations of Finite Groups of Lie Type

Trang này bằng tiếng Anh: [English](../../volumes/A26-finite-groups-of-lie-type.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A26

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [A15 Finite Group Theory](../volumes/A15-finite-group-theory.md), [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md).

## Vì sao nên đọc

Most finite simple groups are groups of Lie type such as $\mathrm{SL}_n(\mathbb{F}_q)$. Deligne and Lusztig built their characters from the étale cohomology of varieties over finite fields. The great conjectures on the representations of all finite groups reduce to these groups, and two of them, McKay's and Brauer's height zero, were proved in 2024 in this way.

**Cột mốc.** The Deligne-Lusztig theorem (1976): every irreducible character of a finite reductive group $G^F$ occurs in some virtual character $R_T^\theta$, and the inner products of these characters are given by an explicit formula.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Representations of Finite Groups of Lie Type](https://doi.org/10.1017/9781108673655) - François Digne và Jean Michel, 2020, sách, Cambridge University Press. A short first text on Harish-Chandra and Deligne-Lusztig induction, with the needed facts on reductive groups and l-adic cohomology.
- [The Character Theory of Finite Groups of Lie Type: A Guided Tour](https://doi.org/10.1017/9781108779081) - Meinolf Geck và Gunter Malle, 2020, sách, Cambridge University Press. Surveys Lusztig's classification of the irreducible characters, with Jordan decomposition, unipotent characters and families.
- [Character Theory and the McKay Conjecture](https://doi.org/10.1017/9781108552790) - Gabriel Navarro, 2018, sách, Cambridge University Press. Leads from basic character theory to the reduction of the McKay conjecture to simple groups, the path to the proof of Cabanes and Späth.

## Các chương trong kế hoạch

1 Finite groups of Lie type through Frobenius maps; 2 The Lang-Steinberg theorem; 3 BN-pairs and Harish-Chandra induction; 4 Cuspidal representations and Harish-Chandra series; 5 Iwahori-Hecke algebras; 6 Deligne-Lusztig varieties and their l-adic cohomology; 7 Deligne-Lusztig characters and the character formula; 8 Lusztig's Jordan decomposition of characters; 9 Unipotent characters; 10 Blocks, defect groups and Brauer's main theorems; 11 Broué's abelian defect group conjecture; 12 The local-global conjectures and their reduction to simple groups.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Character Theory and the McKay Conjecture](https://doi.org/10.1017/9781108552790) - Gabriel Navarro, 2018, sách, Cambridge University Press. Leads from basic character theory to the reduction of the McKay conjecture to simple groups, the path to the proof of Cabanes and Späth.
- [Representations of Finite Groups of Lie Type](https://doi.org/10.1017/9781108673655) - François Digne và Jean Michel, 2020, sách, Cambridge University Press. A short first text on Harish-Chandra and Deligne-Lusztig induction, with the needed facts on reductive groups and l-adic cohomology.
- [The Character Theory of Finite Groups of Lie Type: A Guided Tour](https://doi.org/10.1017/9781108779081) - Meinolf Geck và Gunter Malle, 2020, sách, Cambridge University Press. Surveys Lusztig's classification of the irreducible characters, with Jordan decomposition, unipotent characters and families.
- [The McKay Conjecture on character degrees](https://doi.org/10.4007/annals.2026.203.3.5) - Marc Cabanes và Britta Späth, 2026, bài báo (miễn phí), Annals of Mathematics. Completes the proof of the McKay conjecture for all finite groups, with the inductive McKay condition for the last simple groups of Lie type.
- [Representations of Reductive Groups Over Finite Fields](https://doi.org/10.2307/1971021) - P. Deligne và G. Lusztig, 1976, bài báo, Annals of Mathematics. The paper that constructs the virtual characters from the l-adic cohomology of Deligne-Lusztig varieties and proves the milestone of the volume.

## Nguồn trong kế hoạch

Digne and Michel, Representations of Finite Groups of Lie Type (2020); Geck and Malle, The Character Theory of Finite Groups of Lie Type (2020); Carter, Finite Groups of Lie Type (1985); Navarro, Character Theory and the McKay Conjecture (2018).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The McKay Conjecture on character degrees](https://doi.org/10.4007/annals.2026.203.3.5) - Marc Cabanes và Britta Späth, 2026, bài báo (miễn phí), Annals of Mathematics. Completes the proof of the McKay conjecture for all finite groups, with the inductive McKay condition for the last simple groups of Lie type.

### Nghiên cứu gần đây trong kế hoạch

The proof of the McKay conjecture (Cabanes and Späth, 2024) after the reduction theorem of Isaacs, Malle and Navarro (2007); the proof of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024); Broué's conjecture for symmetric groups (Chuang and Rouquier, 2008) and derived equivalences from Deligne-Lusztig varieties (Bonnafé, Dat and Rouquier, 2017); the decomposition numbers of finite groups of Lie type in non-defining characteristic. As of December 2026 no refereed proof is known of the Alperin weight conjecture; a preprint of OpenAI of September 2026 claims a proof of its blockwise form.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/RepresentationTheory`, `Mathlib/FieldTheory/Finite`. Deligne-Lusztig theory is not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
