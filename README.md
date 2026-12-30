# Recurring deliveries with fixed turnover times are hard to schedule cheaply, even on a line

**Version 1.0.0. DOI [10.5281/zenodo.25656532](https://doi.org/10.5281/zenodo.25656532)** (all versions: [10.5281/zenodo.25656531](https://doi.org/10.5281/zenodo.25656531)).
Author: Anonymous. Everything in the package, programs included: CC0-1.0. Unrefereed research paper with written proofs;
its assurance is internal AI-assisted checking only (see [ASSURANCE.md](ASSURANCE.md)).

## What this is about

A vehicle leaves a depot every day. Each client must be visited at least once in every window of tau consecutive days,
where tau is that client's *turnover time*, and the aim is the lowest long-run average daily travel cost. Bosman, van Ee,
Jiao, Marchetti-Spaccamela, Ravi and Stougie (Algorithmica 84 (2022) 2597-2621) called this the replenishment problem with
fixed turnover times. They gave a 2-approximation on trees and a pseudopolynomial algorithm on a line, expected the line
case to be NP-hard, conjectured that the tree case is hard, and noted that it was unclear whether the decision version
lies in NP or co-NP.

## What is proved

1. **Theorem 1.** On a line with the depot at one end, minimising the average cost is NP-hard (reduction from unbounded
   subset sum). With the pseudopolynomial algorithm of Bosman et al. the line problem is weakly NP-hard, and it is not
   strongly NP-hard unless P = NP.
2. **Theorem 2.** On a tree of depth two (one trunk edge, then a star), computing the optimal average cost is #P-hard,
   even with turnover times written in unary (reduction from counting independent sets).
3. **Corollary 1.** On trees, the decision version is in neither NP nor co-NP unless the polynomial hierarchy collapses.
   For general graphs this already follows from the 2026 PSPACE-completeness of Pinwheel Scheduling together with
   Theorem 3 of Bosman et al.; trees and lines were beyond that route.

**Limits.** We do not decide whether the line problem's decision version lies in NP. The hard trees have depth two and
leaf costs that grow like 2^m. Nothing is said about the min-max objective or about better approximation on trees.

## Contents

| Path | What it is |
|---|---|
| [paper/rftt-hardness.pdf](paper/rftt-hardness.pdf), [paper/rftt-hardness.tex](paper/rftt-hardness.tex) | The paper |
| [code/](code/) | Exact checks of every finite step; [AI_INDEX.md](AI_INDEX.md) says which statement each supports |
| [results/](results/) | Their recorded outputs |
| [CLAIMS.json](CLAIMS.json), [RESEARCH_GATES.json](RESEARCH_GATES.json), [ASSURANCE.md](ASSURANCE.md), [PROVENANCE.md](PROVENANCE.md) | Records |

## Replay

Python 3.14, standard library only. From the directory `code`:

```
python -I -O run_all.py
```

It takes about half a minute, writes `results/*.txt`, and ends with `ALL PASSED` or a non-zero exit status. Timings
printed by some checks differ between machines; the verdicts must not. The checks cover small instances; the theorems
rest on the written proofs.
