# Reproducing the calculations

Run in the repository root. Python 3.9+ suffices, with no third-party
packages. Tested on CPython 3.9.6 and 3.12.14. No network, external data
or background jobs are needed.

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
~~~

| Check | Method | Scope |
|---|---|---|
| Euler | Row masks against vertex deletion | every coefficient and signed count through 40 |
| Strip | Label-preserving integer chain contractions | $M_1,\ldots,M_{12}$ and the absolute and relative extension at 10 |
| Morse | Independent face-poset algorithm on the actual graph | $M_1,\ldots,M_{10}$ and the absolute and relative extension at 10 |

The first two checks compare the stored data in `experiments/results/`.
The third prints its own ranks and tests them against the finite lemma.
Its peak memory in a local run was about 100 MB. Each check can be
restarted from the beginning in seconds. A failed pivot search never
licenses reading off homology from a nonzero boundary matrix.

The [ten-column witness](../research/proofs/ten-column-witness.md)
has an independent calculation with 147 grouped inputs at length ten.
Use `make check-threshold` for the ten cell polynomials or
`make check-threshold-lean` to generate and kernel-check all derivations.
The [cochain part](../formalization/lean) runs by itself without Python.
The [separate set-based audit](../research/reviews/witness-dcec81f)
runs with `make check-threshold-review` and parses the generated steps
without invoking Lean.

Run `make check-three-reviews` for the seven [referee checks](../research/reviews/three-row-ade4516).
The [integer replay](../research/reviews/three-row-ade4516/integer-replay.md) of SCOPE's two orders
also requires a C++17 compiler. Run `make check-three-prior` to
generate the integer boundaries from the grid and compare their
reductions to the two published binary digests.

Regenerate the data intentionally with

~~~sh
python3 experiments/scripts/transfer.py 40 > experiments/results/transfer.csv
python3 experiments/verification/deletion.py 17 > experiments/results/coefficients-17.csv
python3 experiments/verification/check_strip.py --write
python3 experiments/verification/check_morse.py > experiments/results/morse.txt
~~~

For the mathematical justification see the [sign test](../research/proofs/euler.md),
[strip reduction](../research/lemmas/strip-chains.md) and [independent
Morse computation](../research/lemmas/morse-check.md).

## Edge sweeps and the finite inputs for the bounds

~~~sh
python3 experiments/verification/check_support.py
python3 experiments/verification/check_edges.py --only 10
python3 experiments/verification/check_edges.py --through 22 > /tmp/grid-edge-ranks.csv
cmp experiments/results/edge-ranks.csv /tmp/grid-edge-ranks.csv
python3 experiments/verification/check_components.py --through 150 > /tmp/grid-component-ranks.csv
cmp experiments/results/component-ranks.csv /tmp/grid-component-ranks.csv
~~~

The small checker handles the 18 initial graphs of the [induction](../research/proofs/support.md)
and the eight terms of a [cut](../research/proofs/top-rank.md). It checks
the initial graphs with a separate greedy matching as well. The
[edge sweeps](../research/lemmas/edge-verification.md) use opposite orders.
The larger uncompressed calculation takes about a minute on a local arm64
machine. The [direct sum computation](../research/lemmas/component-compression.md)
reuses labelled summands and finishes through 150 in seconds on the same
machine. Both drivers write complete lengths incrementally to standard
output. Each run can simply be repeated. Change the temporary paths above
if in use. No generated data is required for any of the three checks.

## Series check

~~~sh
python3 experiments/verification/check_graded_series.py
~~~

This short check compares three calculations. One expands the rational
function, one iterates the direct sum rules and one uses the saved
integral table from edge attachments. Exact polynomial identities also
check the series elimination and its signed specialization. The
[proof for symbolic indices](../research/proofs/graded-series.md) has a
separate [geometric step](../research/proofs/homotopy-type.md).

## Checking the labelled chain maps

~~~sh
python3 experiments/verification/check_transitions.py --through 45
~~~

The [transition audit](../research/lemmas/transition-audit.md) constructs
an integral quotient isomorphism and checks every coefficient for each
specified input state. The extended check uses `--through 100`.

For an [unbounded parameter calculation](../research/proofs/uniform-columns.md),
run `make check-three-uniform`. It constructs the maps and homotopies
explicitly. The [independent check](../research/reviews/three-uniform) in
`make check-three-uniform-review` verifies the word arithmetic, the
models and the maps. See also `make check-three-revision` for a second
finite lifting computation and a different ten-column deletion tree.

## Returns and a torsion example

~~~sh
python3 experiments/verification/check_continuations.py
~~~

This test compares all 460 nonzero return counts through length 100
with the powers of $R/Q_0$. On the complete graph on seven vertices
it constructs the simplicial boundaries and verifies the order of a
specific cycle by integer elimination. See the [attachment theorem](../research/proofs/continuations.md)
for the argument that applies to all joining edges.

The standard-library checks can be run together with `make check`.
This short suite includes the map test through 12. A [separate audit](../research/reviews/manuscript-review.md)
includes an optional checker with SymPy 1.14.0 and Python 3.12 for
a second calculation of the maps, including reflected states.

## Four-row calculations

~~~sh
make check-four
python3 experiments/verification/check_four_row_table.py --through 13 > four-check.csv
cmp four-check.csv experiments/results/four-row-ranks.csv
~~~

The first command checks the local support, links, cycle pairings,
top ranks, bottom ranks in lengths one modulo three and block spheres.
The [independent rank transfers](../research/reviews/four-endpoints.md)
read weights from the Markdown proofs. See [the audit note](../research/reviews/four-checks.md)
for the underlying commands and the independent full-face checker
using Python 3.10+. The long table is optional. Choose a fresh output
name. A run under CPython 3.12.14 used about 790 MiB peak memory and
96 seconds. Each completed length is flushed immediately. A fresh run
with a smaller `--through` value suffices to check an initial segment.
The algorithm uses sparse unit cancellation. It fails if any terminal
differential survives, and checks the alternating sum against a signed
transfer that does not use the chain calculation.

### Two-ended cuts and sphere representatives

~~~sh
make check-four-pairs
make check-four-compare
make check-four-square
~~~

The first command checks 121 unimodular transitions, the signed
[rank table](results/four-row-pair-ranks.csv) through twenty,
the disc and cube hypotheses and the geometric pair widths.
The second compares all 10,585 integral pair results against
the [full-union quotient](../research/lemmas/union-seam.md).
Both write intermediate CSV files in `tmp/four`.
The third uses temporary pivot files and both chain maps of the
one-sided reduction. The full square computation took 85 seconds
and about 472 MiB in a CPython 3.12.14 run. The quick control is
`python3 experiments/verification/check_four_row_sq2.py --control-only`.
See [the geometric review](../research/reviews/four-geometry.md)
for the two additional standard-library checks using Python 3.10+.

### Four-row second highest groups

Run `make check-four-second` after the pair checks. Both verifiers use
the same basis data. The odd computation additionally closes a
331-state transfer and checks each of the 72 output columns for
periodicity. For the profile and cofactor cross-checks use

~~~sh
python3 research/reviews/four_even.py
python3 research/reviews/four_second.py
~~~

The latter includes the main odd verifier and a full-union matrix
comparison. It took about 43 seconds and 141 MiB in a CPython
3.12.14 run. See [the review](../research/reviews/four-second.md).

The same Make target checks [geometric returns](../research/proofs/four-row-returns.md)
and [the two-term estimate](../research/proofs/four-row-asymptotic.md).
The latter reconstructs both finite graphs, including the 265 states
entered after a loss. A [second implementation](../research/reviews/four_asymptotic.py)
uses SymPy to check the component determinants and the second coefficients.
Run it separately as described in [the audit](../research/reviews/four-asymptotic.md).

To check the [odd sphere proof](../research/proofs/four-row-odd-second-spheres.md)
run `make check-four-product`. This includes the twenty-column
basis certificate, the disc counts and the two orders of the fourteen
disjoint-label product tests. The main program took 69.5 seconds
and approximately 210 MiB with Python 3.9.6. Also see the
[extra binary tests and controls](../research/reviews/four-product.md).

### The extension through length 25

With Python 3.9+ and Clang or GCC, run `make check-four-extended`.
Use `make check-four-extended-compare` for both presentations of
all 25,816 pairs. The [driver](verification/check_four_row_extended.py)
builds both ends from the previous integral certificate and supplies
a [compiled checker](verification/four_row_batch.cpp) with the signed
basis data. Both commands verify [the table](results/four-row-extended.csv).
The [details](../research/proofs/four-row-extended.md) include resource
measurements and the effect of switching the order of one pair.

## Five covers for area-zero graph flows

Run `make check-grids`. The [script](verification/check_grid_area.py)
parses the covers from the [proof](../research/proofs/grid-area.md),
checks that each rim is a single eight-cycle, verifies the complementary
paths and computes the ranks 11 and 23 modulo three after reflection and
translation. It also tests the sign quotient on four vertices and sign
conventions for up to 17 triples. All these checks are optional. The
proof of the infinite family is by hand.

## Complete graphs on twelve and fourteen vertices

Run `make check-complete` with ordinary Python 3.9 or later. This also
runs the [small flow-space tests](verification/check_flow_spaces.py). The
[integer check](verification/check_k14_filling.py) takes roughly a second
on the development machine and uses about 104 MB. It expands the
[1,967 rows](results/k14-filling.csv) by six signed permutations,
then compares every coefficient of the boundary against $15\Gamma$ in
[the proof](../research/proofs/complete-fourteen.md).
The [prime-field check](verification/check_complete_ranks.py) recomputes
the [three ranks](results/complete-ranks.csv), working one character
at a time. See [the reduction](../research/lemmas/complete-ranks.md).

To reproduce the search independently of certificate verification,

~~~sh
mkdir -p tmp
python3 experiments/scripts/find_k14_filling.py > tmp/regen.csv
cmp tmp/regen.csv experiments/results/k14-filling.csv
~~~

On Python 3.12.14 this took about 32 seconds and 274 MB. It needs only
the standard library. No generated binary matrices are needed.

For a separate run using all the labelled matchings, a C++17 compiler
with the GCC or Clang bit-count intrinsics is sufficient.

~~~sh
mkdir -p tmp
c++ -std=c++17 -O3 -Wall -Wextra -pedantic experiments/verification/check_complete_direct.cpp -o tmp/direct
tmp/direct 12
tmp/direct 13
tmp/direct 14
~~~

The last run took about 32 seconds and 164 MB locally. Add `--mod2`
at the end of a command for the optional binary rank check.
The [audit](../research/reviews/complete-graphs.md) gives the matching
order, justification for the cancellations and expected outputs.

## Rectangle decision tree

Run `make check-grids` to test [the block proof](../research/proofs/rectangle-depth.md)
and the five area witnesses. The new
[graph test](verification/check_rectangle_depth.py) uses only the
Python standard library. For all 64 dimensions from $1\times1$ through
$8\times8$ it checks all 1,529 first-round answers and all 68,450
resulting terminal partitions. It also tests 500 seeded branches
with both dimensions between 9 and 43. On Python 3.9.6 and 3.12.14
these included 87 marked interfaces between mixed blocks.
Only the proof, independent of the test, addresses every input.

The same target runs the [periodic test](verification/check_periodic_depth.py)
for the two-factor theorem. Expect 31,961 small terminal cases and
800 samples of larger tori. The test enumerates only compatible
subsets of the first questions, including at one-cell strips.

## Layer certificates and their search

Use `make check-depth` with C++17 for the
[all-length link estimates](../research/proofs/strip-depth.md).
The [verifier](verification/check_depth.cpp) reads sixteen small
[text files](certificates) and uses the
[local layer bounds](verification/depth_layers.hpp). The table entry
for the ordinary layer is zero for path widths divisible by three
and one for all other layers tested. The full verification took
about a minute and 118 MB with Apple Clang 21 at `-O3` on arm64.

To regenerate the $2\times5$ example use a fresh checkpoint path.

~~~sh
mkdir -p tmp/depth
c++ -std=c++17 -O3 -Wall -Wextra -pedantic experiments/scripts/find_depth.cpp -o tmp/depth/find
tmp/depth/find 2x5 tmp/depth/2x5-progress.txt > tmp/depth/2x5-result.txt
cmp tmp/depth/2x5-result.txt experiments/certificates/depth-2x5.txt
~~~

The optional second argument names a checkpoint. Use a distinct name
for standard output. Each completed sweep writes to a temporary file
and renames it. Repeating the command after an interruption resumes
from the latest full sweep. Without a checkpoint the program starts
from scratch. Use `11` for the eleven-vertex path and `2x2x2` for the
cube. The search is single-threaded. The width-eleven path takes
several minutes, much longer than checking its final inequalities.

The [search](scripts/find_depth.cpp) starts with every entry at $-2m$.
It first raises the entries to satisfy the one-layer and fixed internal
edge bounds. In a sweep, use the previous suffix weights for all cuts
and raise the new weights to meet all current inequalities, using the
updated weights for smaller words of the same layer. Stop upon equality
of two tables. Any proposed table can be checked directly without the
search. The verifier shares the cut subroutine with the search.

A [second implementation](../research/reviews/check_layers.cpp)
builds the layer by coordinate strides, computes the leafless
bounds in edge-subset order, uses the last available leaf and combines
equivalent fixed subsets. It needs GCC or Clang bit intrinsics.

~~~sh
mkdir -p tmp/depth
c++ -std=c++17 -O3 -Wall -Wextra -pedantic research/reviews/check_layers.cpp -o tmp/depth/second
tmp/depth/second experiments/certificates/depth-*.txt
~~~

It checks the same sixteen tables in 7,820,884 grouped cases.
See the [review](../research/reviews/depth.md) for the reduction.

### Uniform four-row recurrence

Run `make check-four-uniform` with Python 3.9+ from the repository
root. The [first verifier](verification/check_four_row_uniform.py)
uses the integral pair bases to certify the double-ended splittings,
the 298-state bound and the three removals in each 61-column period.
The [second](verification/check_four_row_denominator.py) checks
the 192 short gaps, costs and small polynomial identities used to
determine exact pole orders. The [review script](../research/reviews/four_uniform_extra.py)
checks the periodic positions, overlap counts and leading coefficients
independently. [Measurements](../research/reviews/four-uniform.md)
use one CPU core. No large table from a previous computation is needed.

### Bottom transfers in four rows

Use `make check-four-lower`. The certificate for the open strip
uses 188 integral states. For the permutation seams the program checks
53 states with both ends marked, both maps in every change of bases,
and all 24 possible terminal permutations. For the topological statement
a further check uses the dual quotients and records a bound across
**all** states at each stage. The optional command
`python3 research/reviews/four_moore.py` checks the tables by constructing
the physical degrees explicitly. It uses SymPy 1.14.0 with Python 3.12.14
and needs assertions enabled. The primary checks use the standard library.

### Order nine on a four-row half twist

Run `make check-four-nine`. Python 3.9+ suffices for the full integral
proof. The additional modular cross-check uses C++17 and a different
pair of cuts. See [the proof and table](../research/proofs/four-row-nine.md).

### Planar examples

The [rotation systems](certificates/plane-graphs.json) are sufficient.
Run `python3 experiments/verification/check_planar.py` under Python
3.9+ for the face-poset calculation in two opposite orders. Run
`make check-planar` with GCC or Clang and C++17 to check a separate
vertex-by-vertex reduction as well. The programs check the graphs and
their sphere embeddings before computing homology. See [the proof](../research/proofs/planar-torsion.md).

### Cubic graphs

Use `make check-cubic` with the same software as for the planar check.
The [six words](../research/proofs/cubic-torsion.md) replace the need
for a graph collection. The integral edge sweep also works alone with
`python3 experiments/verification/check_cubic.py`. The complete run
took about one minute with Python 3.12 and Clang on the review machine.

### Pentagon transfer

Use `make check-pentagon`, Python 3.9+ with assertions enabled. The
first calculation checks the local retract and several examples.
The second checks the full splitting, using different port choices
and independent-set enumeration. The generator `pentagon.replace`
returns the graph order, edge list and suspension count relative
to the input independence complex.

### The first-degree annihilator

Run `make check-first`. The seven-vertex scan uses two orders and
two reductions over the integers. It generates the graphs itself,
checks the orbit sizes and tests the subgraph criterion. It takes
about two seconds in the standard library on the review machine.
The proof for arbitrary order and the other capacities is in
[the first-degree classification](../research/proofs/first-torsion.md).

The same target also runs a separate word calculation. It covers
all seven-vertex labelled graphs by their permutation orbits and
compares the resulting two-complexes with the torus, cube relation
and free cases. See [the proof](../research/proofs/first-homotopy.md).

## Geometry of the realizations

`make check-hosts` uses Python 3.9+ with assertions enabled.
[The piece and wall checks](verification/check_hamiltonian.py)
cover the interlacement graph, four spanning paths, the local
boundary configurations and the end identifications. An interval
scan tests small cuts on 50 capped cylinders and 180 spliced
graphs in the presence of a specified Hamilton cycle. The
[second script](verification/check_strip_hosts.py) applies integral
matching boundaries on all graphs on four labelled vertices with
one or two edges replaced, and checks the small bands and the
array tilings in dimensions two and three. The checks are
supplementary to the [written proofs](../research/proofs/simultaneous.md).

## Equality in the matching-number bound

`make check-lines` compares the exact-equality test and its basis
to full face matrices for 1,800 examples and checks three affine
planes. `make check-odd` runs [the certificate comparison](verification/check_odd.py)
for all 14,313 odd maximum matching choices across the seven-vertex
orbit representatives and 177 further tests on graphs of matching
number three, five or seven. It then runs the actual finite input
to the [integer exponent proof](../research/proofs/second-ten.md).
The ten-point test covers all simple graphs with a perfect matching
by a family with repetitions. Run `make check-first` separately
for the seven-point classifications.

## Uniform bounds for second homology

`make check-second` verifies the inputs at seven, nine and ten
vertices, on four-row bipartite boards and at capacity two.
The [proof](../research/proofs/second-torsion.md) explains how they
suffice at every capacity and graph order. The nine-point program
sends every undecided instance back to an independent Python Smith
calculation. `make check-second-full` additionally generates
1,840,565,839 cases in a [second verification](../research/proofs/second-five.md)
for matching number five. This separate calculation takes several
minutes. The theorem uses the shorter odd-matching argument.

## Three-dimensional boxes and periodic seams

`make check-tubes` builds three standalone C++17 checks. The
[clipped tube](verification/check_two_layer_cycle.cpp) covers every
length, all clip patterns and both permitted closings. The [eight-point](verification/check_closed.cpp)
and [ten-point](verification/check_c5_closed.cpp) checks close the
endpoint transfers by exact repetition with period three. The
ten-point check takes several minutes on one core. All three report
progress by mask or batch. They regenerate the tables in memory.
`make check-depth` includes the additional open prism table `2xC5`.
The [small maximal matching check](verification/check_saturation.py)
is part of `make check-grids`. It exhausts a family of finite graphs
and is supplementary to the proof for all dimensions.

## Minimal graphs and the first allowed torsion rank

`make check-cores` rebuilds the [obstruction table](certificates/second-cores.tsv)
in memory and compares every byte. It runs both graph extensions
with `--cores`. For details of the minimal flag, minor witnesses
and the test modulo nine see [the proof](../research/proofs/second-cores.md).
The second script compares the [rank formula](../research/proofs/odd-rank.md)
with full integer boundary calculations for 1,544 choices of a maximum
matching, including repeated edges, disjoint joins and connected graphs.

## Varying capacities

`make check-capacity` runs a standard-library Python check. It builds
7,317 individual Hall maps on 90 incidence graphs with minimum
capacity one, two or three. All earlier faces are tested in each
initial segment. Cases include full columns, deficient sets of
several rows, loops, repeated edges and unequal capacities. It
also compares the saturated-leaf decomposition with full boundary
ranks on 300 further inputs over each of two fields, and checks the
padding spheres through capacity five. These are supplementary
tests of [the general argument](../research/proofs/annihilator-lex.md).

The same target runs [an all-face calculation](verification/check_capacity_transition.py)
for each $K_n$ minus a matching, $4\le n\le7$, at capacity $n-3$.
It compares the reduced integral groups with Theorem 5.1 of the
[torsion manuscript](../paper/torsion). The largest complex has
1,052,793 faces including the empty face. It checks the sizes of
the proposed witnesses through capacity 4,999 separately.

## Quartic polyhedra

`make check-quartic` uses the standard library and the C++17 scanner
on the [four rotation systems](certificates/quartic-21.json). It
tests two ordering choices on all matching faces, three vertex orders
for insertion, all relevant vertex cuts, facial walks and the
distribution of connectivity on the positive entries in the
[census](results/planar-census.json). A local run with Python 3.12
took about 14 seconds and 372 MB peak resident memory. No generator
is needed for this check. The [reproduction guide](../research/proofs/planar-census.md#4-reproduction)
describes the full generator runs and checkpointing.

## Four rows with closing edges

The [manuscript](../paper/four) gives the detailed input list
in Section 21. For the checks specific to the closure results use
`make check-four-seams`. This covers the top retraction, partial
seams, first loss, closed ranks and Moore summands. It includes
1,040 integral odd windows, 159,120 target windows over all seams,
and both edge orders in the seven-column permutation test.
Run `make check-four-seams-review` for
[five independent scripts](../research/reviews/four-row-closures.md)
using Python 3.12 with assertions enabled. They share the raw
pair states and tables and compute the relevant ranks separately.

## Odd-primary calculations

Use `make check-complete check-boundary check-boundary-review`.
The [manuscript guide](../paper/complete) separates the independent
tableau and integral checks from the uniform arguments. The
[chessboard test](verification/check_chessboard.py) evaluates the
section with every possible spare column on the boards through five
rows and five columns. It also tests the partition formulas and
computes ranks by two exact methods for sample prime boundaries.

### Sign distribution

`python3 experiments/verification/check_sign_runs.py` checks the
[sign window proof](../research/proofs/sign-runs.md) with eight masks,
integer recurrences and rational complex disks. No numerical root finder
is needed. This command is included in `make check`.
