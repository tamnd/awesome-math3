# C35 Model Uncertainty and Rough Volatility

Trang này bằng tiếng Anh: [English](../../volumes/C35-model-uncertainty-and-rough-volatility.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C35

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C22 Mathematical Finance](../volumes/C22-mathematical-finance.md), [N21 Optimal Transport](../volumes/N21-optimal-transport.md).

## Vì sao nên đọc

Classical finance assumes one known model, but markets show that every model is wrong. This volume treats two answers: pricing that holds for every model consistent with observed prices, which leads to martingale optimal transport, and volatility models driven by rough fractional noise, which fit observed data.

**Cột mốc.** The superhedging duality for martingale optimal transport (Beiglböck, Henry-Labordère and Penkner 2013): the cheapest model-free hedge equals the highest price over all martingale models that fit the market.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Rough Volatility](https://doi.org/10.1137/1.9781611977783) - Christian Bayer, Peter K. Friz và cs., 2023, sách, Society for Industrial and Applied Mathematics. An edited collection of the papers that founded rough volatility, with the rough Heston model, pricing under rough volatility, asymptotics and the statistical evidence, each with a new introduction.
- [A Course on Rough Paths](https://doi.org/10.1007/978-3-030-41556-3) - Peter K. Friz và Martin Hairer, 2020, sách, Springer. A course that solves rough differential equations driven by Brownian motion and other rough signals, and then gives a first introduction to regularity structures for singular stochastic PDEs.
- [Model-Free Hedging: A Martingale Optimal Transport Viewpoint](https://doi.org/10.1201/9781315161747) - Pierre Henry-Labordère, 2017, sách, Chapman and Hall/CRC. A monograph on model-free pricing and hedging of options by martingale optimal transport, with the superhedging duality of the milestone of the volume.

## Các chương trong kế hoạch

1 Where Black-Scholes fails; 2 The fundamental theorem of asset pricing revisited; 3 Superhedging duality; 4 Quasi-sure analysis; 5 The Bouchard-Nutz theorem; 6 Martingale optimal transport; 7 The left-curtain coupling; 8 Fractional Brownian motion and rough paths; 9 Evidence for rough volatility; 10 The rough Heston model; 11 Pricing and asymptotics under rough volatility; 12 Hedging with learned strategies.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Model-Free Hedging: A Martingale Optimal Transport Viewpoint](https://doi.org/10.1201/9781315161747) - Pierre Henry-Labordère, 2017, sách, Chapman and Hall/CRC. A monograph on model-free pricing and hedging of options by martingale optimal transport, with the superhedging duality of the milestone of the volume.
- [A Course on Rough Paths](https://doi.org/10.1007/978-3-030-41556-3) - Peter K. Friz và Martin Hairer, 2020, sách, Springer. A course that solves rough differential equations driven by Brownian motion and other rough signals, and then gives a first introduction to regularity structures for singular stochastic PDEs.
- [Rough Volatility](https://doi.org/10.1137/1.9781611977783) - Christian Bayer, Peter K. Friz và cs., 2023, sách, Society for Industrial and Applied Mathematics. An edited collection of the papers that founded rough volatility, with the rough Heston model, pricing under rough volatility, asymptotics and the statistical evidence, each with a new introduction.

## Nguồn trong kế hoạch

Henry-Labordère, *Model-free Hedging: A Martingale Optimal Transport Viewpoint* (2017); Bayer, Friz, Fukasawa, Gatheral, Jacquier and Rosenbaum (editors), *Rough Volatility* (SIAM, 2023); Friz and Hairer, *A Course on Rough Paths* (2nd edition, 2020).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Peter K. Friz** - Các tập: [P11](../volumes/P11-stochastic-pde.md), [C35](../volumes/C35-model-uncertainty-and-rough-volatility.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Gatheral, Jaisson and Rosenbaum (2018) proposed rough volatility. El Euch and Rosenbaum (2019) found the characteristic function of the rough Heston model. Bayer, Friz and Gatheral (2016) priced options under rough volatility. Beiglböck, Henry-Labordère and Penkner (2013) proved the martingale transport duality, and Beiglböck and Juillet (2016) found the left-curtain coupling. Dolinsky and Soner (2014) proved the duality in continuous time. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty, and Burzoni, Frittelli, Hou, Maggis and Obłój extended it pathwise. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging. Whether volatility is rough is still debated in the statistical literature.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Martingale`; little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
