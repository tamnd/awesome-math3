# C34 Mechanism Design

Trang này bằng tiếng Anh: [English](../../volumes/C34-mechanism-design.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C34

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C21 Game Theory](../volumes/C21-game-theory.md), [C7 Tối ưu tổ hợp](../volumes/C7-combinatorial-optimization.md).

## Vì sao nên đọc

Auctions, matching markets and voting rules are games that someone designs, and the designer wants good outcomes even when agents act in their own interest. This volume proves the classical theorems of mechanism design and the newer results that use duality, approximation and computation.

**Cột mốc.** The strong duality theorem of Daskalakis, Deckelbaum and Tzamos (2017) for optimal multi-item auctions, built on Myerson's theorem for one item.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Twenty Lectures on Algorithmic Game Theory](https://doi.org/10.1017/CBO9781316779309) - Tim Roughgarden, 2016, sách, Cambridge University Press. Short lectures on mechanism design, Myerson's lemma, revenue-maximizing auctions, spectrum auctions, the price of anarchy and smoothness, at the level of a first course.
- [Auction Theory](https://doi.org/10.1016/C2009-0-22474-3) - Vijay Krishna, 2010, sách, Academic Press. A graduate text on auctions, with revenue equivalence, Myerson's optimal auction, interdependent values, multi-unit auctions and the efficiency of the English auction.
- [Algorithmic Game Theory](https://doi.org/10.1017/CBO9780511800481) - Noam Nisan, Tim Roughgarden và cs., 2007, sách, Cambridge University Press. An edited collection of survey chapters on equilibrium computation, algorithmic mechanism design, auctions, the price of anarchy and markets, written by the founders of the field.

## Các chương trong kế hoạch

1 The rules of a game; 2 Arrow and Gibbard-Satterthwaite; 3 The VCG mechanism; 4 The revelation principle and incentive compatibility; 5 Myerson's optimal auction; 6 Multi-item auctions and duality; 7 Simple versus optimal mechanisms and prophet inequalities; 8 Matching markets and stable matching; 9 The price of anarchy and smoothness; 10 Computational limits: PPAD and communication; 11 Information design; 12 Learning mechanisms from data.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Algorithmic Game Theory](https://doi.org/10.1017/CBO9780511800481) - Noam Nisan, Tim Roughgarden và cs., 2007, sách, Cambridge University Press. An edited collection of survey chapters on equilibrium computation, algorithmic mechanism design, auctions, the price of anarchy and markets, written by the founders of the field.
- [Auction Theory](https://doi.org/10.1016/C2009-0-22474-3) - Vijay Krishna, 2010, sách, Academic Press. A graduate text on auctions, with revenue equivalence, Myerson's optimal auction, interdependent values, multi-unit auctions and the efficiency of the English auction.
- [Twenty Lectures on Algorithmic Game Theory](https://doi.org/10.1017/CBO9781316779309) - Tim Roughgarden, 2016, sách, Cambridge University Press. Short lectures on mechanism design, Myerson's lemma, revenue-maximizing auctions, spectrum auctions, the price of anarchy and smoothness, at the level of a first course.
- [Mechanism Design and Approximation](https://jasonhartline.com/MDnA/) - Jason D. Hartline, 2025, bài giảng (miễn phí). A free book draft from a Northwestern graduate course that sets out Bayesian optimal mechanism design and the theory of approximately optimal mechanisms, such as posted prices and prior-independent auctions.

## Nguồn trong kế hoạch

Nisan, Roughgarden, Tardos and Vazirani (editors), *Algorithmic Game Theory* (2007); Krishna, *Auction Theory* (2nd edition, 2010); Roughgarden, *Twenty Lectures on Algorithmic Game Theory* (2016); Hartline, *Mechanism Design and Approximation* (draft).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Tim Roughgarden** - Các tập: [C34](../volumes/C34-mechanism-design.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mechanism Design and Approximation](https://jasonhartline.com/MDnA/) - Jason D. Hartline, 2025, bài giảng (miễn phí). A free book draft from a Northwestern graduate course that sets out Bayesian optimal mechanism design and the theory of approximately optimal mechanisms, such as posted prices and prior-independent auctions.

### Nghiên cứu gần đây trong kế hoạch

Daskalakis, Deckelbaum and Tzamos (2017) gave strong duality for multi-item auctions. Hart and Nisan showed that selling items separately can lose most of the revenue for correlated values. Babaioff, Immorlica, Lucier and Weinberg (2014) proved that the better of selling separately and as a bundle gets a constant fraction of the optimal revenue for additive buyers. Chawla, Hartline, Malec and Sivan (2010) linked posted prices to prophet inequalities. Roughgarden (2015) introduced smoothness to bound the price of anarchy. Milgrom and Segal (2020) described the design of the FCC incentive auction. Babichenko and Rubinstein (2017) proved communication lower bounds for approximate Nash equilibrium. Kamenica and Gentzkow (2011) founded Bayesian persuasion. Dütting, Feng, Narasimhan, Parkes and Ravindranath (2019) learned auctions with neural networks (RegretNet). The optimal auction for two items with independent values has no general description.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
