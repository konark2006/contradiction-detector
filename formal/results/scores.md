# Formal approach: results

F1 of the Prolog route (`formal/run_formal.sh <ds>`) against each answer key, next to the main pipeline and
plain Claude. P = precision, R = real contradictions found / in the key. coffee: fact cards never extracted.

| Dataset | Role | Formal (Prolog) | Main pipeline | Plain Claude |
|---|---|---|---|---|
| uav | dev | 0.73 (P 85%, R 11/17) | 0.67 | 0.59 |
| small | dev | 0.40 (P 100%, R 2/8) | 1.00 | 1.00 |
| promise-p2 | dev | 0.12 (P 25%, R 1/13) | 0.69 | 0.89 |
| broker | dev | 0.24 (P 50%, R 2/13) | 0.70 | 0.86 |
| promise-p6 | test | 0.10 (P 20%, R 1/15) | 0.33 | 0.64 |
| promise-p10 | test | 0.05 (P 4%, R 1/13) | 0.64 | 0.64 |
| library | test | 0.20 (P 20%, R 4/20) | 0.84 | 0.97 |
| coffee | unseen | – | 0.67 | 0.65 |
| etcs | unseen | 0.11 (P 13%, R 2/22) | 0.33 | 0.37 |
| worldvista | unseen | 0.33 (P 27%, R 9/21) | 0.50 | 0.69 |
| pure | unseen | 0.50 (P 88%, R 7/20) | 0.38 | 0.71 |
| **Mean** (10 files with a formal run) | | 0.28 | 0.61 | 0.74 |

Every report: `<dataset>-formal.md` in this folder.
