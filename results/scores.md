# Results

F1 against each dataset's answer key (P = precision, R = real contradictions found / in the key).
LLM pipeline = Qwen proposes, Kev gate, gpt-oss verifies (`./run_all.sh <ds>`). Formal = Qwen fact cards + Prolog rules (`./run_all.sh <ds> formal`). Plain Claude = Claude reads the whole list once (`tools/claude_baseline.py`).

| Dataset | Role | LLM pipeline | Formal (Prolog) | Plain Claude |
|---|---|---|---|---|
| uav | dev | 0.67 (P 77%, R 10/17) | 0.73 (P 85%, R 11/17) | 0.59 |
| small | dev | 1.00 (P 100%, R 8/8) | 0.40 (P 100%, R 2/8) | 1.00 |
| promise-p2 | dev | 0.69 (P 69%, R 9/13) | 0.12 (P 25%, R 1/13) | 0.89 |
| broker | dev | 0.70 (P 80%, R 8/13) | 0.24 (P 50%, R 2/13) | 0.86 |
| promise-p6 | test | 0.33 (P 44%, R 4/15) | 0.10 (P 20%, R 1/15) | 0.64 |
| promise-p10 | test | 0.64 (P 78%, R 7/13) | 0.05 (P 4%, R 1/13) | 0.64 |
| library | test | 0.84 (P 78%, R 18/20) | 0.20 (P 20%, R 4/20) | 0.97 |
| coffee | unseen | 0.67 (P 88%, R 14/26) | – | 0.65 |
| etcs | unseen | 0.33 (P 28%, R 9/22) | 0.11 (P 13%, R 2/22) | 0.37 |
| worldvista | unseen | 0.50 (P 73%, R 8/21) | 0.33 (P 27%, R 9/21) | 0.69 |
| pure | unseen | 0.38 (P 83%, R 5/20) | 0.50 (P 88%, R 7/20) | 0.71 |
| **Mean** (10 files with all three) | | 0.61 | 0.28 | 0.74 |

Every report is in `reports/` (`<dataset>-llm.md`, `<dataset>-formal.md`).
