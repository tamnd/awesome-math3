# C29 Theory of Deep Learning

Trang này bằng tiếng Anh: [English](../../volumes/C29-theory-of-deep-learning.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C29

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Vì sao nên đọc

Deep networks work far better than classical theory predicts, and theory has explained only part of why. This volume states what is proved about approximation, optimization and generalization of deep networks and transformers, and it separates proved results from open questions.

**Cột mốc.** The neural tangent kernel theorem: in the infinite-width limit, gradient descent on a network follows kernel regression with a fixed kernel, and wide networks converge linearly to zero training loss.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Principles of Deep Learning Theory: An Effective Theory Approach to Understanding Neural Networks](https://doi.org/10.1017/9781009023405) - Daniel A. Roberts, Sho Yaida và cs., 2022, sách (miễn phí), Cambridge University Press. A book that computes the statistics of wide deep networks at initialization and during training by a perturbative expansion in width over depth, including the neural tangent kernel and its corrections.

## Các chương trong kế hoạch

1 What a theory must explain; 2 Universal approximation; 3 Approximation rates and the role of depth; 4 Depth separation; 5 The geometry of the loss surface; 6 The neural tangent kernel and lazy training; 7 Mean-field limits of two-layer networks; 8 Implicit bias of gradient descent; 9 Generalization bounds for networks; 10 Double descent and benign overfitting; 11 Transformers: expressivity and in-context learning; 12 What is not known.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Principles of Deep Learning Theory: An Effective Theory Approach to Understanding Neural Networks](https://doi.org/10.1017/9781009023405) - Daniel A. Roberts, Sho Yaida và cs., 2022, sách (miễn phí), Cambridge University Press. A book that computes the statistics of wide deep networks at initialization and during training by a perturbative expansion in width over depth, including the neural tangent kernel and its corrections.
- [Neural Tangent Kernel: Convergence and Generalization in Neural Networks](https://proceedings.neurips.cc/paper_files/paper/2018/hash/5a4be1fa34e62bb8a6ec6b91d2462f5a-Abstract.html) - Arthur Jacot, Franck Gabriel và cs., 2018, bài báo hội nghị (miễn phí), Advances in Neural Information Processing Systems 31 (NeurIPS 2018). The paper that defines the neural tangent kernel and proves that in the infinite-width limit gradient descent on a network follows kernel regression with a fixed kernel.
- [Deep learning: a statistical viewpoint](https://doi.org/10.1017/S0962492921000027) - Peter L. Bartlett, Andrea Montanari và cs., 2021, bài báo (miễn phí), Acta Numerica. A survey of why overparametrized networks fit noisy data and still generalize, with benign overfitting, implicit regularization, the linear regime of wide networks and double descent.
- [The Modern Mathematics of Deep Learning](https://doi.org/10.1017/9781009025096.002) - Julius Berner, Philipp Grohs và cs., 2022, chương sách (miễn phí), Mathematical Aspects of Deep Learning. A survey of the theory of deep learning that covers generalization, optimization, the role of depth, approximation rates and the curse of dimensionality, with proofs of the main theorems.
- [Deep learning theory lecture notes](https://mjt.cs.illinois.edu/dlt/) - Matus Telgarsky, 2021, bài giảng (miễn phí). Course notes with proofs on approximation by networks, depth separation, the neural tangent kernel, margins and implicit bias of gradient descent, and generalization bounds.

## Nguồn trong kế hoạch

Berner, Grohs, Kutyniok and Petersen, "The modern mathematics of deep learning" (2022); Bartlett, Montanari and Rakhlin, "Deep learning: a statistical viewpoint" (*Acta Numerica*, 2021); Roberts, Yaida and Hanin, *The Principles of Deep Learning Theory* (2022); Telgarsky, *Deep Learning Theory* (lecture notes).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The Modern Mathematics of Deep Learning](https://doi.org/10.1017/9781009025096.002) - Julius Berner, Philipp Grohs và cs., 2022, chương sách (miễn phí), Mathematical Aspects of Deep Learning. A survey of the theory of deep learning that covers generalization, optimization, the role of depth, approximation rates and the curse of dimensionality, with proofs of the main theorems.
- [Deep learning: a statistical viewpoint](https://doi.org/10.1017/S0962492921000027) - Peter L. Bartlett, Andrea Montanari và cs., 2021, bài báo (miễn phí), Acta Numerica. A survey of why overparametrized networks fit noisy data and still generalize, with benign overfitting, implicit regularization, the linear regime of wide networks and double descent.
- [Deep learning theory lecture notes](https://mjt.cs.illinois.edu/dlt/) - Matus Telgarsky, 2021, bài giảng (miễn phí). Course notes with proofs on approximation by networks, depth separation, the neural tangent kernel, margins and implicit bias of gradient descent, and generalization bounds.

### Nghiên cứu gần đây trong kế hoạch

Telgarsky (2016) and Eldan and Shamir (2016) proved that depth gives exponential gains for some functions. Yarotsky (2017) gave sharp rates for ReLU networks in Sobolev spaces. Jacot, Gabriel and Hongler (2018) found the neural tangent kernel, and Du et al. and Allen-Zhu, Li and Song (2019) proved global convergence for wide networks. Chizat, Oyallon and Bach (2019) analysed lazy training. Soudry et al. (2018) proved that gradient descent on separable data converges to the max-margin solution. Bartlett, Foster and Telgarsky (2017) gave margin bounds by spectral norms. Mei and Montanari (2022) computed the double descent curve for random features. Pérez, Barceló and Marinković (2021) proved transformers Turing complete with unbounded precision, Hahn (2020) proved limits for fixed-precision attention, and later work placed bounded-precision transformers in TC^0. Several groups proved that linear attention can implement gradient descent in context. The edge of stability and scaling laws have no full theory.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/SetFamily/Shatter.lean`; little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
