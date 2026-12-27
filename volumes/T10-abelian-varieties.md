# T10 Abelian Varieties

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T10-abelian-varieties.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T10

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [T4 Elliptic Curves](../volumes/T4-elliptic-curves.md), [G14 Cohomology of Schemes](../volumes/G14-cohomology-of-schemes.md).

Read next: [T13 Rational Points](../volumes/T13-rational-points.md), [T21 Heights and Unlikely Intersections](../volumes/T21-heights-unlikely-intersections.md).

## Why read it

Abelian varieties are the higher-dimensional elliptic curves, and every curve of higher genus sits inside one, its Jacobian. You need them to state and use Faltings's theorem, the Tate conjecture and the modularity of abelian surfaces. This volume treats them over the complex numbers and over any field.

**Milestone.** Tate's isogeny theorem over finite fields (1966): for abelian varieties $A$ and $B$ over a finite field, $\mathrm{Hom}(A, B) \otimes \mathbb{Z}_\ell \cong \mathrm{Hom}_{\mathrm{Gal}}(T_\ell A, T_\ell B)$.

## Start here

The books that most chapters of this volume cite.

- **Abelian Varieties** - David Mumford, 2008, book, Hindustan Book Agency. The reprint of the second edition of 1974, which treats abelian varieties over the complex numbers and then over any field by the methods of schemes.
- [Complex Abelian Varieties](https://doi.org/10.1007/978-3-662-06307-1) - Christina Birkenhake and Herbert Lange, 2004, book, Springer. Abelian varieties over the complex numbers as complex tori, with line bundles, theta functions, polarizations and the moduli of abelian varieties.

## Chapters in the plan

1 Complex tori and abelian varieties over $\mathbb{C}$; 2 Theta functions and polarizations; 3 Abelian varieties over a field; 4 Isogenies and Tate modules; 5 The dual abelian variety; 6 Jacobians of curves; 7 The Weil pairing; 8 Endomorphism algebras; 9 Abelian varieties over finite fields and Tate's theorem; 10 Reduction and the Néron-Ogg-Shafarevich criterion; 11 Moduli of abelian varieties: an overview.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Complex Abelian Varieties](https://doi.org/10.1007/978-3-662-06307-1) - Christina Birkenhake and Herbert Lange, 2004, book, Springer. Abelian varieties over the complex numbers as complex tori, with line bundles, theta functions, polarizations and the moduli of abelian varieties.
- **Abelian Varieties** - David Mumford, 2008, book, Hindustan Book Agency. The reprint of the second edition of 1974, which treats abelian varieties over the complex numbers and then over any field by the methods of schemes.
- [The André-Oort conjecture for A_g](https://doi.org/10.4007/annals.2018.187.2.2) - Jacob Tsimerman, 2018, article, Annals of Mathematics. Completes the proof of the André-Oort conjecture for the moduli space of principally polarized abelian varieties, with the averaged Colmez conjecture as input.
- [Abelian surfaces over totally real fields are potentially modular](https://doi.org/10.1007/s10240-021-00128-2) - George Boxer, Frank Calegari and others, 2021, article, Publications Mathématiques de l'IHÉS. Proves that abelian surfaces over totally real fields are potentially modular, and deduces the meromorphic continuation of their L-functions.
- [Abelian Varieties](https://www.jmilne.org/math/CourseNotes/av.html) - James S. Milne, 2008, lecture notes (free), Course notes, version 2.00. Free notes on abelian varieties over any field, with the dual variety, the Rosati involution, the Tate module and the Néron-Ogg-Shafarevich criterion.

## Sources in the plan

Mumford, Abelian Varieties (1970); Birkenhake and Lange, Complex Abelian Varieties (2004); Milne, Abelian Varieties (lecture notes).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Abelian surfaces over totally real fields are potentially modular](https://doi.org/10.1007/s10240-021-00128-2) - George Boxer, Frank Calegari and others, 2021, article, Publications Mathématiques de l'IHÉS. Proves that abelian surfaces over totally real fields are potentially modular, and deduces the meromorphic continuation of their L-functions.

### Recent research in the plan

The averaged Colmez conjecture (Andreatta, Goren, Howard and Madapusi Pera; Yuan and Zhang, 2018) and Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018); the modularity of abelian surfaces (Boxer, Calegari, Gee and Pilloni, 2021) (T12); the attack on the SIDH cryptosystem (Castryck and Decru, 2022), built on isogenies of abelian surfaces.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/AlgebraicGeometry/EllipticCurve` for dimension one, `Mathlib/AlgebraicGeometry/Group`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
