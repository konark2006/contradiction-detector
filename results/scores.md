# Results

F1 against each dataset's answer key (P = precision, R = real contradictions found / in the key).
Our pipeline = Qwen proposes, Kev gate, gpt-oss verifies (`./run_all.sh <ds>`). Plain Claude = Claude reads the whole list once (`tools/claude_baseline.py`). The formal approach has its own table in `formal/results/scores.md`.

| Dataset | Role | Our pipeline | Plain Claude |
|---|---|---|---|
| uav | dev | 0.67 (P 77%, R 10/17) | 0.59 |
| small | dev | 1.00 (P 100%, R 8/8) | 1.00 |
| promise-p2 | dev | 0.69 (P 69%, R 9/13) | 0.89 |
| broker | dev | 0.70 (P 80%, R 8/13) | 0.86 |
| promise-p6 | test | 0.33 (P 44%, R 4/15) | 0.64 |
| promise-p10 | test | 0.64 (P 78%, R 7/13) | 0.64 |
| library | test | 0.84 (P 78%, R 18/20) | 0.97 |
| coffee | unseen | 0.67 (P 88%, R 14/26) | 0.65 |
| etcs | unseen | 0.33 (P 28%, R 9/22) | 0.37 |
| worldvista | unseen | 0.50 (P 73%, R 8/21) | 0.69 |
| pure | unseen | 0.38 (P 83%, R 5/20) | 0.71 |
| **Mean** (11 files) | | 0.61 | 0.73 |

Every report is in `reports/<dataset>.md`.
