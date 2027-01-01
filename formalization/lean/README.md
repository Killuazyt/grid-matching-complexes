# Checks for the three-row grid in Lean 4

## The integral groups at every length

**[FORMALIZED]** [GridTheorem.lean](GridTheorem.lean) proves
`GridPresentation.classification`. Its input is the definition of
[cycles and boundaries on matchings](GridPresentation.lean) with
[Manhattan adjacency](ColumnEdges.lean). It takes no recurrence,
table or initial case as a hypothesis. The [guide](../../research/proofs/grid-homology.md)
gives the precise statement, boundary sign and proof dependencies.
Run `make check-three-tables-lean` from the repository root with
Lean 4.37.1 and Python 3.9+. The last file imports [GridIntegral](GridIntegral.lean)
and [GridQuotient](GridQuotient.lean). The proof concerns chain
complexes. The homotopy equivalence with a wedge of spheres
requires the geometric proof in the manuscript.

A [separate reading](../../research/reviews/three-grid) derives
the equivalent result using coefficient functions, proves the
group laws and independently recomputes the first ten cases.
Use `make check-three-grid-review` for the finite programs and
`make check-three-grid-lean` for the full proof, supplemental
theorems and a second kernel pass.

## Two independent classes at ten

**[FORMALIZED]** [StripWitness.lean](StripWitness.lean) imports only
`Std`. The cochain argument is self-contained. From the repository
root use Lean 4.37.1 and run

~~~sh
lean -DwarningAsError=true formalization/lean/StripWitness.lean
~~~

An edge index selects one of 47 unordered pairs in a ten-column grid.
`ThreeStripTree.grid_spec` compares the list with the Manhattan test
on all unordered pairs. In the namespace `StripWitness`, a legal face
is a list of such indices with all endpoints distinct. A rule is any
integer-valued function on lists. Its coboundary uses alternating
deletions, a signed chain acts by evaluation and a product of chains
uses concatenation. See the [geometric proof and edge lists](../../research/proofs/ten-column-witness.md).

| Theorem | Checked statement |
|---|---|
| `join_closed` | Products of the indicated closed chains evaluate to zero on all coboundaries. |
| `valid_words`, `valid_upper`, `valid_lower` | Each chosen tuple of terms is a legal simplex of the required length, and containment of the marker forces its exact ordering. |
| `two_maximal` | The two markers are legal 11-edge faces, admit no extension and cover the last column. |
| `alternating_cocycles` | Both oriented duals change sign on adjacent interchanges and have zero coboundary on all legal lists. |
| `pairing_matrix` | The signed evaluations of the two products on the two duals form the identity matrix. |
| `independent` | If any rule has coboundary $a\phi_++b\phi_-$ on all legal lists of 11 edges, both integers are zero. |

For the last theorem, a primitive defined only on oriented ten-edge
matchings can be extended arbitrarily to other lists. The result
therefore applies to simplicial cohomology even though its quantifier
also allows nonalternating primitives. No rank calculation enters the
proof. As in the Euler file, the axioms printed belong to
`propext`, `Classical.choice` and `Quot.sound`.

### Optional small upper certificate

~~~sh
make check-threshold
make check-threshold-lean
~~~

The first uses only Python 3.9 or later. The second additionally
constructs a temporary Lean file containing the previous development
followed by the derivations of `ThreeStripTree.length_1` through
`ThreeStripTree.length_10`. To see all proof terms, pass
`--emit path/to/new.lean` to [the generator](../../experiments/verification/check_threshold.py)
using a new file outside the source tree. Its declared targets
are the ten fixed lists of coefficients in the script. Lean checks
the masks and the value at each internal node by the constructors
of `Cells` and definitional equality, including the final grid masks.
The `Cells.valid_mask` theorem certifies that every derivation
uses only the 47 grid bits. All numerical decisions use kernel reduction. No Python-produced
answer is an axiom. An alternative program can supply different
proof terms for these same statements.

The formal conclusion is derivability using the three stated rules.
The [CW argument](../../research/proofs/ten-column-witness.md#a-small-upper-calculation)
explains why a derivation gives the specified cell counts up to
homotopy. This interpretation, the geometric splitting and the
classification for arbitrary length have ordinary written proofs.

## Signed matching count and the obstruction at seventeen

**[FORMALIZED]** [GridEuler.lean](GridEuler.lean) uses only Lean 4.37.1
and its standard library. Run the following from the repository root
with a matching toolchain on the path or with elan installed.

~~~sh
cd formalization/lean
lean --version
lean -DwarningAsError=true GridEuler.lean
~~~

The file was checked with the official arm64 macOS Lean 4.37.1 release,
commit `6be762c4573d467cf3159beda61a8e74cc269a36`. There are no Mathlib
or Python dependencies. The last lines print the axioms of the main
statements. The union is `propext`, `Classical.choice`, and `Quot.sound`.
No unproved lemma or native numerical oracle enters the computation.

### Formal statements about the signed count

A word of length $n$ chooses five bits at each column. Three bits specify
the edges leaving to the right, the other two the upper and lower verticals.
An incoming mask starts empty. At each row the predicate `fits` sums the
incoming, outgoing and incident vertical bits and requires a sum at most
one. A terminal incoming mask must be empty. This enforces the open
boundary and excludes the fictitious edges beyond the last column.

Every ordinary grid edge has exactly one location in these records.
The word of a matching turns on those bits and no others. Conversely a
legal word has no selected edges past the boundary, and the three degree
tests in each column imply pairwise disjointness. This describes the
identification of the bit representation with the Cartesian grid. The
formal development uses that representation as its definition of a
matching. It includes the all-zero word and counts an edge only at its
owner.

| Theorem | Statement |
|---|---|
| `words_spec` and `words_nodup` | The unfiltered enumeration contains every word of the required length exactly once. |
| `matchings_spec` and `matchings_nodup` | Filtering keeps precisely the legal words, with no duplicates. |
| `normalized` | The normalized sum of the signs equals $-(-1)^n$ times the reduced Euler characteristic computed by faces. |
| `recurrence` | Splitting at the first column yields an eight-mask transfer. |
| `compress` and `six_state` | The eight coordinates of the suffix computation are obtained from six integers. |
| `signed_euler` | For all lengths, the first entry of the six-state vector gives $-(-1)^n\widetilde\chi(M_n)$. |
| `length_seventeen` | The reduced Euler characteristic at 17 is $-320$. |
| `sign_contradiction` | No natural number of summands can equal that integer. |
| `first_sign_obstruction` | The normalized sum is strictly positive for all $n<17$, including the auxiliary $n=0$. |

The [written proof](../../research/proofs/euler.md) sweeps from the left.
The Lean induction sums over a suffix parameterized by the incoming
mask. The function `readBack` therefore changes signs on odd masks.
The lemma `compress` proves the change of coordinates for an arbitrary
six-vector by checking all eight masks and doing integer arithmetic.
The final evaluations use `decide +kernel` on the six-vector, avoiding
any need to materialize the list of $32^{17}$ unfiltered words.

### Scope of the signed-count check

Lean checks the face-count definition in this grid encoding. The facts
that reduced Euler characteristic is invariant under homotopy and that a
wedge of $r$ even-dimensional spheres has reduced Euler characteristic
$r$ are applied in the written proof. This signed-count argument alone does not identify individual
homology groups. The integral classification above uses a different
grid encoding.

## Finite bound for matrix verification

**[FORMALIZED]** [MarkedGap.lean](MarkedGap.lean) proves the
[finite reduction](../../research/proofs/finite-columns.md) for the
unbounded matrix identities. Run `make check-three-cutoff-lean`.

* `table_local` proves that a table of marked patterns is invariant
  when an interval avoiding the marks is increased by the period.
* `product_linear` and `block_product` prove that products of two local
  arrays, summed over intermediate cell types and positions, have
  vanishing second difference on intervals of length at least four.
* `cutoff` proves that such a residual vanishes in all sizes once
  checked through $11+6d$. The two corollaries cover the size and
  residue conditions in the application.

All results use the ordinary kernel with the same three standard
axioms as above. The file does not execute the finite matrix checks.
Those checks, the identification of the five models and the
topological realization have separate arguments.

## Rank arithmetic, return counts and a signed identity

**[FORMALIZED]** From the repository root run

~~~sh
make check-three-ranks-lean
~~~

This builds the dependencies in a temporary directory. See the
[mathematical guide](../../research/proofs/normalized-ranks.md) for
the translation to the paper.

| File | Formal statement |
|---|---|
| [ThreeRanks.lean](ThreeRanks.lean) | The shifts and terminal numbers of Proposition 4.1 give the unique solutions of the two coefficient equations for the rank series and the return series. The full support, both leading terms, the counts at ten and the dimension estimates of the older suspension proof are checked. |
| [ThreeEulerCheck.lean](ThreeEulerCheck.lean) | At all lengths, the alternating sum of the first solution agrees with the signed enumeration of actual matching words from `GridEuler.lean`. |

The second comparison works directly from the two recurrences.
The integral classification above adds the column reductions and
identifies each group. The files do not formalize the
homotopy equivalences. All printed dependencies are among
`propext`, `Classical.choice` and `Quot.sound`.

## All column tables

**[FORMALIZED]** [ColumnConclusion.lean](ColumnConclusion.lean)
combines the fifteen matrix proofs with fifteen proofs that the cells
and signed boundaries agree with [the separate model](ColumnModels.lean).
The [mathematical guide](../../research/proofs/column-certificate.md)
lists the exact conclusions and the remaining mathematical steps.
[ColumnComplete.lean](ColumnComplete.lean) then assembles `full_columns`
and `full_grading`, the retractions of the whole column on integer chains
at each sublevel with checks of degrees. These include the two cone
extensions and the change of basis between their coordinates and those
of the fourth table object. With [four more modules](../../research/proofs/terminal-homology.md)
it checks `input_complex` and `terminal_homology`. These give the
square-zero differential and an additive bijection on the quotient by
boundaries in every degree for each input state.
The [four-column calculation](../../research/proofs/column-windows.md)
adds the algebraic hypotheses of the new direct geometric proof,
including `full_windows` and `start_filling`. The earlier Freudenthal
estimates remain separate. See the [independent audit](../../research/reviews/three-windows/report.md)
for the exact scope and limits. The [next-input proof](../../research/proofs/column-iteration.md)
adds `next_inputs`, `move_column` and `state_sum`. It checks the
identification with the next X blocks, both signs and the actual
quotient by boundaries for every terminal list. The additional
[finite audit](../../research/reviews/three-bridge) uses an export
from the compiled Lean definitions.
Run from the repository root with Lean 4.37.1 and Python 3.9 or later.

~~~sh
make check-three-tables-data
make check-three-tables-review
make check-three-terminal-review
make check-three-windows-review
make check-three-bridge-review
make check-three-tables-lean
~~~

The data check recreates [the numerical input](ThreeColumnData.lean)
and compares its bytes. The reader's check is a separate integer replay.
The Lean check uses the committed input directly. It checks each
case by `decide +kernel` in a fresh directory, with one worker and
asynchronous elaboration disabled. Allow tens of minutes. The
[runner](../../experiments/verification/three_cutoff/replay_lean.py)
generates the `logs.*` and `sites.*` imports of `ColumnConclusion`.
For quicker checks or to inspect the proof texts use

~~~sh
p=experiments/verification/three_cutoff/replay_lean.py
python3 -B "$p" --models-only
python3 -B "$p" --case SingleC0 --case C1
python3 -B "$p" --emit new-directory
~~~

The first two commands are partial replays. The last writes all sources
to a new directory without checking them. In that directory set
`LEAN_PATH` to its absolute path and compile the modules in the
runner's order to repeat the full proof manually, keeping the
`.olean` files beside their sources. The replay needs no Mathlib
installation and does not use the other Python checks.
