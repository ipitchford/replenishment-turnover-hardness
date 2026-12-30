# Replay receipt

Replay on 30 December 2026 from a fresh `git archive` export of the package (macOS on Apple silicon, Python 3.14.7, standard library only),
command `python -I -O run_all.py` in `code/`. The digest check `sha256sum -c --strict MANIFEST.sha256` passed first.

```
check_subsetsum.py: exit 0
subset sum = unbounded subset sum after the reduction: 131 yes and 108 no instances
check_line.py: exit 0
nested DP = minimum mean cycle on 40 random small lines 0.0 s
reduction exact: 156 yes and 58 no instances 1.1 s
check_schedule.py: exit 0
explicit schedules feasible, nested and exactly at the threshold: 353 instances
check_tree.py: exit 0
forced-period formula exact; cheap-leaf control deviates 0.0 s
zero offsets minimal 0.0 s
uncovered count = sum over independent sets 0.0 s
check_primes.py: exit 0
pi(z) >= z/(2 ln z) for 20 <= z <= 2e6
lemma inequalities hold for t = 3 .. 10^6
independence polynomial (hence the independent-set count) recovered by interpolation and CRT on 40 random graphs
controls.py: exit 0
control caught: line bound off by one
control caught: subset-sum base too small
control caught: interpolation at the wrong point
control caught: Rogers reversed
control caught: cheap leaves
ALL PASSED
```

Printed timings vary between machines; every verdict is exact.
