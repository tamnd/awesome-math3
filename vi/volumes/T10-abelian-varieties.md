# T10 Abelian Varieties

Trang này bằng tiếng Anh: [English](../../volumes/T10-abelian-varieties.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T10

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T4 Đường cong eliptic](../volumes/T4-elliptic-curves.md), [G14 Đối đồng điều của lược đồ](../volumes/G14-cohomology-of-schemes.md).

Đọc tiếp: [T13 Rational Points](../volumes/T13-rational-points.md), [T21 Heights and Unlikely Intersections](../volumes/T21-heights-unlikely-intersections.md).

## Vì sao nên đọc

Abelian varieties are the higher-dimensional elliptic curves, and every curve of higher genus sits inside one, its Jacobian. You need them to state and use Faltings's theorem, the Tate conjecture and the modularity of abelian surfaces. This volume treats them over the complex numbers and over any field.

**Cột mốc.** Tate's isogeny theorem over finite fields (1966): for abelian varieties $A$ and $B$ over a finite field, $\mathrm{Hom}(A, B) \otimes \mathbb{Z}_\ell \cong \mathrm{Hom}_{\mathrm{Gal}}(T_\ell A, T_\ell B)$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Abelian Varieties** - David Mumford, 2008, sách, Hindustan Book Agency. The reprint of the second edition of 1974, which treats abelian varieties over the complex numbers and then over any field by the methods of schemes.
- [Complex Abelian Varieties](https://doi.org/10.1007/978-3-662-06307-1) - Christina Birkenhake và Herbert Lange, 2004, sách, Springer. Abelian varieties over the complex numbers as complex tori, with line bundles, theta functions, polarizations and the moduli of abelian varieties.

## Các chương trong kế hoạch

1 Complex tori and abelian varieties over $\mathbb{C}$; 2 Theta functions and polarizations; 3 Abelian varieties over a field; 4 Isogenies and Tate modules; 5 The dual abelian variety; 6 Jacobians of curves; 7 The Weil pairing; 8 Endomorphism algebras; 9 Abelian varieties over finite fields and Tate's theorem; 10 Reduction and the Néron-Ogg-Shafarevich criterion; 11 Moduli of abelian varieties: an overview.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Complex Abelian Varieties](https://doi.org/10.1007/978-3-662-06307-1) - Christina Birkenhake và Herbert Lange, 2004, sách, Springer. Abelian varieties over the complex numbers as complex tori, with line bundles, theta functions, polarizations and the moduli of abelian varieties.
- **Abelian Varieties** - David Mumford, 2008, sách, Hindustan Book Agency. The reprint of the second edition of 1974, which treats abelian varieties over the complex numbers and then over any field by the methods of schemes.
- [The André-Oort conjecture for A_g](https://doi.org/10.4007/annals.2018.187.2.2) - Jacob Tsimerman, 2018, bài báo, Annals of Mathematics. Completes the proof of the André-Oort conjecture for the moduli space of principally polarized abelian varieties, with the averaged Colmez conjecture as input.
- [Abelian surfaces over totally real fields are potentially modular](https://doi.org/10.1007/s10240-021-00128-2) - George Boxer, Frank Calegari và cs., 2021, bài báo, Publications Mathématiques de l'IHÉS. Proves that abelian surfaces over totally real fields are potentially modular, and deduces the meromorphic continuation of their L-functions.
- [Abelian Varieties](https://www.jmilne.org/math/CourseNotes/av.html) - James S. Milne, 2008, bài giảng (miễn phí), Course notes, version 2.00. Free notes on abelian varieties over any field, with the dual variety, the Rosati involution, the Tate module and the Néron-Ogg-Shafarevich criterion.

## Nguồn trong kế hoạch

Mumford, Abelian Varieties (1970); Birkenhake and Lange, Complex Abelian Varieties (2004); Milne, Abelian Varieties (lecture notes).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Abelian surfaces over totally real fields are potentially modular](https://doi.org/10.1007/s10240-021-00128-2) - George Boxer, Frank Calegari và cs., 2021, bài báo, Publications Mathématiques de l'IHÉS. Proves that abelian surfaces over totally real fields are potentially modular, and deduces the meromorphic continuation of their L-functions.

## Nghiên cứu gần đây trong kế hoạch

The averaged Colmez conjecture (Andreatta, Goren, Howard and Madapusi Pera; Yuan and Zhang, 2018) and Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018); the modularity of abelian surfaces (Boxer, Calegari, Gee and Pilloni, 2021) (T12); the attack on the SIDH cryptosystem (Castryck and Decru, 2022), built on isogenies of abelian surfaces.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/AlgebraicGeometry/EllipticCurve` for dimension one, `Mathlib/AlgebraicGeometry/Group`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
