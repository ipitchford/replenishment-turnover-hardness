# Guide to the package

This package contains the paper *Recurring deliveries with fixed turnover times are hard to schedule cheaply, even on a
line* ([paper/rftt-hardness.pdf](paper/rftt-hardness.pdf)) and exact checks of every finite step of its proofs.

Problem: min-avg replenishment with fixed turnover times (rftt) of Bosman et al., Algorithmica 84 (2022) 2597-2621,
doi:10.1007/s00453-022-00974-4. Main results: (Theorem 1) NP-hard on a line with the depot at one end, hence weakly
NP-hard on lines; (Theorem 2) computing the optimum is #P-hard on trees of depth two with unary turnover times;
(Corollary 1) on trees the decision version is in neither NP nor co-NP unless the polynomial hierarchy collapses.

Not claimed: NP membership or non-membership of the line problem; anything about min-max rftt or approximation ratios;
hardness for trees with small edge costs. The general-graph NP/co-NP question is credited to Fotakis et al. 2026 with
Bosman et al. Theorem 3.
Status: unrefereed, AI-assisted; not peer reviewed; not independently reproduced; not formally verified.
Version 1.0.0, doi:[10.5281/zenodo.25656532](https://doi.org/10.5281/zenodo.25656532); author: Anonymous (Evidence Press). Start with [README.md](README.md).

## Which program supports which statement

| Statement in the paper | Program | Recorded output |
|---|---|---|
| Lemma 1 (unbounded subset sum is NP-complete): the digit reduction | [code/check_subsetsum.py](code/check_subsetsum.py) | results/check_subsetsum.txt |
| Theorem 1: exact optimal value (c_top + mu - b)/L and the yes/no answer | [code/check_line.py](code/check_line.py) | results/check_line.txt |
| Theorem 1, upper bound: the explicit nested window | [code/check_schedule.py](code/check_schedule.py) | results/check_schedule.txt |
| Lemma 2 (exact periods), Rogers' theorem on small cases, the formula for U | [code/check_tree.py](code/check_tree.py) | results/check_tree.txt |
| Lemma 3 (prime supply) and the recovery step of Theorem 2 | [code/check_primes.py](code/check_primes.py) | results/check_primes.txt |
| Deliberately wrong variants are caught | [code/controls.py](code/controls.py) | results/controls.txt |
| Everything at once | [code/run_all.py](code/run_all.py) | prints ALL PASSED |
