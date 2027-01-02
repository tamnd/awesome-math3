# C37 Reinforcement Learning

Trang này bằng tiếng Anh: [English](../../volumes/C37-reinforcement-learning.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C37

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C24 Lý thuyết điều khiển](../volumes/C24-control-theory.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Vì sao nên đọc

Reinforcement learning is optimal control when the model is unknown and must be learned from interaction. This volume proves how many samples and how much regret are needed, from finite Markov decision processes to large state spaces with function approximation.

**Cột mốc.** Matching upper and lower bounds on regret for finite-horizon Markov decision processes (Azar, Osband and Munos 2017).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Bandit Algorithms](https://tor-lattimore.com/downloads/book/book.pdf) - Tor Lattimore và Csaba Szepesvári, 2020, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781108571401). A text on bandit problems, free from the authors, with upper confidence bounds, Thompson sampling, adversarial and linear bandits, and the minimax and instance-dependent lower bounds.
- **Reinforcement Learning: An Introduction** - Richard S. Sutton và Andrew G. Barto, 2018, sách, MIT Press. A first text on reinforcement learning, with Markov decision processes, dynamic programming, Monte Carlo and temporal-difference methods, and policy gradients.
- **Dynamic Programming and Optimal Control, Vol. I** - Dimitri P. Bertsekas, 2017, sách, Athena Scientific. A text on finite-horizon dynamic programming, deterministic and stochastic control, and approximate dynamic programming, which gives the Bellman equations that the volume starts from.

## Các chương trong kế hoạch

1 Sequential decisions; 2 Markov decision processes and the Bellman equation; 3 Value iteration and policy iteration; 4 Stochastic approximation and Q-learning; 5 Temporal difference learning with function approximation; 6 Bandits and the Lai-Robbins bound; 7 Optimism and minimax regret for MDPs; 8 Sample complexity with a generative model; 9 Policy gradient methods; 10 The linear quadratic regulator as a test case; 11 Large state spaces: linear MDPs, Bellman rank and the decision-estimation coefficient; 12 Offline learning, lower bounds and open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Bandit Algorithms](https://tor-lattimore.com/downloads/book/book.pdf) - Tor Lattimore và Csaba Szepesvári, 2020, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781108571401). A text on bandit problems, free from the authors, with upper confidence bounds, Thompson sampling, adversarial and linear bandits, and the minimax and instance-dependent lower bounds.
- **Dynamic Programming and Optimal Control, Vol. I** - Dimitri P. Bertsekas, 2017, sách, Athena Scientific. A text on finite-horizon dynamic programming, deterministic and stochastic control, and approximate dynamic programming, which gives the Bellman equations that the volume starts from.
- **Reinforcement Learning: An Introduction** - Richard S. Sutton và Andrew G. Barto, 2018, sách, MIT Press. A first text on reinforcement learning, with Markov decision processes, dynamic programming, Monte Carlo and temporal-difference methods, and policy gradients.
- [Reinforcement Learning: Theory and Algorithms](https://rltheorybook.github.io/) - Alekh Agarwal, Nan Jiang và cs., 2022, bài giảng (miễn phí). Free lecture notes on the theory of reinforcement learning, with sample complexity, exploration, linear MDPs, Bellman rank and policy gradient convergence, close to the research chapters of the volume.

## Nguồn trong kế hoạch

Sutton and Barto, *Reinforcement Learning: An Introduction* (2nd edition, 2018); Agarwal, Jiang, Kakade and Sun, *Reinforcement Learning: Theory and Algorithms* (lecture notes); Lattimore and Szepesvári, *Bandit Algorithms* (2020); Bertsekas, *Dynamic Programming and Optimal Control* (4th edition, 2017).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Reinforcement Learning: Theory and Algorithms](https://rltheorybook.github.io/) - Alekh Agarwal, Nan Jiang và cs., 2022, bài giảng (miễn phí). Free lecture notes on the theory of reinforcement learning, with sample complexity, exploration, linear MDPs, Bellman rank and policy gradient convergence, close to the research chapters of the volume.

## Nghiên cứu gần đây trong kế hoạch

Azar, Munos and Kappen (2013) found the sample complexity with a generative model, and Agarwal, Kakade and Yang (2020) completed it. Jaksch, Ortner and Auer (2010) introduced UCRL2. Jin, Allen-Zhu, Bubeck and Jordan (2018) proved that Q-learning with exploration bonuses is efficient, and Jin, Yang, Wang and Jordan (2020) solved linear MDPs. Agarwal, Kakade, Lee and Mahajan (2021) proved global convergence of policy gradient methods. Fazel, Ge, Kakade and Mesbahi (2018) did the same for LQR. Weisz, Amortila and Szepesvári (2021) and Du, Kakade, Wang and Yang (2020) proved exponential lower bounds when only the optimal value is linear. Jin, Liu and Miryoosefi (2021) introduced Bellman eluder dimension, and Foster, Kakade, Qian and Rakhlin (2021) the decision-estimation coefficient. Bhandari, Russo and Singal (2018) gave finite-time bounds for TD learning.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Martingale`; little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
