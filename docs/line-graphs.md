# Line graph connectivity and links of extremal hypergraphs

Literature check on 2026-12-31 UTC. Statements below refer to the
numbered preprint versions. Our results have no external peer review.

* Penny Haxell, Lothar Narins and Tibor Szabó,
  [Extremal Hypergraphs for Ryser's Conjecture I](https://arxiv.org/abs/1401.0169v3),
  posted 31 December 2013, version 3 on 20 June 2016.
  [Theorem 1.2 and Definition 1.3](https://arxiv.org/pdf/1401.0169v3#page=4)
  specify the lower bound attributed to Aharoni and Haxell and the
  multiset convention for a link. Theorem 1.4 is about deleting a
  **whole** part. Theorem 1.5 gives the bipartite graph equality case.
  [Theorem 3.3](https://arxiv.org/pdf/1401.0169v3#page=10)
  is a necessity statement even for a subgraph of the line graph.
* [Part II](https://arxiv.org/abs/1401.0171v3) concerns the structure
  of the extremal tripartite hypergraphs. The combined article is
  [Extremal hypergraphs for Ryser's Conjecture](https://doi.org/10.1016/j.jcta.2018.04.004),
  *J. Combin. Theory Ser. A* **158** (August 2018), 492–547.
  The standard truncated projective plane also appears in
  [Narins's thesis, Chapter 3](https://d-nb.info/1075190827/34#page=41).
  The link examples here start from its affine dual description.
* The union of stars in our proof is the star cluster of the matching.
  Its contractibility is [Barmak, Lemma 3.2](https://arxiv.org/pdf/1007.0418#page=5).
  The connectivity estimate is classical. The steps to inspect here
  are the *equality* classification, the signs of the replacements
  and the description of the cofaces after passing to components.

## Questions in the original order

The unnumbered questions in [Part I, §5, p. 24](https://arxiv.org/pdf/1401.0169v3#page=24)
are distinct.

1. [Graphs without bipartiteness](../research/proofs/line-graph-equality.md#3-the-graph-theorem).
   The four-cycle option must allow all internal edges.
2. [Uniformity greater than two](../research/proofs/line-graph-equality.md).
   Take $J=L(H)$ and any maximum matching. The formula applies to
   all uniform hypergraphs including the partite case.
3. [Both directions for links](../research/proofs/ryser-links.md).
   The matching plus a transversal is already a tight example in
   HNS. It fails to admit the proposed lift. For the other direction
   the punctured affine plane gives a strict inequality that persists
   after removing the divisibility obstacle.
4. [Odd matching number](../research/proofs/odd-certificate.md) concerns
   equality in the **rounded** bound. The certificate uses disjoint
   paths and squares and a matching avoiding the specified maximum
   matching as an edge set. Its proof requires the
   [signed presentation](../research/proofs/odd-presentation.md) and
   [integral splitting argument](../research/proofs/odd-structure.md).
   A square with diagonals may occur in a nonbipartite graph.

## Priority check

Searched the arXiv text index, general web results and OpenAlex for
the authors with CP-decomposition, line graph connectedness,
independence and matching complexes, tightness, odd matching number,
whole-part links, and Ryser-extremal hypergraphs. Also checked citation
records for [the article](https://openalex.org/W1929335507) and
[Part I](https://openalex.org/W1798191639). The returned counts were 20
and 7 respectively. These include overlapping records. The results
include work on cover bounds, stability and additional Ryser examples.
The review found no matching resolution of the first two questions
and no earlier proof of the two link implications failing together.
The indexing and full-text checks are incomplete. In particular, no
priority is claimed for the constructions as extremal hypergraphs or
for an implication that may be implicit in earlier examples.

## Supplementary checks

Run `make check-lines`. The script compares the component criterion
and its oriented cycles with independent elimination in the full
augmented simplicial chain complex over $\mathbb F_2$ and
$\mathbb F_5$. There are 1,800 deterministic samples, with $r=2,3,4$
and $p=1,2,3$. Some include repeated hyperedges or omitted adjacencies.
It also tests all covers of size $q-1$ and all deletion directions
of the plane construction for $q=3,4,5$, including the two exceptional
directions over $\mathbb F_4$. The general proofs do not depend on
these checks.
