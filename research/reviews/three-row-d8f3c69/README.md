# Fresh assessment of the 23-page paper

**1 January 2027 UTC.** Two independent AI readers used the [frozen
paper at d8f3c69](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper).
They worked separately from the manuscript, with no previous reports,
project software, formal proofs or outside search. Both found that
the written proof suffices for the full classification and the
attachment theorem. One sentence about the auxiliary CW count needs
clarification below. This is internal scrutiny. The readers can
share blind spots and there has been no independent human review.

- The [algebra report](algebra/report.md) derives the signs, bases,
  residue cases and identifications for the three unbounded families.
  It gives an alternative derivation of the series by stopping after
  the last return.
- The [topology report](topology/report.md) checks the geometric
  witness, transitions, labelled realization, suspensions and
  attachment one step at a time. It includes a hand proof of the
  torsion example using integral cycles and an explicit cocycle
  modulo three.
- Both recovered the [direct lower bound after attachments](../../proofs/ten-column-witness.md)
  using words ending in a ten-column block. The direct count agrees
  with the full highest return count at multiples of ten.

The reports retain the referees' reasoning. The topology report has
minor formatting and grammatical edits. Its embedded program is
also available separately. The [hashes](SHA256SUMS) refer to the
actual inputs to both readers, including the PDF.

## What determines the result at ten?

Both independent deletion computations found CW models through
ten columns from the edge sets. Each gives one basepoint plus
$273z^{10}+2z^{11}$ at ten, with $z^k$ denoting cells of dimension
$k-1$. Neither uses an external pivot table.

| Program | Strategy | Distinct edge sets including terminal cases |
|---|---|---:|
| [Algebra reader](algebra/deletion.py) | Isolate a first or last edge by removing its neighbours in all orders. Keep a whole candidate of least total size. | 11,288 |
| [Topology reader](topology/deletion.py) | Remove a high-degree neighbour of a low-degree edge, with four explicit exceptions. | 351 |

The two cycles of [Proposition 2.2](https://github.com/Killuazyt/grid-matching-complexes/blob/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper/witness.tex)
pair diagonally with the marked facets. Consequently the kernel
of the cellular boundary out of the two top cells has rank two.
A homomorphism from a rank-two free group to a free group with
this kernel rank vanishes. The nine-skeleton is a wedge of
nine-spheres, so Hurewicz turns the two zero degree vectors into
nullhomotopies. This argument does not require the labelled
realization theorem. The rank-two witness on its own already
answers Conjecture 4.1.

## Clarification on §8.3, lines 135–140 of verification.tex

Transport the link inclusion to the two CW models by homotopy
equivalences and take a cellular approximation. For a nonempty
link the image of the chosen link vertex need not lie in the
component of the deletion basepoint. The arc from that image to
the cone apex is a contractible subcomplex and can be collapsed.
The resulting cell count works for every component in which that
image occurs. One has to retain the transported homotopy class.

For example, take the graph with edges $ab,ac,ad,be$ and delete
$be$. The deletion complex consists of three points. The link is
the two points $ac,ad$. In the original mapping cone they are
connected through the apex, leaving $ab$ isolated. Mapping both
to one point instead gives a circle at that point along with
two isolated points. The cell counts are the same. The homotopy
types differ. This example from the topology reader explains the
wording change. The main proof never uses the finite cell calculation.

## Reproduction

From the root of a clone with the reviewed commit, Python 3.9 or
higher and assertions enabled, run

~~~sh
make check-three-paper-review
~~~

The [coordinator's program](verify.py) runs the three reviewer
programs, checks the embedded source, the four exceptional edge sets
and choices, both length tables and the cochain on all 105 oriented
edge representatives and all 105 triangles of the complete-graph
example. The [output](verified.txt) matched on Python 3.9.6 and
3.12.14. To verify the reader inputs using a temporary directory and
Git, tar and shasum, run

~~~sh
d=$(mktemp -d)
git archive d8f3c691700a150c89e9e93c5b793abe48cbf57b \
  paper output/pdf/three-row-matching-complexes.pdf | tar -x -C "$d"
cp research/reviews/three-row-d8f3c69/SHA256SUMS "$d"
(cd "$d" && shasum -a 256 -c SHA256SUMS)
~~~

The [earlier rounds](../three-row-ade4516) and the [22-page revision reviews](../three-row-736c636)
refer to different drafts. [The source review](../../../docs/three-row-audit)
separately documents SCOPE's earlier disproof and the limits of
the search for an earlier classification.

### Separate replay of §8

We extracted seven Python and five Make command lines from the PDF.
All twelve succeeded against a fresh export of [the named revision](https://github.com/Killuazyt/grid-matching-complexes/tree/6a23b28da8c96416367d07d9f34164cbbf156956).
The two CSV streams were identical to the saved tables, with 45 and
1,216 lines including their headers. The additional command
`python3 experiments/verification/check_continuations.py` confirmed
460 nonzero multiplicities through length 100 and the integral
complete-graph example.

The longest command took about 22 minutes with a single Lean worker.
The kernel reported `propext`, `Classical.choice` and `Quot.sound`
for each of `all_equations`, `all_models`, `all_sublevels`,
`full_columns` and `full_grading`. This separately verifies the
[stated algebra](../../proofs/column-certificate.md). Neither the
topological realization nor the desuspensions are Lean conclusions.
