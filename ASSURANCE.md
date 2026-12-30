# Assurance

**Status.** Unrefereed research paper. The theorems rest on written proofs; exact computer checks cover every finite
ingredient on small instances. Internal AI-assisted checking only. Not peer reviewed, not independently reproduced, not
formally verified.

**What was checked.**

- Every program exits with an error if a check fails, also under `python -O`; no program uses `assert`. All use exact
  integer and rational arithmetic.
- `code/check_line.py` compares the window dynamic program with an exhaustive minimum-mean-cycle search over all clock
  states, then confirms the exact optimal value of Theorem 1 on 214 subset-sum instances.
- `code/controls.py` applies the same tests to five deliberately wrong variants and requires each to be caught: a level
  bound one day too long, too small a base in Lemma 1, interpolation at the wrong points, Rogers' theorem reversed, and
  leaves that are too cheap for Lemma 2.
- Two separate AI-assisted adversarial readings were made of a draft, one of the proofs and programs, one of earlier work.
  The first found no false step; its wording corrections are incorporated (the abstract now says "not strongly NP-hard",
  the scope of the model is stated, edge cases are handled). The second found that the general NP/co-NP question already
  follows from the 2026 PSPACE-completeness of Pinwheel Scheduling; the paper now says so and claims Corollary 1 for trees
  only. A missing thesis citation was added.

**What is not covered.** The hand-written proofs have been read by AI systems only. Standard results are used as cited:
NP-completeness of subset sum (Karp), #P-completeness of counting independent sets (Provan and Ball), Rogers' theorem
(Halberstam and Roth; Simpson; Tao) and Toda's theorem. The searches for earlier work were bounded and do not prove
novelty.
