# C21 Game Theory

Trang này bằng tiếng Anh: [English](../../volumes/C21-game-theory.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C21

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C4 Tối ưu hóa](../volumes/C4-optimization.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md).

Đọc tiếp: [C34 Mechanism Design](../volumes/C34-mechanism-design.md).

## Vì sao nên đọc

Game theory is the mathematics of decisions that depend on the decisions of others, and it underlies modern economics. This volume proves the existence theorems for equilibria, studies their computation, and treats cooperative games, social choice and general equilibrium.

**Cột mốc.** The Arrow-Debreu theorem: an exchange economy with continuous, convex and monotone preferences has a competitive equilibrium, proved by Kakutani's fixed point theorem.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [A Course in Game Theory](https://www.economics.utoronto.ca/osborne/cgt/) - Martin J. Osborne và Ariel Rubinstein, 1994, sách (miễn phí), MIT Press. A rigorous short course on strategic, extensive and coalitional games, with Nash equilibrium, subgame perfection, repeated games and the core; the authors give the full text and a solution manual free.
- [Game Theory](https://doi.org/10.1017/CBO9780511794216) - Michael Maschler, Eilon Solan và cs., 2013, sách, Cambridge University Press. A complete graduate text that covers strategic and extensive games, mixed strategies, correlated equilibria, the core, the Shapley value, bargaining and stable matching, with full proofs and many exercises.
- **Microeconomic Theory** - Andreu Mas-Colell, Michael D. Whinston và cs., 1995, sách, Oxford University Press. A graduate text on microeconomics, whose general equilibrium part proves the existence of a competitive equilibrium by fixed point theorems, the milestone of the volume.

## Các chương trong kế hoạch

1 Games in strategic form; 2 Zero-sum games and the minimax theorem; 3 Nash equilibrium by fixed points: Brouwer, Kakutani and Sperner; 4 Computing equilibria: Lemke-Howson and PPAD; 5 Extensive games and backward induction; 6 Bayesian games; 7 Repeated games and the folk theorem; 8 Correlated equilibrium and no-regret learning; 9 Cooperative games, the Shapley value and bargaining; 10 Social choice and Arrow's theorem; 11 Evolutionary games and the replicator equation; 12 General equilibrium and the Arrow-Debreu theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [A Course in Game Theory](https://www.economics.utoronto.ca/osborne/cgt/) - Martin J. Osborne và Ariel Rubinstein, 1994, sách (miễn phí), MIT Press. A rigorous short course on strategic, extensive and coalitional games, with Nash equilibrium, subgame perfection, repeated games and the core; the authors give the full text and a solution manual free.
- **Microeconomic Theory** - Andreu Mas-Colell, Michael D. Whinston và cs., 1995, sách, Oxford University Press. A graduate text on microeconomics, whose general equilibrium part proves the existence of a competitive equilibrium by fixed point theorems, the milestone of the volume.
- [Game Theory](https://doi.org/10.1017/CBO9780511794216) - Michael Maschler, Eilon Solan và cs., 2013, sách, Cambridge University Press. A complete graduate text that covers strategic and extensive games, mixed strategies, correlated equilibria, the core, the Shapley value, bargaining and stable matching, with full proofs and many exercises.
- [A Discrete and Bounded Envy-Free Cake Cutting Protocol for Any Number of Agents](https://doi.org/10.1109/FOCS.2016.52) - Haris Aziz và Simon Mackenzie, 2016, bài báo hội nghị (miễn phí), 2016 IEEE 57th Annual Symposium on Foundations of Computer Science (FOCS). Gives the first protocol that finds an envy-free division of a cake among any number of agents with a bounded number of queries.

## Nguồn trong kế hoạch

Maschler, Solan and Zamir, *Game Theory* (2013); Osborne and Rubinstein, *A Course in Game Theory* (1994); Mas-Colell, Whinston and Green, *Microeconomic Theory* (1995).

### Nghiên cứu gần đây trong kế hoạch

Daskalakis, Goldberg and Papadimitriou (2009) and Chen, Deng and Teng (2009) proved that computing a Nash equilibrium is PPAD-complete, and Rubinstein (2016) extended hardness to approximate equilibria. Aziz and Mackenzie (2016) gave a bounded protocol for envy-free cake cutting. Chaudhury, Garg and Mehlhorn (2020) proved that EFX allocations exist for three agents. Roth and Shapley (2012) and Milgrom and Wilson (2020) received the Nobel Prize for matching and auction theory.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`, `Mathlib/Analysis/Convex/StdSimplex.lean`; no Brouwer or Kakutani fixed point theorem.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
