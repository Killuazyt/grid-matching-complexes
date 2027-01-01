# State · 2027-01-01 UTC

## Verified handoff

All 13 PDF files rebuilt byte for byte from the clean archive at
[4ed914d](https://github.com/Killuazyt/grid-matching-complexes/tree/4ed914ddd26706d65075910535dd8f12be641819)
using `make check-papers`. The [first paper](../paper) is at
`1286621`. Read the [three distinct questions](../docs/three-row-audit/questions.md)
before making any originality claim. The first-disproof question
is settled by earlier work. The mixed-dimension question is answered
affirmatively by Theorem 1.1. The universal integral proof in Lean
and the geometric realization in §6 have distinct scopes. No external
review or formal submission has occurred. No computation is pending.

The [algebra draft](../paper/profiles) uses checks at `f23ea8c` and
`80be8e8`, plus `make check-profile-manuscript`. SHA-256
`435512cae7862985acbdd3d4cc9b645750130a5b99abec9cd6d6e30ec8898065`. The finite-primary hypothesis applies to
every homogeneous group. For the periodic argument at `b0aafca` the
refined generator count is essential in 24 of the 768 oriented cases
at the exceptional endpoint.

The [periodic refinement](../research/reviews/three-row-interaction/periods/report.md)
uses the paper at `1286621`. Run `make check-three-periodic`.
Keep the direct term $x^6SL$ for the C family even when the other
families start earlier. The best general estimate here takes the
pointwise minimum of all available sufficient bounds.

The revised main paper is pinned at `1286621`. Use `make check-three-54`
and `make check-length-adjacent` for the subsequent independent tests.
Both logs match on Python 3.9.6 and 3.12.14.

## Coefficient reductions

[First](../research/reviews/three-row-interaction/profiles) and
[second](../research/reviews/three-row-interaction/sharp/report.md) algebra reviews
are public with the realizations, sharp bounds and independent tests.
Use `make check-length-profiles check-length-profile-review`.
The finite-group proof simplifies the suffix bound. Distinguish
prescribing a Hilbert function, prescribing just its second differences,
and prescribing only the last positive index. The general minimum
number of generators for adjacent changes remains open here.

## Three-vertex draft

The [paper](../paper/tails) uses the earlier input at `3b40443` with
certificates at `b86ad2e`. PDF SHA-256
`00575df8da1bf366ea5addb1e7bb0573b098fb131955c1a460a72364f00402c7`.
For all 512 boards on both tails use `make check-three-tails-extended`
and for the arrow tests `make check-three-tails-selected`.

[The manuscript on detection](../paper/markers) uses the certificates at
`1e2e425` plus the extra width-fourteen calculation. PDF SHA-256
`4730638c97138bbd43e4253ad49de74602123415deea05ab202d2b1a9482bb82`.
The full enumeration at width fourteen uses the upper-member cache.
The first cache, which kept lower members, was too small and was
retired. Use `make check-markers-levels` for the full seam computation.

## Marker classes

The [marker package](../research/reviews/three-markers) is a separate project result
using the ordinary integral formula in `3b40443`. Run
`make check-markers-all`. The fourth-diagonal theorem concerns
classes invisible to every maximal simplex. The raw number of maximal
matchings was already accessible via Huntemann, Theorem 8.

## Grid symmetry paper

[The 15-page paper](../paper/symmetry) and
[review record](../research/reviews/three-symmetry) give the three
separate equivariant homotopy types. PDF SHA-256
`53fb343567288e46c27616db1ce2507513ae107816447296f2823ee94771dbca`.
Use `make check-three-symmetry check-three-actions`. Additional
programs are in `check-three-symmetry-long` and `check-three-orbits`.
The first paper at `f2c3644` supplies the ordinary input.
There is no formalization of the equivariant theorem.

## Credit before discussing novelty

Read the [WRS comparison](../docs/three-row-audit/wrs) alongside the
[October evidence](../docs/three-row-audit/public-events.md). The
answer to CSS was already negative, including an integral infinite
family in He, Theorem 1, and this construction uses the same perimeter
cycle as the project. Assess the full classification separately.

## Revised first paper

[The next report](../research/reviews/three-row-3b40443) led to two local
clarifications and [a separate question comparison](../docs/three-row-audit/questions.md).
The revised 54 pages have SHA-256
`3b4c04516d270c544251b49a98bb3d193b31571468c4409a713ac3be8d5b0a6c`.
All the previous theorem numbers and command pins are retained.

The 51-page PDF at `f2c3644` has SHA-256
`9a1c78c378cd6c2892dea72001cef10fd6fffa4e9d47d153e39b36abb2fe86f4`.
[Six reports and the source recovery script](../research/reviews/three-row-cutoff)
cover the drafts leading to that version. Use the 51-page proof of
Theorem 9.6 for the $3M+16$ bound. The working papers in this review
folder give independent arguments and earlier, weaker estimates.

The 54-page PDF reviewed at `3b40443` has SHA-256
`d827f1421ea107721b7d70c38a7e3d021511a0335ad1161ba6cf103e4f5eb6aa`.
The [new test revision](../research/reviews/three-row-interaction) is
`c17bb7f` for §12.5 and the comparison with He. The original
21 commands in §§12.1–12.4 still use `a4c1f95`.

Read the [54-page version](../paper) through §6 for the complete
classification. The remaining sections are independent extensions.
The [suspended proof at d8f3c69](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper)
remains available. The new proof starts at four columns. The source
review following `30972e4` is `18967e1`. The fixed verification
revision in §12 is `a4c1f95`. The previous 39-page draft used `30972e4`.
The [three new reports](../research/reviews/three-row-a2346a1) and `make check-three-long-review`
cover the draft at `a2346a1` and its precise reviewed predecessor.
Use the included patch in a scratch export to recover that predecessor.

The revised §9 gives the effective calculation and a bound of
$\max\{16,15+\lfloor(M-1)/2\rfloor\}$ on the maximum required length, simultaneous in
the prime and power. It uses primitive integral kernels in
each degree, generic evaluation, intersections of the two coefficient
images and the dual calculation on the source. The order bound of
Corollary 9.10 uses a separate determinantal argument. The optimal order example is for general presentations.
Sections 10 and 11 distinguish the pointwise homotopy classification
from retractions across the whole diagram. The four-cycle obstruction
is for the old image from a disjoint union with a fixed tail.

At `a4c1f95` all seven Python commands and fourteen make targets
in §12 passed, plus the continuation check. A fresh Lean proof
and a separate `leanchecker --fresh GridTheorem` pass both succeeded.
The distinction between the integral formula and the geometric
realization still matters.

## Further results with independent reviews

After `4b80ea6` the [mixed coefficient and retraction reviews](../research/reviews/three-effective)
include the arguments for computing the least integer, for the
sharp nonzero support and for the positive range $2\le\ell\le10$.
Use `make check-three-effective-review`. Keep the edgeless hypothesis
on the retraction range. The old homology image in a general
attachment can strictly exceed the surviving part calculated by
separating the joining endpoints from the tail graph.

## From grid chains to the series

After `c3dc3c0` the [complete integral proof](../research/proofs/grid-homology.md)
connects the augmented deletion boundary of the actual graph to
the integral quotient at every degree. `GridPresentation.classification`
has no assumptions. The [grid and sign reviews](../research/reviews/three-bridge)
cover several components, with their additional Lean tests. Run
`make check-three-tables-lean` in a fresh environment. Allow tens of
minutes. All sublevels share the retraction, the rank formula uses
the full level. The statements do not formalize CW realization.

For the revision at `a4c1f95` the [statement review](../research/reviews/three-grid)
provides additional formal proofs on integer coefficient functions.
The independent discrete Morse calculation stops with 364, 94 and
1 cells in sizes 10, 11 and 12. Check the calculations with
`make check-three-grid-review`. The expanded formal replay is
`make check-three-grid-lean`.

## Connecting the tables

After `156c553` the [occurrence proof](../research/proofs/column-iteration.md)
compares each output with the next inputs and checks signed
translations and reflections of the column. It identifies the
homology of the final list over the integers at every length.
The separate `make check-three-bridge-review` reads an export
generated by Lean and agrees in 47 direct table comparisons.

## Local algebra of the direct proof

After `a8881c9` the [four-column formal check](../research/proofs/column-windows.md)
uses the tables at all indices to obtain the degree and filling
conditions. Its two make targets are `check-three-tables-lean` and
`check-three-windows-review`. The two whole-sum counterexamples
explain why the argument has to run on individual summands.
The older pin `30972e4` predates this addition.

## Source comparisons for the extensions

Following `30972e4` the new [result-by-result account](../docs/three-row-audit/exterior.md)
separates earlier calculations, consequences of standard theory,
overlap with the other papers in this repository and the proposed
new contributions. The two source reports concern independent-set
attachments and the integral proof. Keep the distinction between
fixed ordinary degree and fixed exterior while the degree grows.

## Attachment maps in the first manuscript

At `09f7480` the 23-page paper proved an objectwise attachment
result. The [strengthening](../research/reviews/three-attachments)
identifies a natural summand of the inclusion and proves its image
bound is attained, allowing isolated new vertices in the tail. The
[review of prior work](../docs/three-row-audit/attachments.md)
records the earlier tools and nearby statements. Two independent
calculations of the restricted row counts and the kernel agree.
Run `make check-three-attachments-review`. Compare [the proposed
four-column start](../research/reviews/three-attachments/arrow/report.md)
with the suspended proof in `d8f3c69`. See the [two fresh reports](../research/reviews/three-direct)
on the frozen direct proof and the independent calculation of the
27 cells at length four. Run `make check-three-four-start` and
`make check-three-raw-inclusions`. The
[full target and integral extensions](../research/reviews/three-exterior)
are now proved in companion notes. For a fixed pair all degrees
have a common integer torsion bound, with the same denominator for
ranks and elementary divisors. New tests are `make check-three-exterior`
and `make check-three-exterior-review`. Keep the unsigned translation
comparison, separate integral and field bounds, and use $h_1h_3=0$
for a single enlarged terminal over an edgeless tail. Check the
[typeset text](../paper) alongside the [source comparisons](../docs/three-row-audit/exterior.md).

## First manuscript re-examination

Three [independent AI reports](../research/reviews/three-row-ade4516) on `ade4516`
recommend minor revisions. [REFUTED] is unchanged. The initial
search missed the explicit SCOPE counterexample at ten over the field of
two elements and the earlier sign data at 17. Both published Morse
matrices at ten have been regenerated byte for byte.
The [signed replay](../research/reviews/three-row-ade4516/integer-replay.md) of the same orders
recovers the actual integral groups. A second reconstruction found
the same decreasing-order matrix and a determinant $-1$ minor.
[Revised source record](../docs/three-row-literature.md). Preserve
this correction in every reuse. The question of priority for the
all-length classification is distinct. The [expanded search](../docs/three-row-audit)
found no earlier valid all-length theorem. It includes the sources,
two independent computations, the public query ledger and the
content-based screen of two archive snapshots. The [public event evidence](../docs/three-row-audit/public-events.md)
places the exact SCOPE results on the public main branch by 12 October
(sign) and 25 October (explicit solution with both matrices). Distinguish
these upper bounds from the dates on the records themselves.
The [1 January follow-up](../docs/three-row-audit/follow-up.md) screened
7,871 arXiv records in four categories, with 178 items flagged.
All 42,683 distinct record tokens extracted from the pinned SCOPE
history still have a result or failed-attempt path. This check does
not address earlier versions of the contents.

The [short geometric proof](../research/proofs/ten-column-witness.md)
exhibits two ten-spheres by joining cycles and paths. Removing marked
faces gives actual wedge summands for all lengths from ten onward.
[Lean](../formalization/lean) checks the integral cocycles and the
deletion derivations through ten. Use `make check-threshold-lean`.
The interpretation as CW models is a separate written argument.
A [separate witness review](../research/reviews/witness-dcec81f)
also checked the converse exclusion of markers. All combinations
of marked products in each dimension have a diagonal pairing.
`make check-threshold-review` gives the independent finite audit.

The [22-page revision](https://github.com/Killuazyt/grid-matching-complexes/tree/736c636acb95ba02da07dac4b663957585100502/paper) credits the earlier solution in the
abstract and includes the direct construction as Proposition 2.2.
The [response](../research/reviews/three-row-ade4516/response.md)
tracks changes to the statements, proofs and references. All ten
command lines extracted from the revised PDF ran in a clean export
of `bcd78cd`. The two long calculations reproduced the stored CSVs
byte for byte.

The [two new revision reviews](../research/reviews/three-row-736c636)
locate their candidate by a reproducible patch against `736c636`.
No mathematical blocker. The second edge calculation used Euclidean
reduction in masks 0 and 2 at 22. A distinct CW search obtained the
ten-column model with 402 internal nodes. Run `make check-three-revision`.
The [second response](../research/reviews/three-row-736c636/response.md)
describes the 23-page revision of 1 January. Its §8 points to the
fixed code, review reports and tests at `6a23b28`. The results do not
require those tests. [Two more readers](../research/reviews/three-row-d8f3c69)
reviewed the exact 23-page revision `d8f3c69` without prior reports or
project code. No mathematical blocker. Preserve the transported
inclusion when collapsing the arc in §8.3, even with a disconnected
deletion. All twelve extracted commands passed. Run
`make check-three-paper-review` for the new deletion and cocycle checks.

A [finite-word calculation](../research/proofs/uniform-columns.md)
now verifies the three infinite rows of Proposition 4.1 by integral
labelled retractions for all indices. `make check-three-uniform`
also covers the six exceptional inputs. `make check-three-uniform-review`
uses a [fresh implementation](../research/reviews/three-uniform) for
the infinite rows. Both passed on Python 3.9.6 and 3.12.14. This is a
computer-assisted proof with an additional mathematical explanation.
The topological arguments still require separate verification.

The [finite reduction](../research/proofs/finite-columns.md) uses the
same integral witnesses in two stages. `make check-three-cutoff` runs
the standalone integer verifier on all 120 required cases.
`make check-three-cutoff-lean` proves the bound on the sizes of the
arrays, with the general product argument.
`make check-three-cutoff-regenerate` reproduces
the signs from the word calculation. The [independent replay](../research/reviews/three-cutoff)
uses only this table, verifies the cone lifts and the six exceptional
inputs, and detects every individual sign change. Run
`make check-three-cutoff-review`.

The [Lean replay](../research/proofs/column-certificate.md) checks
all fifteen concrete tables and every matrix equation at arbitrary
index and sublevel. `make check-three-tables-lean` builds the closed
theorems from scratch. Run `make check-three-tables-data` to compare
with the table generator and `make check-three-tables-review` for
the [independent reading](../research/reviews/three-tables) of the
literal arrays and all 19,248 required pairs of positions. The
model comparison includes the next principal state, surplus cells
and their exact counts, with a separate proof for the empty path. A second
[independent audit](../research/reviews/three-cones) at `e81b142`
checked semantic details and identified the hand steps at the cones.
`make check-three-cones-review` repeats the 368 restrictions. The
[extension](../formalization/lean/ColumnComplete.lean) now checks
`full_columns` and `full_grading` unconditionally for all indices and
all sublevels with the homotopy and actual chain maps. Use the same
full replay command. It also checks `input_complex` and `terminal_homology`,
identifying the [quotient of cycles by boundaries](../research/proofs/terminal-homology.md)
with the zero-step ranks over the integers. The [separate reader](../research/reviews/three-terminal)
gives a basis argument. Run `make check-three-terminal-review`.
Reflection, shifts of the whole column, iteration and topological use
still have written arguments.

The [recurrence proof](../research/proofs/normalized-ranks.md)
formalizes the two different terminal rules of the first paper.
Run `make check-three-ranks-lean`. With the shifts and terminal ranks
as input, it proves the exact support, rational equations, uniqueness,
diagonal ranks and arithmetic windows for desuspension. An independent
formal check against the actual grid signed enumeration now runs for
every length. The geometric arguments remain written proofs.
The [fresh review](../research/reviews/three-ranks) covers
`ThreeRanks.lean`. Two further Lean checks verify its example
$12\ne10$ at eleven and the unique parity case of least slack
in the strict inequality. Run `make check-three-ranks-review`.

The [two finite sums](../research/proofs/finite-multiplicities.md)
remove coefficient extraction from the answer to Goyal, Shukla and
Singh, Question 20 of the retracted paper. They give polynomials in
the return index at fixed excess length after division by $2^j$.
Run `make check-three-finite-review` to test both through length 180.
The question for all rectangles (Conjecture 21) is separate.

## Earlier handoff

The original three-row question is [REFUTED]. Its [short certificate](../research/proofs/euler.md),
[full classification](../paper/README.md) and [sign distribution](../research/proofs/sign-runs.md)
are logically distinct. The last mathematical commits were `58b7f42`
(complete graphs and boards) and `f0ac428` (signs). The [bilingual
guide](../README.md#reading-guide) and `make check-papers` were added in
`23fed90`. Use `git log -1` for the current snapshot.

No computation needs resuming. The [next steps](NEXT_STEPS.md) give
independent continuations. For the original grid theme, start with
item 1 and inspect the middle-vertex obstruction. For the last long
manuscript, start with item 2 and §18.4. The nine PDFs were independently
rebuilt from the tracked sources, with identical bytes. No external
human review, submission or outreach has occurred.

## Research record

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

[PROVED, internal review] The [homotopy type](../research/proofs/homotopy-type.md)
uses a relative Hurewicz realization lemma and the simple connectivity
paragraph of the propagation note. It has no dependence on the computed pair.
The [second audit](../research/reviews/manuscript-review.md) checks the
sublevels, natural relative Hurewicz maps and compression separately.

[FORMALIZED] The [Lean file](../formalization/lean) checks the Euler
enumeration from the grid constraints, using only Lean 4.37.1 and Std.
It is independent of the 150-column computation. See the scope note there.

The enumerator check now compares all matching sizes at every length
from 0 through 40 by two methods. The manuscript review prompted this
additional test after 9ccca5a.

The [23-page revision](https://github.com/Killuazyt/grid-matching-complexes/blob/d8f3c691700a150c89e9e93c5b793abe48cbf57b/output/pdf/three-row-matching-complexes.pdf)
and [source](../paper) consolidate the proof and add a theorem for
[arbitrary attachments](../research/proofs/continuations.md). In the
paper $Q$ denotes the polynomial called $Q_0$ in the proof notes.
[PROVED, internal review] A visit to $J_7$ blocks every joining edge.
The return series is $tR/Q_0$. Separate dimension bounds desuspend
the wedge summand. This applies to torsion as well. The complete
graph example is checked by integral elimination.

The last pre-manuscript commit was 81242bc. Both `make check` and
the independent SymPy test passed. The manuscript build instructions
are in [paper](../paper). No external review has been obtained.

After 6a041c5 the [four-row results](../research/proofs/four-row-support.md)
give exact link bounds in the sense of depth, support in sizes
$\lceil(4n-1)/3\rceil$ through $\lfloor3n/2\rfloor$ and the even
[top rank](../research/proofs/four-row-top.md). The latter comes
from two local patterns whose [spheres split off](../research/proofs/four-row-splitting.md),
even with arbitrary attachments on the last column. The [verification](../research/reviews/four-checks.md)
includes a separate raw enumeration. The integral table ends at 13,
the resulting [wedge argument](../research/proofs/four-row-short.md)
at 12. No process is required to maintain these data.

After 8b6e90e, the [projection criterion](../research/proofs/detection.md)
detects spherical classes even after completing a graph, whenever it
is tiled by cycles of lengths two modulo three and three-vertex paths
with at most one unused vertex. It gives the upper bound on depth
in every dimension for a product of paths with at least two nontrivial
factors. A [signed area calculation](../research/proofs/grid-area.md)
gives the exact image under a further projection to graph flows in
two dimensions for $mn\equiv2\pmod3$. This does not give the full rank
of the map to the complete graph. Run `make check-grids` for the five
small covers. No running job is needed.

After 6ca4454, [an integral filling](../research/proofs/complete-fourteen.md)
gives the exact exponent 15 for the fourth group of $M(K_{14})$.
Together with [two field ranks](../research/lemmas/complete-ranks.md),
already known from Jonsson and reproduced here, this establishes
$(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}$. The same rank program
reproduces the bottom rank 56 on twelve vertices over $\mathbb F_3$.
The orbit argument uses integral generation twice, including the
Petersen graph. The check `make check-complete` does not depend on the
search script. No computation needs to be left running.

After 929b805, [the general result](../research/proofs/complete-bottom.md)
determines the bottom integral homology at every $n\ge12$. At
$n\equiv0$ the rank is $\binom{n-1}{2}+1$. At $n\equiv2$ it is the
quartic formula (1). Both cases are over the prime three, with the
additional 5-part at 14. The [module proof](../research/proofs/complete-modules.md)
gives the submodule lattice in the first case and a direct sum of
simple Specht modules up to sign in the second. The
[internal checks](../research/reviews/complete-graphs.md) include a
second calculation on raw faces. Read the
[December source comparison](../docs/complete-graphs.md) before making
any claims about novelty. No current computation is needed for restart.

After 0eb6792 the [block partition](../research/proofs/rectangle-depth.md)
proves the sharp homotopical depth and vertex-decomposability through
that dimension for all rectangles. This completes the two-dimensional
case of Jonsson's Conjecture 2.6 without a finite calculation.
The [audit](../experiments/verification/check_rectangle_depth.py) covers
68,450 terminal branches through eight by eight plus 500 samples of
larger sizes. The proof of sharpness uses the earlier detection result
when both sides are nontrivial and a maximal matching on a path otherwise.
No external review has been obtained. No running job is needed.

After 09c9b06 a [fixed point argument](../research/proofs/periodic-depth.md)
extends the depth formula to all products of two paths or cycles.
The four mixed configurations and the single-cell strip case have
passed internal review. The test is part of `make check-grids`.

After 10882a5 the [finite layer inequalities](../research/proofs/strip-depth.md)
give the depth formula for path products of cross-section at most
eleven with one arbitrary side. This includes the $2\times2\times2$
cross-section. Check all 337,971 boundary words with `make check-depth`.
The inputs record only integer weights. They do not assume a specific
length or a limiting recurrence. No search needs to run for recovery.

The [ten-page depth paper](../output/pdf/depth-of-grid-matching-complexes.pdf)
combines the results through c1be4fb. It gives a single fixed point
argument for open and periodic cases. Its final finite input links
are pinned to that revision, which contains both verifiers.
Use `make paper-depth` to rebuild.

After 85c83ad the [odd top series](../research/proofs/four-row-odd.md)
completes the four-row top ranks. At $n=3q+1$ the [bottom group](../research/proofs/four-row-bottom.md)
is free of rank $1,6,2q^2+2q+3$ for $q=0,1,\ge2$ respectively.
The [review](../research/reviews/four-endpoints.md) reproduces the
identities on 61 and 59 states, using new pivot choices. A failed
map at a selected label in another order is a reason to keep the
chain checks. Run `make check-four` to verify the main arithmetic.
The [explicit bottom spheres](../research/proofs/four-row-bottom-spheres.md)
require only local pairings and the support estimate. No jobs need
to be resumed.

After 4a5f51d all [top classes](../research/proofs/four-row-top-spheres.md)
and the whole [bottom line at lengths one modulo three](../research/proofs/four-row-bottom-lift.md)
split off geometrically. The [geometric pair criterion](../research/proofs/four-row-geometric-pairs.md)
gives the four-row wedge classification through twenty columns.
Only length 19 needs the bottom projection in this proof. The
[review](../research/reviews/four-geometry.md) has the dependency
order and commands. `make check-four-compare` compares two integral
algorithms on every state pair. The [union quotient](../research/lemmas/union-seam.md)
is especially convenient for low-degree obstructions.
At thirteen columns [the square test](../research/proofs/four-row-sq2.md)
is a further check independent of two-sided gluing. No computation
needs to stay running.

After 3527167 the [even](../research/proofs/four-row-even-second.md)
and [odd](../research/proofs/four-row-odd-second.md) calculations
determine the second highest ranks on four rows. The deficit of
size $k$ on an ordinary length $n$ is $3n-2k$. Even deficit two
is spherical. Both number formulas hold over every field, giving
torsion-freeness in the highest three degrees at all lengths.
The [joint test](../research/reviews/four-second.md) compares
11,262 terminal matrices and uses polynomial cross multiplication.
The [four-row guide](../research/proofs/four-row-guide.md) organizes
the dependencies. The checks need no saved in-memory state.

After 8fc1393 the four-row [return proof](../research/proofs/four-row-returns.md)
gives a geometric splitting for every attached graph. Only genuine
visits to state 0 can terminate. An intermediate state-1 stop reserves
a column for the next step. The cohomological quotient argument
handles the two exceptional transitions. The [growth calculation](../research/proofs/four-row-growth.md)
gives an exponential total and a lower bound with the correct
leading coefficient in deficits zero to three. Run
`python3 experiments/verification/check_four_row_returns.py`.

After a1dfef5 the [two-term estimate](../research/proofs/four-row-asymptotic.md)
works for every fixed deficit over all fields. One four-state strongly
connected component accounts for the exponential term of the lost
cube bound. The [audit](../research/reviews/four-asymptotic.md)
recomputes the graphs. The [inclusion estimate](../research/proofs/four-row-attachments.md)
uses a single labelled equivalence before any joining edges and a
fixed order of cone steps. The projection onto the common diagram
summand bounds even the sum of the kernels. No long-running process
needs to be resumed.

After e74df3b the [odd splitting](../research/proofs/four-row-odd-second-spheres.md)
finishes the top two four-row sphere layers for all lengths. For
the 14 wider cases use [the product lemma](../research/lemmas/product-obstructions.md).
Both tensor orders work. Reversing each internal basis as well can
fail the path test. See [the audit](../research/reviews/four-product.md).
Use `make check-four-product`. These checks start from the public
basis certificate and require no saved process.

After 3cd5786 [integral ranks through length 25](../research/proofs/four-row-extended.md)
now give the wedge theorem through 23 and at 25. The two seam
constructions agree on 25,816 integral pair results. The single
missing dimension at length 24 is 33. Use `make check-four-extended-compare`
to verify both presentations from scratch. No job needs to be resumed.

After 18b914a, [double-ended blocks](../research/proofs/four-row-uniform.md)
and a [phase lift](../research/proofs/four-row-denominator.md) prove
the exact four-row denominator at every fixed deficit. Use
`make check-four-uniform`. The [review](../research/reviews/four-uniform.md)
records the correction of the projection sign. The [primary multiplicity
theorem](../research/proofs/four-row-torsion-propagation.md) is conditional.
No example with torsion is known here. No job needs to be resumed.

After 05fb844, [the leaf test](../research/proofs/four-row-boundary.md)
is sharp at every size and gives explicit top losses in four rows.
The [closed-strip table](../research/proofs/four-row-closures.md)
contains three-torsion for the reversed seam at lengths 4 and 7.
Run `make check-four-boundary`. No calculation needs to be resumed.

After b747570, [the four-row trace](../research/proofs/four-row-trace.md)
uses the full six-end matrix. It gives both straight and reversed
seams, including a linear length threshold in the deficit. The
[review](../research/reviews/four-trace.md) checks the placements
and the noncancellation at both unit roots. Run `make check-four-boundary`.
No long computation needs to be resumed.

After e6fb8e6 [the moving pole](../research/proofs/four-row-moving-pole.md)
gives uniform asymptotics also at growing deficits. For
$N=(n-d)/2$ the guaranteed fraction changes at $d$ of order $\sqrt N$.
The [actual seam loss](../research/proofs/four-row-seam-loss.md)
is still only of order $d(d-1)/N^2$ in the sublinear range.
[Thresholds](../research/proofs/four-row-thresholds.md) separates
a conditional law from the unconditional field comparison.
Use `make check-four-scaling` after the prerequisites. No restart required.

After d63a7cf, use `make check-four-lower`. The [open calculation](../research/proofs/four-row-lower.md)
gives a sextic at $3q$. The [53-state calculation](../research/proofs/four-row-cyclic-bottom.md)
at $3q+1$ gives all permutation seams. Only two states can contribute
in the bottom degree. The [Moore theorem](../research/proofs/four-row-moore.md)
uses actual maps with an $R=\mathbb Z[1/2]$ cellular chain comparison.
The final splitting and persistence in homology are integral.
No job needs to be resumed.

After bd86092, [length nine with row reversal](../research/proofs/four-row-nine.md)
has two Moore summands of order nine in dimension 11. The others
are 27 Moore spaces of order three, three 11-spheres and 3,764
12-spheres. Run `make check-four-nine` for the integral proof and
the separate mod-27 cross-check. No long calculation is pending.

After 72c537d see [the planar table](../research/proofs/planar-torsion.md).
The graphs have degree five, three, four and four, and their
matching complexes have a single Moore summand each. Use
`make check-planar`, with no generation of graphs. A separate
small-order census is in progress. It is unnecessary for the four
existence proofs. To redo the census, pipe `plantri -pc1m2g n` to
`tmp/plane/scan census n` for each integer n from four to eleven,
substituting the number at both occurrences. Compare counts and
resolve every nonzero residual matrix separately. Version 5.8,
order eleven split into 48 classes using `i/48` for `i=0,…,47`.

After 760eeae the [cubic examples](../research/proofs/cubic-torsion.md)
reach order 27 on 48 vertices. The six words in `check_cubic.py` give
all the input data. Use `make check-cubic`. No saved pivots are needed.
The planar census is separate and continues. A local construction to
transfer independence complexes to matching complexes is under review.

After b05f4b6, [universality](../research/proofs/universality.md)
has a short proof by the local cochain and a second proof with
all summands. Both are independent of computation. The optional
`make check-pentagon` checks the local data and a short list of
examples in two implementations. The graph of the initial search
was replaced by a smaller edge list with all three ports cofacial.
For provenance see the [literature notes](../docs/universality.md).
The ongoing census is separate.

After 1083711 use [first torsion](../research/proofs/first-torsion.md)
for the exact $b_1=3$ (`make check-first`) and [annihilator upper
bounds](../research/proofs/annihilator-upper.md) for all $i$.
Question 8.1 includes capacities, loops and parallel edges. There
are 40 exceptional simple graphs. Every one has exactly seven
nonisolated vertices. Next exploit the pentagon transfer to quantify
the planar lower bound, and check the fundamental group in the
small matching-number cases.

After 3ba7dd1, see the [logarithmic transfer](../research/proofs/logarithmic-torsion.md).
It combines [Jin et al., Lemma 4.1](https://arxiv.org/pdf/2612.38458v1#page=8)
with successive complete bipartite replacements. For a cyclic order
$q$ it uses $O(\log q)$ vertices and a plane drawing of bounded
strip width. This supplies the lower bound for the planar annihilator.
Run `make check-pentagon` for the optional sample checks.
The separate cylinder integral check now reaches 20. Its proof and
scripts are in preparation.

After 9275566 the [fundamental groups](../research/proofs/first-homotopy.md)
are classified. Use `make check-first` to include the word calculation.
The argument at matching number four suggests a general criterion
for equality in the connectivity bound, now being investigated.
The small planar searches have finished and need no further runtime.
Verification of the resulting table is in preparation.

[PROVED, internal review] The [line graph equality criterion](../research/proofs/line-graph-equality.md)
for $rp$ disjoint edges gives a free bottom group and a geometric
splitting. The [Ryser link questions](../research/proofs/ryser-links.md)
both have negative answers. [Source version and checks](../docs/line-graphs.md).
Do not conflate equality with the case of an odd matching number.
The component formula has no computer dependency. `make check-lines`
also checks the exceptional directions over the field of order four.

[PROVED, internal review] The [wall replacement](../research/proofs/simultaneous.md)
realizes all edge subsets at once. Combining it with the logarithmic
drawing and [exact-order host](../research/proofs/hamiltonian.md)
gives a single Hamiltonian cubic bipartite planar graph of each
large even order with double exponential torsion in a whole interval
of degrees. There is a [separate grid link realization](../research/proofs/box-links.md).
Use `make check-hosts` for the auxiliary finite checks.

[PROVED, internal review] The [claw-free comparison](../research/proofs/claw-free.md)
separates the homotopy types by components even for multigraphs.
For connected spaces the current comparison is with **simple**
matching graphs only. The [slice lemma](../research/proofs/suspension.md)
gives an actual iterated suspension model. In particular $\nu\ge4$
gives a suspension, sharp at the 3 by 4 chessboard.

[PROVED] The [last question of HNS §5](../research/proofs/odd-certificate.md)
is now handled by a separate certificate with a smaller matching,
squares, an edge or one small subgraph. The [local relations](../research/proofs/odd-presentation.md)
also give integral homology. The [split injection](../research/proofs/odd-structure.md)
reduces the exponent to seven and ten vertices. The exponent uses computer assistance. A [direct argument](../research/proofs/odd-fundamental.md)
now removes that dependence from the fundamental group step at
matching number three. `make check-odd` verifies the ten-vertex
calculation and tests the certificate on full matrices.

[PROVED, computer-assisted] [The second-degree bound](../research/proofs/second-torsion.md)
is $b_2=3$ including loops and repeated edges. Use `make check-second`.
The unrestricted matching number five case follows from the odd
reduction. A slower independent test in `make check-second-full`
is still marked [PROOF-CANDIDATE]. The [geometric splitting](../research/proofs/odd-splitting.md)
realizes every first allowed class at odd matching number at least
five on a wedge of spheres and Moore spaces. Every first allowed
torsion element survives one of the small graph projections.

[PROVED] [The facet lower bound](../research/proofs/saturation.md)
now holds in all dimensions. It is a counting argument and gives
the equality criterion for one cycle at order divisible by three.
[The clipped tube](../research/proofs/two-layer.md) gives the actual
depth at $2\times(3a+2)\times n$ and certain closures with computer
assistance. `make check-tubes` also verifies the other new closures.
Both strip-depth verifiers passed all sixteen inputs.

The equality test for the [maximal matching bound](../research/proofs/saturation.md)
now works with any number of cycle factors, at order divisible by
three. A single odd cycle obstructs equality unless some cycle
length is itself divisible by three.

[PROVED, computer-assisted] [The minimal second torsion graphs](../research/proofs/second-cores.md)
are tabulated. Distinguish the 235 simple minimal cases from the
227 ten-point cases with a perfect matching. [For fixed odd
matching number](../research/proofs/odd-obstructions.md) the
restriction changes the list to 228 at each $k\ge2$. A
[simultaneous wedge decomposition](../research/proofs/odd-rank.md)
gives the precise multiplicity as a nonnegative sum. Run
`make check-cores`. The free rank remains a separate question.

[PROVED, computer-assisted] The [planar census](../research/proofs/planar-census.md)
proves the icosahedron uniquely smallest at 12 vertices in the
simple planar class. At 16 the cubic polyhedral minimum is unique.
At 18 two graphs attain the quartic polyhedral minimum.
Run `make check-census PLANTRI=/path/to/plantri` using version 5.8.
The extended manifest covers 250 jobs, 117,172,278 inputs counting
repetitions and 615 distinct residual graphs. The cubic range ends
at 26 vertices and the quartic at 22. All jobs have finished.
[New orders 4, 5 and 7](../research/proofs/planar-census.md#four-homotopy-types-on-21-vertices)
occur at quartic order 21. Use `make check-quartic` for all matching
faces of the four examples. No census process is required.

The [three-row sequel](../paper/cylinders) covers all 41 endpoint
choices and the cylinder. [PROVED, computer-assisted] The endpoint
theorem fixes one end, and only the individual inclusions are
diagonalized. The cylinder theorem gives a cone presentation for
all lengths, exact support for $n\ge10$, rank estimates and sphere
summands. The full wedge classification is proved through 20. Use
`make check-cylinders`, `make check-cylinders-review` and
`make check-cylinders-long`. The 20-column run checks 86,093 unit
pivots and the remaining 460 by 39,664 matrix of rank 46.
The 77-page draft is built with `make paper-cylinders`.

[PROVED, internal review] The [ordered sweep](../research/proofs/planar-path-retracts.md)
gives a sphere retract for every indicated partition of a planar
graph into triples. Both rectangles and cylinders have an actual
bottom sphere wedge summand. [PROVED, computer-assisted] At
$4\times(3q+1)$ the [straight cylinder](../research/proofs/four-row-straight-integral.md)
has **both** bottom generators as integral sphere summands. The
retraction argument itself uses no finite tables. The [review](../research/reviews/planar-sweep.md)
explains compatibility at the six-cycle.

[PROVED, computer-assisted] At four rows the
[open top sphere factors](../research/proofs/four-row-seam-top.md)
survive any partial permutation seam. The
[loss coefficients](../research/proofs/four-row-partial-seams.md)
distinguish 2413 and 3142. Run `make check-four-seams`.
The next problem is the exact eventual rank loss at fixed deficit.

[PROVED, internal review] [High girth](../research/proofs/high-girth.md)
adds Hamiltonicity to regular, maximally vertex-connected
bipartite graphs at every sufficiently large even order. The
arbitrary-input suspension theorem allows a signed offset. Use
`make check-high-girth`. At girth $\log_{r-1}N-O_r(1)$ the inner
torsion exponent has size $\Omega_r(N/\log N)$.

[PROVED, internal review] The [rankings proof](../research/proofs/annihilator-rankings.md)
improves the uniform double logarithm to $O(p^2\log(p+1))$ with
an explicit constant. It applies to loops, parallel copies and all
capacities. Keep the binomial bound $(\mathrm e N/p)^p$ in the
simultaneous probability argument, especially at growing capacity.
The older [block proof](../research/proofs/annihilator-log.md)
gives separate information on labelled chain complexes.

**Correction at zero deficit.** The two *simultaneous* end leaf
test has losses 1, 2, 2 at lengths 2, 4, 6 and zero from eight on.
This leaves the single-end, intersection and permutation seam
claims unchanged. See [the short proof](../research/proofs/four-row-seam-loss.md#the-short-even-exceptions).
The extra verifier now runs with `make check-four-seams`.

[PROVED, internal review] The [transposition proof](../research/proofs/complete-cuts.md)
replaces both finite mod-three rank inputs for the complete-graph
formulas and the filling for the 14-point exponent bound. Keep
Karasuma's Lemmas 2.1–2.2 and Proposition 6.8(c) explicit in the
source comparison. The 5-rank 233 is prior work.

[PROVED] [Line graph manuscript](../paper/connectivity) now includes
the entire computer-free equality argument and separate computer-assisted
torsion results. The key split injection is Proposition 4.3. The
small fundamental group classification is needed only for the
stronger classification and exact torsion counts. Use `make paper-connectivity`.

[PROVED, internal review] The [ordered elimination](../research/proofs/annihilator-lex.md)
supersedes the asymptotic bound from the rankings proof. For
$p=i+1$ and minimum capacity $d$, the base-two double logarithm
is at most $600(p/d)^2$. At uniform capacity the least integer
itself is computable by bounded graph enumeration. The
[matching planar lower bounds](../research/proofs/capacity-realization.md)
use a suspension on the original matching complex. Recheck with
`make check-capacity`. The older ranking lemma remains valid.

[PROVED, internal review] The [torsion manuscript](../paper/torsion)
gives the sharp minimum size $P(d)=\lfloor d(d+2)/2\rfloor$ for
simple graphs at uniform capacity $d$ for odd $d\ge7$ and even
$d\ge10$. The [classification at equality](../research/proofs/capacity-threshold.md)
covers $d\ge3$, even with unbounded graph order. The degree
is $P(d)-1$. Part III gives the separate [PROVED, computer-assisted]
proofs of $b_1=b_2=3$. Run `make paper-torsion` and `make check-capacity`.

The [planar and regular graph paper](../paper/universality) assembles
the full three-label splitting, quantitative realizations,
Hamiltonian constructions and the separate minimum-order result.
The [additional review](../research/reviews/pentagon-girth.md)
covers the naturality of the maps and the regular completion.
The final bipartite replacement requires disjoint endpoint sets.
The graph construction always has this property.

[PROVED, computer-assisted] The [four-row seam paper](../paper/four)
includes exact first losses and ranks for every partial permutation.
For [sixteen permutations](../research/proofs/four-row-moore-growth.md)
both the exhibited Moore summands and the total number of elementary
divisors of order three have order $m^{d-3}\varphi^m$ at fixed
$d\ge3$. The small graph here is two open strips joined once.
The direct and reversed closures are outside this list. Use
`make check-four-seams check-four-seams-review`.

[PROVED, internal review] The [planar paths paper](../paper/paths)
uses a single homotopy in consecutive squares, giving an
Eisenstein-integer detector for all path partitions. For partial
straight closings in one fixed direction, the common spheres split
over the full subset diagram [PROVED, computer-assisted]. Their
degree can exceed the bottom degree of an intermediate complex.
See [alternating rows](../research/proofs/alternating-rows.md).
Checks are `make check-paths`. The two extreme objects also have
a separate proof without the ten intermediate checks.

[PROVED, internal review] The [52-page manuscript](../paper/complete)
covers both families in [Karasuma's question (6)](../docs/complete-graphs.md).
The rank on 23 points at seven is 3,456,026. For boards with
$t+x,t+y$ points, $x,y\ge2$, $p\le x+y-1$ an odd prime, §18.2
gives the exact first size and persistence for all larger $t$.
See [review](../research/reviews/chessboard.md) for the critical
filtration on two minimizing pairs. Sections 19–20 realize
the splitting of the suspended link, with one torus exception.
Run `make check-complete check-boundary check-boundary-review`
and `make paper-complete`. No computed dimensions are premises
of the uniform proofs.

[PROVED, internal review] The [Euler follow-up](../research/proofs/sign-runs.md)
settles nonvanishing, the sharp 22-term window, the lengths of all
sign runs and the sign densities. Use `make check` for the new rational
certificates. Lean still covers the original count and sign test only.

## Three exterior vertices

Use [the proof guide](../research/reviews/three-tails) with first-paper
revision `3b40443` and `make check-three-tails-selected`. The old image
is defined from the empty board even for a selected subposet omitting
that board. Spatial statements are in the based homotopy category.
