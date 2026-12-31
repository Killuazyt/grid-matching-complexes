# What changes if the October calculation retains signs?

**[PROVED, computer-assisted]** Consider the same two greedy matchings as
[SCOPE-20261018-c4be8d96c6fd](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md).
The record refutes CSS Conjecture 4.1 at ten columns over $\mathbb F_2$.
Its [limitations](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L40-L41)
leave integral homology and homotopy open. Here we compute the two
**integer** Morse differentials from the graph, keeping the orders fixed.
This was done after identifying and [replaying the prior work](../../../docs/three-row-literature.md).
It is an additional finite verification. The all-length proof uses
neither toggle order.

The outcome in reduced dimensions 9 and 10 is $\mathbb Z^{273}$ and
$\mathbb Z^2$, with zero in every other dimension. Both mod-two
matrices agree exactly with the earlier certificates.

## Why compute separately?

Even knowledge of the two critical dimensions does not recover integral
groups from a matrix modulo two. For example, the wedge of 271 nine-spheres
and two mapping cones of the degree-two self-map of $S^9$ has the same
mod-two dimensions $273,2$. Integrally it has two $\mathbb Z/2$ factors
in degree nine and zero homology in degree ten. A cone of a degree-three
map can hide odd torsion from the same test. The two [geometric cycles
of referee C](refutation/report.md) rule out a loss of free rank at ten.
Computing the integral images also addresses odd torsion.

## Reproduce from the graph

From the repository root run

~~~sh
make check-three-prior
~~~

The [C++17 construction](../../../experiments/verification/check_three_prior.cpp)
needs only standard headers. The [Python 3.9+ check](../../../experiments/verification/check_three_prior.py)
uses integer arithmetic. No input matrix is required. To see the individual
signed coefficients after the build, run `tmp/three/prior descending`
or `tmp/three/prior ascending`. The first line gives the face count.
The next line lists target masks. Each subsequent line gives a source mask
and its nonzero coefficients indexed from zero in this target list.

The graph has vertex $10r+c$ at row $r=0,1,2$ and column $c=0,\ldots,9$.
Scan vertices in increasing order and list a downward edge, then a
rightward edge, whenever present. This gives the original 47 indices
from 0 to 46. A face has a one at bit $i$ for each included edge $i$.
A simplex is oriented by **increasing original indices** in both runs.
This includes the augmentation to the empty face.

## Reconstructing the exact toggle order

At a step, pair every still available pair of faces differing only by
the chosen edge. Use increasing, then independently decreasing index order.
Let $A$ be the family of suffixes occurring with the current edge absent
and $B$ those occurring with it present, among faces with a fixed prefix.
Mark both copies of $A\cap B$ with the index of the edge. Recurse on
$A\setminus B$ and $B\setminus A$ separately. Every later toggle preserves
the prefix and the current bit, proving by induction that this implements
the greedy rule exactly.

We store the families as binary decision diagrams sharing equal suffixes.
For generation only the occupied vertices incident to later edges must be
remembered. Each nonempty node has two branches, even for identical
children. All paths to a nonzero leaf have the prescribed length. Thus
the pair of child identifiers determines the node's depth and its
family. Difference, intersection and disjoint union recurse on corresponding
branches. Reading a complete face down the final diagram recovers either
its matching index or its critical status. Summing the two branch counts at
each node counts the empty matching once and gives 47,177,097 faces.
The code visits all critical leaves and stops on any unexpected dimension.

## Signs and the quotient

The toggle pairing is acyclic. Otherwise take the first processed
index used by any upward step of a closed alternating path. Its later
deletion on that path would be a downward step between two faces still
available when this index was processed, so that step would have been
paired upward.

For every matched pair $(F,U)$ with $F$ lower, replace the basis vector
$F$ by $\partial U$. Together with the upper and critical faces this is an
integral basis. In each dimension the coefficients on the matched lower
faces form a triangular matrix with diagonal entries $\pm1$ after sorting
the pairs by the acyclic path order. The span of all $U,\partial U$ is
therefore a contractible subcomplex with free quotient on the critical
faces. This proves that passing to this quotient preserves reduced
integral homology.

Write $p$ for the quotient and $\epsilon(U,F)$ for the incidence sign.
A critical face maps to its basis vector, and an upper partner maps to
zero. For a lower partner the exact relation is

$$
 p(F)=-\epsilon(U,F)
      \sum_{F'\lessdot U,\ F'\ne F} \epsilon(U,F')\,p(F').
$$

The recursion terminates by acyclicity. If $F=U\setminus\{i\}$ the sign
is $(-1)^q$, with $q$ the number of members of $U$ smaller than $i$.
Applying $p$ to the boundary of each critical 10-simplex gives the
entire residual differential. The program checks signed additions for
overflow and rejects recursive revisits to unfinished faces.

## Matrix certificates

For comparison with the earlier files, use **one row for each source**
and one column for each target. Both lists are sorted by increasing
integer mask.

| Edge order | Sources | Targets | Coefficients $+1,-1,+2,-2$ | Unit eliminations | Residual |
|---|---:|---:|---|---:|---|
| Increasing | 122 | 393 | 861, 854, 20, 8 | 120 | zero |
| Decreasing | 30 | 301 | 187, 167, 1, 2 | 28 | zero |

The second matrix has an especially small rank certificate. **Use
one-based indices here.** Rows 4 and 19 are zero, with source masks
2347275716642 and 9930033877129. Retain the other 28 rows in their
original order. Take the following columns in the indicated order.

~~~text
64 89 91 111 83 82 84 92 85 95 96 97 98 103
116 124 125 139 140 152 153 154 160 164 256 257 288 262
~~~

The subdeterminant is $-1$, checked by fraction-free elimination.
It gives a direct integral splitting of the image. Together with the
zero rows this proves that all 28 nonzero Smith divisors are one.
This argument needs no choice of Smith reduction algorithm.

The increasing and decreasing signed matrices have SHA-256 digests

~~~text
5fe85ca9a46a76034fbbb1c9887026eb830c8532c51cfc4070671fb5f73ebc46
05921029c0c5f473bb5509863e3ed2674d7eb20dbce1cdf5d6a754baa63f0f60
~~~

Each row of this serialization is its decimal source mask followed by
every decimal coefficient, including zeros, separated by single spaces
and ending in LF. The [binary digests](../../../docs/three-row-literature.md)
use the earlier format with a mask, a space and a contiguous bit string.
A separate implementation by a literature reviewer, using sorted face
lists and integer projection, reproduced the second full integer digest
and found the displayed minor. These digests identify the outputs.
The proof of the integer ranks is the verified elimination.

## Homotopy consequence

One may undo the pair containing the empty face, leaving one base vertex
in addition to the critical simplices. No cycle can be created since
this vertex is then a sink in the ordinary directed face poset. By the
discrete Morse CW theorem there is a CW model with one vertex and
cells in dimensions 9 and 10 only. Alternatively, use the following
argument, which avoids identifying any topological Morse boundary
with the algebraic differential above.

The complex $X=M_{10}$ is simply connected by the elementary matching
estimate in the manuscript or [CSS Theorem 1.3](https://arxiv.org/pdf/2609.27366v1#page=2).
It is 8-connected by Hurewicz. Realize a basis of $H_9(X)$ by a map
$W=\bigvee^{273}S^9\to X$. Replace the map by a mapping-cylinder
inclusion. It induces an isomorphism through $\pi_9$, so the pair
$(X,W)$ is 9-connected. In degree ten relative Hurewicz identifies
$\pi_{10}(X,W)$ with $H_{10}(X,W)\cong H_{10}(X)$.
The homotopy exact sequence gives a surjection
$\pi_{10}(X)\to\pi_{10}(X,W)$ since $\pi_9(W)\to\pi_9(X)$ is injective.
Lift a basis and add the two sphere maps to $W$. The resulting
homology equivalence between simply connected CW complexes proves

$$
 M_{10}\simeq \bigvee^{273} S^9\vee S^{10}\vee S^{10}.
$$

This finite argument cannot establish an all-length classification.
In larger ranges homology in several degrees can coexist with
nontrivial attaching maps. The separate realization argument in the
[manuscript](../../../paper/geometry.tex) addresses those maps.
