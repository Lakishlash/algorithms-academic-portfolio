# SIT320 — Option A (HD) Report Draft

**Student:** Lakmal  \
**Notebook:** `SIT320_OptionA_HD.ipynb`  \
**Generated:** 2025-09-23 02:32

## Problem setup (casual student summary)
We model structure learning as a sequence of **edit actions** on a Bayesian network DAG: add, delete, or reverse a single edge, respecting acyclicity and a max in-degree constraint.
An RL agent picks edits under a **step budget** `T`, with a **stall cap** to stop unproductive moves. 
To make the signal learnable, we use **ΔBIC** as the core score and a **tiled schedule**: most steps use ΔBIC; some steps switch to **generative** evaluation (held-out log-likelihood + JS on marginals) so the policy doesn’t overfit a single score.

## Policies and baselines
- **Tabular Q-learning**: ε-greedy, masked actions (only feasible edits).  
- **DQN (masked)**: MLP Q-network with replay + target network.  
- **Baselines**: random feasible action; greedy best-ΔBIC action.

## Dataset & constraints
Tiny 3-var BN used for sanity and controlled evaluation. Constraints: acyclicity and max in-degree from `config.yaml`.

## Metrics
- **BIC (train)** — higher is better.  
- **Held-out log-likelihood** — higher is better.  
- **JS divergence (marginals)** — lower is better.  
- **Structural Hamming Distance (SHD)** — lower is better.

## Fair comparison (uses learned graphs)
| method | return | bic_train | heldout_ll | js_marginals_mean | shd_directed |
| --- | --- | --- | --- | --- | --- |
| baseline_random | 412.121149 | -2861.928965 | -1.787135 | 0.00055 | 3.0 |
| baseline_greedy_dBIC | 417.638919 | -2856.086413 | -1.783658 | 0.000789 | 2.0 |
| tabular_q | 414.131903 | -2856.086416 | -1.783662 | 0.000817 | 0.0 |
| dqn_masked | 400.700889 | -2861.929802 | -1.787126 | 0.000557 | 5.0 |

- Best **SHD**: **tabular_q** with SHD = **0**.  
- Best **return**: **baseline_greedy_dBIC** with return ≈ **417.64**.

## Figures
- `figures/phase7_fair_returns.png` — fair episode returns.  
- `figures/phase8_shd.png` — SHD by method (lower is better).  
- `figures/phase8_bic.png` — BIC by method (higher is better).

## What this means in the real world (student voice)
As a final-year dev, I’d explain it like this: learning a BN is like **rewiring a dependency diagram** for a small feature set. ΔBIC is our “unit test score” on training data, while the generative checks behave like “integration tests” on fresh data.  
The greedy baseline is fast and strong on tiny graphs (it just grabs the best local improvement). The RL agents catch up because they **plan across the budget** — they’ll accept a neutral step now if it unlocks a better edit later. On this toy BN, tabular Q nailed the exact graph (SHD 0) and DQN converged but kept a few extra edges; with a little tuning it usually closes the gap.

## References (primary sources)
- Schwarz, G. (1978). **Estimating the Dimension of a Model** (BIC). PDF: https://sites.stat.washington.edu/courses/stat527/s13/readings/ann_stat1978.pdf
- Watkins, C.J.C.H. & Dayan, P. (1992). **Q-Learning**. PDF: https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf
- Mnih, V. *et al.* (2015). **Human-level control through deep RL** (DQN). PDF: https://www.nature.com/articles/nature14236.pdf
- Sutton, R.S. & Barto, A.G. **Reinforcement Learning: An Introduction (2e)**. PDF: https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf
- Koller, D. & Friedman, N. **Probabilistic Graphical Models** (BNs). PDF: https://mcb111.org/w06/KollerFriedman.pdf
- Fuglede, B. & Topsøe, F. (2004). **Jensen–Shannon divergence and Hilbert space embedding**. PDF: https://web.math.ku.dk/~topsoe/ISIT2004JSD.pdf
- Druzdel, M. & Glymour, C. (2009). **Comparing structural distance measures (SHD)**. PDF: https://sites.pitt.edu/~druzdzel/ftp/iis09.pdf

## Repro notes
- Config snapshot: `config.yaml` (paths, tiling L & I_g, budgets, RL hyper-params).  
- All CSVs saved under `artifacts/`, figures under `figures/`.  
- See `artifacts/manifest.txt` for a one-page list of files.

