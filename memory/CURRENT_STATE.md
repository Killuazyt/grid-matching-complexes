# State · 2026-12-31 UTC

[REFUTED] CSS Conjecture 4.1. The [elementary sign test](../research/proofs/euler.md)
gives length 17, and the stronger [propagation theorem](../research/proofs/propagation.md)
gives the exact threshold 10. The key pair is the matching complex of the
ten-column graph with three right pendant edges, relative to its ordinary
subcomplex. Its relative homology is free in dimension 10 alone. This splits
the two high classes and allows a seam map.

[PROVED, computer-assisted] The [support theorem](../research/proofs/support.md)
uses six boundary graphs to give all the degrees, and the [top rank](../research/proofs/top-rank.md)
at length $10q$ is $2^q$ over any field. Earlier proofs use integral
labelled chains and a separate Morse calculation through 10, including
the pair. Two sweeps give matching data through 22. Direct sum reuse
extends exact integral results to 150. See [experiments](../experiments/README.md).
No long-running computations are required.

First two commits `2b36c41` and `6b28870`. Read the latest version with
`git log -1 --format='%h %cs %s'`, then [the journal](../journal/daily).

[PROVED, internal review] The [integral rank series](../research/proofs/graded-series.md)
covers all lengths and gives freeness. The signed specialization is exact
and all 1,215 nonzero ranks through 150 agree. In addition to the
[mathematical audit](../research/reviews/first-review.md),
308 individual transitions were checked on 288,721 generators.

[PROOF-CANDIDATE] The [homotopy type](../research/proofs/homotopy-type.md)
uses a relative Hurewicz realization lemma and the simple connectivity
paragraph of the propagation note. It has no dependence on the computed pair.
A broader review should concentrate on its sublevel compatibility.

[FORMALIZED] The [Lean file](../formalization/lean) checks the Euler
enumeration from the grid constraints, using only Lean 4.37.1 and Std.
It is independent of the 150-column computation. See the scope note there.

The enumerator check now compares all matching sizes at every length
from 0 through 40 by two methods. The manuscript review prompted this
additional test after 9ccca5a.
