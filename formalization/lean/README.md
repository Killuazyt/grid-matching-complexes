# A kernel check of the signed matching count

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

## What is formalized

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

## Scope

Lean checks the face-count definition in this grid encoding. The facts
that reduced Euler characteristic is invariant under homotopy and that a
wedge of $r$ even-dimensional spheres has reduced Euler characteristic
$r$ are applied in the written proof. The topological arguments for the
full homotopy type, the first occurrence at 10 and the integral chain
reductions remain separate mathematical proofs.
