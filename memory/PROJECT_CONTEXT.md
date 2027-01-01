# Context for a new session

Ultimate aim: determine the topology of the ordinary matching complexes
of three-row open rectangular grids, with verifiable public evidence. The
initial target was [CSS, Conjecture 4.1](../docs/problem.md). Follow through
on what replaces it. The user wants rigorous English records, a Chinese
summary, and Chinese progress reports. No submission or outreach.

After checking git status and the remote, read the documents listed in
[AGENTS](../AGENTS.md). Use the [definitions](../docs/definitions.md) and
[literature review](../docs/literature_review.md). The distinction between all
matchings and only faces extendible to perfect matchings is essential.
No proof marked here has independent human review unless explicitly noted.

The [Lean classification](../research/proofs/grid-homology.md) now
starts from integer sums of oriented grid matchings. Use
`make check-three-tables-lean`. Keep the separate geometric proof of
the homotopy type, even when the question is only about the threshold.

Also credit [He](../docs/three-row-audit/wrs) for the integral examples
at $12k$ and the same eight-cycle construction and detection method.
Priority is unconfirmed for the all-length results.

The three-row manuscript is in [paper](../paper). Credit SCOPE for the
disproof and CSS for the preceding positive cases. The [comparison](../docs/three-row-audit/exterior.md)
distinguishes this from the homotopy classification and the formula
for Goyal, Shukla and Singh's Question 20. The current proof uses
a labelled model starting at four columns. The earlier argument
with three suspensions remains at `d8f3c69`. Extensions to wider
rectangles belong in this repository. Follow the historical questions
in [the rectangular comparison](../docs/rectangular-literature.md).
Keep the dimension of a face, the size of its matching, and the
shifted connectivity degree distinct.

Inclusion into the complete graph is useful for detecting classes in
the grid. Use [detection](../research/proofs/detection.md) and the
[sign coordinates](../research/proofs/grid-area.md). Distinguish the
rank of the map to graph flows, the rank under completion and the
rank of the source homology. The first two can give lower bounds on
the third. Keep track of the coefficient ring when doing this.

For complete graphs write $M_N=M(K_N)$ and
$\nu_N=\lceil(N-4)/3\rceil$. The bottom group is reduced homology
in that degree. On $N=14$ distinguish the two known field dimensions
from the [integral chain equality](../research/proofs/complete-fourteen.md).
Use signed orbits only with their stabilizers checked.

For arbitrary rectangles see [the decision tree](../research/proofs/rectangle-depth.md).
A positive answer to an edge question deletes both endpoints. A negative
answer deletes only that edge. Keep the distinction between a pure
vertex-decomposable skeleton and the full matching complex. The full
complex need not be pure.

Beyond the original strips the [pentagon theorem](../research/proofs/universality.md)
transfers arbitrary independence complexes after suspended degree
reduction. The result has an additional wedge summand. Each vertex
of a subcubic input costs eight vertices, each edge costs two and
the shift is $2n+m$. To recover the other summands use the
[three labels](../research/proofs/pentagon-splitting.md).
Preserve the distinction between the degree bound on a graph and
the degree capacity in a complex $M_d(G)$.

Several distinct realizations are useful. The
[universal strip](../research/proofs/simultaneous.md) has many
homotopy wedge summands in a *single* ordinary matching complex.
[Box links](../research/proofs/box-links.md) give an equivalence
of a simplicial link with a suspension, with no claim that the
class survives in the full complex. The
[line graph criterion](../research/proofs/line-graph-equality.md)
applies to an arbitrary subgraph of a line graph. The base matching
must still consist of geometrically disjoint hyperedges.

The [equivariant classification](../paper/symmetry) uses the first
six sections of the three-row paper. The three individual involutions
must be distinguished from their joint integral action.

For a guide to all ten research drafts, start at the [reading guide](../README.md#reading-guide).
The [Euler sign extension](../research/proofs/sign-runs.md) is a separate proof note.

The [odd-primary manuscript](../paper/complete) uses $t$ for
matching size and $t-1$ for homology degree. Keep $h=n-2t$ fixed
when shifting ordinary complete graphs, or $x=m-t$, $y=n-t$ on
boards. Distinguish the dimension mod $p$, the subgroup killed
by $p$, and the image of that subgroup in the quotient mod $p$.
The last counts cyclic factors of order exactly $p$.
The first two groups can involve different universal-coefficient
terms. The general support result on boards assumes $p\le x+y-1$.
