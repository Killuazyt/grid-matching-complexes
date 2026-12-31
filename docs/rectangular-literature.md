# Ordinary matching complexes of rectangular grids

**Literature check on 31 December 2026 (UTC).** Write
$X_{m,n}=M(P_m\square P_n)$ for the simplicial complex of all matchings.
The two arguments can be exchanged. The grid has $mn$ vertices, includes
only horizontal and vertical unit edges, and has open boundaries. We allow
a point as an empty wedge. The edge-free $1\times1$ graph has only the
empty matching, with the usual augmented convention $S^{-1}$.

## What the historical question asks

Goyal, Shukla and Singh (GSS) asked about wedge decompositions with
unrestricted sphere dimensions for all rectangles. The references are
[Conjecture 21 in the journal, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)
and [Conjecture 1 in arXiv v1, p. 21](https://arxiv.org/pdf/2106.09915v1#page=21).
The [journal records a retraction](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16)
and [arXiv v2 records withdrawal](https://arxiv.org/abs/2106.09915v2).
The numbered conjecture documents the history of a mathematical question.
The affected proof cannot be used to settle it.

Two subsequent sources describe the ordinary Cartesian case. The paragraph
before [Gupta et al., Question 6.3, p. 30, 23 April 2026](https://arxiv.org/pdf/2403.15298v2#page=30)
identifies the missing homotopy types at width three and above. The
[Chauhan–Sharma–Shukla abstract, 23 September 2026](https://arxiv.org/abs/2609.27366v1)
also lists widths one and two as the previously classified families.
Their [Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22) further
prescribes one dimension in width three. Nonzero groups in different
degrees refute this further prescription while remaining compatible with
the historical question.

**Result of this check.** I found no general proof or counterexample for
the ordinary rectangular question and no independent all-length homotopy
classification for a fixed width $m\ge4$ in the sources checked. These
are search findings. External literature and this project's width-three
argument should be reported separately.

## Available results by width

Let $N=mn$. The source for the general bounds below is Jakob Jonsson,
[*Matching complexes on grids*, 9 May 2005, pp. 2–5](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf).
This five-page supplement to his thesis was checked against the archived
PDF. The original KTH URL was unavailable.

- **Width one.** $X_{1,n}=\operatorname{Ind}(P_{n-1})$ for $n\ge2$.
  The complex is contractible for $n\equiv2\pmod3$ and otherwise a sphere
  of dimension $\lceil(n-4)/3\rceil$. See Jonsson, Proposition 1.3,
  which attributes the path calculation to
  [Kozlov, 1999, Proposition 4.6](https://doi.org/10.1006/jcta.1999.2984).
- **Width two.** [Matsushita, Theorem 1.2 and Proposition 1.4, pp. 2–3](https://arxiv.org/pdf/1812.11000v2#page=2)
  gives $X_{2,1},\ldots,X_{2,4}$ up to homotopy as a point, $S^0$,
  $S^1\vee S^1$, $S^2$. For $n\ge5$ the recursion is
  $X_{2,n}\simeq\bigvee^2\Sigma^2X_{2,n-3}\vee\Sigma^3X_{2,n-4}$.
  Only the parameter value $2$ of his family $\Delta_n^m$ represents
  this line graph.
- **Width three.** Jonsson's results below already locate the bottom
  reduced homology degree at $n-1$. [Chauhan, Sharma and Shukla, Theorems
  1.2–1.3](https://arxiv.org/pdf/2609.27366v1#page=2) prove additional
  vanishing in the dimension of the complex and treat simple connectivity.
  Their integral table extends through length nine. The numerical and
  homotopy assertions in the retracted GSS paper require independent proof.

For the remaining widths, Jonsson's Lemma 2.3 gives nonvanishing reduced
homology in dimension $\lceil(N-4)/3\rceil$ for $N\equiv0,1\pmod3$.
If $3\mid N$, Theorem 2.4 gives vertex decomposability of the
$(N/3-1)$-skeleton. Corollary 2.5 gives homotopical depth and shifted
connectivity degree $N/3-1$. In that case $N/3-1$ is the first nonzero
reduced homology degree. Substituting the widths gives the following table.

| Width | Lengths with exact first degree $mn/3-1$ from Jonsson | Further lengths with a specific nonzero group from Lemma 2.3 |
|---|---|---|
| $4$ | $n\equiv0\pmod3$ | $n\equiv1\pmod3$, degree $(4n-4)/3$ |
| $5$ | $n\equiv0\pmod3$ | $n\equiv2\pmod3$, degree $(5n-4)/3$ |
| $6$ | Every $n$, degree $2n-1$ | Already covered for all lengths |
| Any $m\equiv0\pmod3$ | Every $n$ | Already covered for all lengths |
| Any $m\equiv1\pmod3$ | $n\equiv0\pmod3$ | $n\equiv1\pmod3$, degree $(mn-4)/3$ |
| Any $m\equiv2\pmod3$ | $n\equiv0\pmod3$ | $n\equiv2\pmod3$, degree $(mn-4)/3$ |

For $N\equiv2\pmod3$ the two general statements just cited do not give a
first nonzero degree. In all residues the narrower-width theorems still
apply after transposition when possible. Jonsson's Conjecture 2.6 concerns
homotopical depth $\lceil(N-4)/3\rceil$ for general grids. Proposition 2.7
settles this depth formula for rectangles with a side of length at most two.
Theorem 2.2 gives rational generating functions for the face polynomial
and reduced Euler characteristic at every fixed width. These results
alone do not specify all Betti numbers or the attaching maps.

## Distinctions that affect the search

- **Independent vertices.** [Matsushita and Wakatsuki on widths four and five,
  Theorems 1.1–1.2](https://arxiv.org/pdf/2203.16391v2#page=2) and
  [on width six, Theorem 1.1](https://arxiv.org/pdf/2207.10363v2#page=2)
  calculate $\operatorname{Ind}(P_m\square P_n)$. Here the required graph
  for the independence complex is $L(P_m\square P_n)$, with vertices
  corresponding to the $2mn-m-n$ grid edges.
- **Categorical products.** [Gupta, Sarkar, Sawant and Shukla, Definitions
  1.1–1.2 and Theorem 1.3](https://arxiv.org/pdf/2403.15298v2#page=1)
  treat $P_n\times P_m$ with both coordinates changing on every edge.
  Their results for $m=3,4,5$ and [Conjecture 6.2 for larger widths](https://arxiv.org/pdf/2403.15298v2#page=30)
  concern this product.
- **Perfect matching complexes.** [Chandrakar and Singh, Conjecture 6.1](https://arxiv.org/pdf/2407.05809v2#page=17)
  ask about the simplicial complex generated by the perfect matchings.
  [Chandrakar et al., Theorem 1.1](https://arxiv.org/pdf/2611.18058v1#page=2)
  settle its three-by-even case. In a
  [cubical matching complex](https://arxiv.org/pdf/1904.03881v1#page=1)
  the perfect matchings themselves are vertices.
- **Planarity.** [Bayer, Jelić Milutinović and Vega, Theorem 2](https://arxiv.org/pdf/2411.04601v2#page=2)
  treat outerplanar graphs. Every grid with both sides at least three
  contains a subdivision of $K_{2,3}$ in its $3\times3$ corner. The same
  authors' [Conjecture 11](https://arxiv.org/pdf/2411.04601v2#page=7)
  covers planar graphs in general. [Xu's deposited manuscript, Theorem 1.1](https://doi.org/10.5281/zenodo.23437631)
  presents a pentagonal bipyramid whose matching complex collapses to a
  torus. That graph has triangles, excluding any identification with a
  rectangular grid. The [polygonal line tilings](https://arxiv.org/abs/2211.12559v2)
  studied separately consist of chains of polygons, with no triple
  intersections.

## Search scope

The [arXiv title query restricted to math.CO and math.AT](https://export.arxiv.org/api/query?search_query=ti%3A%22matching%20complex%22%20AND%20%28cat%3Amath.CO%20OR%20cat%3Amath.AT%29&max_results=180)
returned 30 entries. [Adding a grid condition in metadata](https://export.arxiv.org/api/query?search_query=all%3A%22grid%22%20AND%20all%3A%22matching%20complex%22%20AND%20%28cat%3Amath.CO%20OR%20cat%3Amath.AT%29&max_results=180)
gave six. The [zbMATH plural title query](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22matching+complexes%22&results_per_page=100)
and [a broader grid and matching title query](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22matching%22+%26+ti%3A%22grid%22&results_per_page=100)
returned 30 and 31 records respectively. Additional web, repository and
citation checks covered explicit widths four through six, general
rectangles, both orders of the path factors, line graphs, ladders, depth,
connectivity, vertex decomposability, the old conjecture number, and the
names of the authors. Some narrower API queries failed. No statement
above relies on their failure as evidence.

## Depth follow-up on 31 December 2026

The [block proof](../research/proofs/rectangle-depth.md) and the
[nonvanishing argument](../research/proofs/detection.md) now give
Conjecture 2.6 for all rectangles. The first proves the stronger
vertex-decomposability assertion in the target dimension.

We reread Jonsson's Theorem 1.1, the construction in Theorem 2.4 and
the exact statement on page four. Additional searches for the numbered
conjecture, depth, connectivity and vertex-decomposable skeletons found
no prior all-rectangle proof in the material reviewed. The OpenAlex
citing-record lists for [Matsushita](https://api.openalex.org/works?filter=cites:W2999045420),
[the retracted article](https://api.openalex.org/works?filter=cites:W3213418917)
and [Chauhan, Sharma and Shukla](https://api.openalex.org/works?filter=cites:W7214244171)
contained 16, 3 and 1 records, respectively. The most recent citing work
on the last list treats [perfect matchings](https://arxiv.org/abs/2611.18058).
The [OpenAlex title search](https://api.openalex.org/works?filter=display_name.search:%22grid%22,display_name.search:%22matching%20complex%22)
returned four works, omitting even the archived supplement. In particular
these indices cannot establish priority.

The [periodic extension](../research/proofs/periodic-depth.md) treats
products of two paths or cycles. Web and literature searches for
ordinary matching complexes of cylindrical and toroidal grids,
Cartesian products of cycles, and their connectivity did not identify
an earlier general depth result. This is a separate extension. The
cycles lie outside the stated class of grids in Jonsson's question.

## Four-row follow-up on 31 December 2026

Another web and full-text search on four-row strips, both orders
of factors, ordinary grid homology, Betti ranks and Fibonacci
multiplicities found no counterpart of the [odd top rank](../research/proofs/four-row-odd.md)
or [bottom rank on one progression](../research/proofs/four-row-bottom.md)
in the sources checked. We rechecked the [published definition of
Matsushita's family](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i3p1/pdf/#page=1)
and the two-coordinate adjacency in [Gupta et al.](https://arxiv.org/abs/2403.15298).
The latter product is also the one in the [OP-00885 listing](https://clopen.solutions/OP-00885/).
These searches leave priority open.

## Four-row periodic boundaries, 31 December 2026

A further web check used combinations of matching complexes,
cylindrical grids, torsion, products of paths and cycles and Möbius
strips. One close title, [Agarwal and Basak, 31 August 2026](https://arxiv.org/abs/2608.30601),
concerns independent vertex sets and the complex generated by perfect
matchings on Möbius ladders. The [short calculations](../research/proofs/four-row-closures.md)
use all matchings on four rows with four additional longitudinal
edges. The search did not establish priority for the torsion examples.

## Integral sphere retractions

The [planar construction](../research/proofs/planar-path-retracts.md)
uses [Tamassia and Tollis, Theorem 3](https://doi.org/10.1007/BF02187705)
for a weak visibility representation. It does not require all visible
pairs of bars to be edges. In the other direction the topology imposes
no assertion that the whole complex of a planar graph is a wedge.
For comparison see [the outerplanar result](https://arxiv.org/abs/2411.04601)
and the [small planar examples](../research/proofs/planar-torsion.md).
The 31 December 2026 UTC check used sphere retract, path partition,
integral planar matching homology, Jonsson and grid variants in web
and arXiv full-text search. We did not identify an earlier retraction
of this generality. We have no assurance of priority.

## Nonstandard seams in four rows

A renewed web search on 31 December 2026 UTC combined matching
complexes with strips, four rows, cylindrical closure, Moore spaces,
Möbius identification and torsion. It returned earlier works on
small grids, including [Braun and Hough](https://doi.org/10.37236/6212)
and the three-row references above. We found no equivalent of
the [208-seam formulas](../paper/four) or the geometric
[sixteen-permutation result](../research/proofs/four-row-moore-growth.md).
The query can miss different terminology and unpublished work.
The construction joins a matching of the last and first columns.
It does not identify or merge vertices.
