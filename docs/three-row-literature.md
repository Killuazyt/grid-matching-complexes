# Three-row grid matching complexes in the literature

**Search and access date** 31 December 2026 (UTC). The last section lists
access limitations and search links. Page and theorem numbers
refer to the linked version. This is a search record, with two mathematical
cross-checks explicitly identified below. It does not certify priority.

See the [second search with three source reviews](three-row-audit/README.md),
[query ledger](three-row-audit/queries.tsv) and [51 archive comparisons](three-row-audit/records.md).

## Scope and outcome

Let $G_n=P_3\square P_n$ be the open rectangular grid with $3n$ vertices.
Let $M_n$ contain **all** matchings of $G_n$, including the empty matching.
Equivalently $M_n=\operatorname{Ind}(L(G_n))$. Write $\beta_i$ for the rank
of reduced integral homology and $a_n=(-1)^{n-1}\widetilde\chi(M_n)$.

**Correction following the second search on 31 December.** The initial
search missed an explicit solution.
[SCOPE, 18 October 2026](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)
disproved [Chauhan, Sharma and Shukla, Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)
at length ten. It reports dimensions $273,2$ over $\mathbb F_2$.
Combined with the positive cases in CSS this determines the first failure.
The [SCOPE half-turn record](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85)
dated 11 October already implies a counterexample at length seventeen.
Credit these results even when deriving them independently.
The **integral** ranks, torsion and homotopy type at ten are separate
questions. An earlier **retracted** paper did predict nonzero homology
in degree ten at that length. Any history of this example should mention
that prediction and the earlier reported failure at length nine.

**Additional correction, 1 January 2027 UTC.** The preceding searches
missed [Zixuan He, Theorem 1, WRS-P005521-v1](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2),
dated 10 December 2026 by the site. At $12k$ columns a copy of $\mathbb Z$
splits off in dimension $13k-1$. The local cycle in (1) has the same
twelve oriented triangles as the antiprism calculation here. See
[the direct comparison and replayable catalogue search](three-row-audit/wrs).
The earlier result also uses a maximal matching to detect a joined class.
It neither computes the least failure nor gives all homology groups.

The search separately investigated propagation by ten columns and
eleven suspensions, the highest nonzero degree
$n-1+\lfloor n/10\rfloor$, a full Betti formula, and a homotopy classification.
I found no earlier source establishing those conclusions for these grids.
Counting matchings by a transfer matrix, finding low-degree homology by
deletion and link, and cancelling filtered chain generators all have clear
precedents. The distinction matters for attributing the methods and the
specific calculations.

## The explicit earlier counterexample at ten

Record [SCOPE-20261018-c4be8d96c6fd](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md)
uses exactly the Cartesian grid and all matchings. Its
[metadata](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/METADATA.json) distinguish
the date of the source problem (23 September) from the date of the
record (18 October). See the [introducing commit](https://github.com/SCOPE-Science/SCOPE2026/commit/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be)
and the [Resultary mirror](https://github.com/Resultary/2026/commit/5e3d240240f7c0ecf9a6b43f2ac739ece967d4f7).
The result files on the two services have the same Git blob
`9aad2bcbc6054d24b0be571a38664fb3af2096a4`. These are two copies of one
record. A repository date is distinct from an externally certified
publication timestamp. This is public computational work, with no
human peer review inferred from its status flags.
[Public event evidence](three-row-audit/public-events.md) independently
locates the exact result and matrices on the public main branch by
25 October 2026. The sign computation appears there by 12 October.

The earlier result states explicitly that nonzero homology in degree
ten contradicts the conjecture. This is sufficient over any one field.
In particular a wedge of nine-spheres would have zero mod-two
homology there. A finite computation at ten is enough to settle the
universal assertion, irrespective of any all-length formula.

### Independent replay of the published calculation

On 31 December 2026 UTC the coordinating reviewer inspected the
[original checker](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/verify_grid10.cpp),
[rank program](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/verify_matrices.py) and the
[two matrices](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates). Every input matched
its Git blob ID in snapshot `213b68b61c092f4355816dd0f2f5120641e70332`.
Apple Clang 21.0.0 compiled the C++17 code with `-O3`. The only
portability adjustment was providing the GNU umbrella header via a
local include directory with the corresponding standard headers.
No algorithm or source line changed. Both runs enumerated 47,177,097
matchings including the empty matching. No critical faces remained
outside dimensions nine and ten. With one row per critical 10-face
the matrices reproduced the upstream files byte for byte.

| Order | Matrix | Rank over $\mathbb F_2$ | $\beta_9$ | $\beta_{10}$ |
|---|---:|---:|---:|---:|
| [Ascending](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/ascending_mod2.txt) | $122\times393$ | 120 | 273 | 2 |
| [Descending](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/descending_mod2.txt) | $30\times301$ | 28 | 273 | 2 |

The matrix digests in that order, computed with SHA-256, are

~~~text
82663163495ffa968da35680e19ba31f35a279c4e786506ad2b0dc0556d2369b
3db9c6720dc73ef182e15c0a7f622bf1658700b83f53a028afcf62a1b3eada48
~~~

The included binary rank calculation passed. Another reviewer also
read the matrices with an independently written elimination. The
acyclicity proof uses the earliest toggled edge in a putative alternating
cycle. Its eventual removal would be a downward move between two
faces still available when that edge was processed. They would have
been paired with each other, a contradiction.

The run over $\mathbb F_2$ cannot, by itself, decide the corresponding
integral groups. In particular the universal coefficient sequence
allows contributions from 2-torsion in degree nine to degree ten.
Odd torsion is invisible. The [independent checks](../research/reviews/three-row-ade4516)
and the classification address the integral questions.
The [direct signed version of the October calculation](../research/reviews/three-row-ade4516/integer-replay.md)
also proves the integral statement with the original toggle orders.
This strengthens the finite calculation by a standard signed refinement.

## Two precedents for the sign test

[Read, 1982, pp. 55–56, (3.6)–(3.7)](https://doi.org/10.1007/BF02193034)
gives a bivariate rational function $A(x,t)$ for placing dimers on the
open $3\times N$ rectangle, one factor $x$ per dimer and $t$ per column.
The [original printed formula](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=62)
at $x=-1,t=-z$ gives the precise rational series below. The numerator
becomes $(1-2z+z^2)(1+z+z^2)=(1-z)(1-z^3)$. The denominator becomes
$1-2z-2z^3+4z^4+2z^5+z^6$. The same substitution in the free-boundary
formula on [Kong, p. 8](https://arxiv.org/pdf/cond-mat/0611449#page=8)
agrees. Both are counting precedents.

A separate [SCOPE reflection record](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md#L8-L14)
already gives the signed generating function with variable $-z$ in our
normalization. The [half-turn calculation, lines 72–85](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85)
gives both $\widetilde\Lambda(1;X_n)=-F_n$ and $F_{17}=320$ for the
ordinary complex. Its [program, lines 109–119](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/verify.py#L109-L119)
also explicitly identifies the identity value as $-320$. This is the
ordinary reduced Euler characteristic. The full group **quotient** has
reduced Euler characteristic $-51$ and is a different space. The
[search record, line 64](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/AUDIT.json#L64) combines the precise
conjecture, counterexample, value and length in one query. A search
string is evidence of awareness, with no status as a theorem. The
mathematical implication follows from the displayed equalities alone,
since a wedge of 16-spheres has nonnegative reduced Euler characteristic.
This matters even though §5 is about symmetry quotients and the authors
make no explicit conjecture-resolution claim there.

## What was already known in 2005

Jakob Jonsson's [*Matching complexes on grids*, 9 May 2005](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf)
is a supplement to his thesis. Its Theorem 2.2, p. 2, states rationality
of the generating functions for face polynomials and reduced Euler
characteristics at any fixed cross-section. These enumerate faces and
their signed sums. A Betti series records different information.

For a rectangular grid with $N$ vertices, Lemma 2.3 gives nonvanishing
homology in degree $\lceil(N-4)/3\rceil$ when $N$ is $0$ or $1$ modulo
three. If $3\mid N$, Theorem 2.4 and Corollary 2.5, pp. 3–4, give
vertex decomposability of the $(N/3-1)$-skeleton and identify both
homotopical depth and shifted connectivity degree as $N/3-1$. In
particular the first nonzero reduced homology degree $n-1$ in the
three-row case was already accessible from Jonsson. His Conjecture 2.6
asks for a general depth formula. The manuscript does not give a
classification of all higher homology groups for three rows.

## The precise 2026 question

Pratiksha Chauhan, Anchal Sharma and Samir Shukla (CSS) submitted
[arXiv:2609.27366v1](https://arxiv.org/abs/2609.27366v1) on 23 September 2026.
It was the version returned by the arXiv search at access time.

- [Theorems 1.2, 1.3 and Corollary 1.4, p. 2](https://arxiv.org/pdf/2609.27366v1#page=2)
  give vanishing through degree $n-2$ and in the dimension of the complex,
  and nonvanishing in degree $n-1$, for $n\ge2$. They give simple connectivity
  and connectivity exactly $n-2$ for $n\ge3$. Higher homology below the
  dimension of the complex is compatible with these statements.
- [Table 1 and Conjecture 4.1, p. 22](https://arxiv.org/pdf/2609.27366v1#page=22)
  record integral computations through $n=9$, with rank $163$ in degree $8$
  at $n=9$, and ask for a wedge of spheres all of dimension $n-1$ for every
  positive $n$. Their Table 2 concerns six auxiliary graphs. The discussion
  identifies the difficulty of controlling the ranks in Mayer–Vietoris.
- CSS use $G_{3\times n}$ for the grid and $\Gamma_n$ for its line graph.
  In the older Goyal–Shukla–Singh notation the corresponding symbols are
  $\Gamma_{3,n}$ and $G_n$. Their $M_n$ is one of the auxiliary graphs.

**A lower bound implicit in CSS.** This deduction is mine. Set
$u_j=\operatorname{rank}\widetilde H_{j-1}(\operatorname{Ind}(U_j);\mathbb Z)$
in CSS notation. [Claim 3.2](https://arxiv.org/pdf/2609.27366v1#page=10)
gives $u_j\ge u_{j-1}+u_{j-3}$ for $j\ge4$, with $u_1,u_2,u_3=1,2,4$.
In the [proof of Proposition 3.10, p. 16](https://arxiv.org/pdf/2609.27366v1#page=16)
the map from $\widetilde H_{n-1}(M_n)$ onto
$\widetilde H_{n-2}(\operatorname{Ind}(U_{n-1}))$ is surjective for $n\ge4$.
Consequently $\beta_{n-1}(M_n)\ge u_{n-1}$. If $\rho>1$ satisfies
$\rho^3=\rho^2+1$, induction with
$c=\min_{1\le j\le3}u_j/\rho^j$ gives $u_j\ge c\rho^j$.

An integral homology group concentrated in one degree can contain torsion.
A deduction of a wedge of equal-dimensional spheres from simple connectivity
and this concentration also needs freeness there. The groups in CSS Table 1
are free. A counterexample by nonzero higher homology requires no such
sufficiency argument.

## The 2021 paper and its correction

Shuchita Goyal, Samir Shukla and Anurag Singh (GSS) posted
[arXiv:2106.09915v1](https://arxiv.org/abs/2106.09915v1) on 18 June 2021.
The [journal record, EJC 28(4), P4.16](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16)
dates publication to 5 November 2021 and explicitly records a retraction
at the authors' request. The [corrigendum, p. 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27)
bears the submission date 1 March 2025. The
[arXiv withdrawal, v2](https://arxiv.org/abs/2106.09915v2) dates to
26 November 2025. These are three distinct events. The
[coauthor's publication list](https://sites.google.com/view/samir-shukla/research)
also flags the withdrawal.

| Issue | 2021 journal version | 2021 arXiv v1 |
|---|---|---|
| Explicit statement for the ordinary strip | [Theorem 1, p. 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=2) | [Theorem 1.1, p. 1](https://arxiv.org/pdf/2106.09915v1#page=1) |
| Dimensions for the ten graph families, first item | [Theorem 19(1), p. 22](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=22) | [Theorem 4.1(1), p. 17](https://arxiv.org/pdf/2106.09915v1#page=17) |
| Initial table, then recurrences for $G_n$ and $B_n$ | [Table 1 and (13)–(14), p. 23](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=23) | [Table 1 and (13)–(14), p. 18](https://arxiv.org/pdf/2106.09915v1#page=18) |
| Closed form for the strip and a general rectangular grid conjecture | [Question 20 and Conjecture 21, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25) | [Question 5.1 and Conjecture 1, p. 21](https://arxiv.org/pdf/2106.09915v1#page=21) |

The unambiguous **main theorem as printed** claims positive multiplicity in
every dimension $n-1,\ldots,n-1+\lfloor n/9\rfloor$, with no other summands.
In particular it predicted degrees $8,9$ at length nine and $9,10$ at length
ten. The conclusion in degree nine at length nine fails. A negative $a_{17}$
is consistent with a mixture of degrees $16$ and $17$, so that sign alone
would not contradict the earlier dimensional prediction. The old conjecture
for general rectangles allows spheres of different dimensions. A counterexample
to the single-degree CSS prediction leaves this broader possibility open.

There is a separate notation issue in both versions. The definition of
$\mathcal S^{[a,b]}$ immediately preceding the dimension theorem ends the
list at $a+b$, with final multiplicity indexed by $b+1$. This conflicts
with the interval used by the introductory theorem and Table 1. Cite
Theorem 1 in the journal or Theorem 1.1 in v1 for the explicit intended
range. In particular GSS **Theorem** 4.1 in the earlier arXiv version and
CSS **Conjecture** 4.1 are distinct statements.

The corrigendum identifies the use of supposed inclusions of independence
complexes for subgraphs that were not induced. Deleting an edge while
keeping its endpoints can make that pair an independent set. The vertex
inclusion then fails to induce the required simplicial map into the original
independence complex. The authors list §§3.2.2, 3.2.5, 3.2.6, 3.3.1, 3.3.2,
3.3.5, 3.3.6 and 3.3.7. They report a SageMath discrepancy at $n=9$,
with homology only in degree $8$. This particular failure was public before
the CSS preprint.

### A numerical cross-check on the retracted formulas

The following arithmetic is a new check of the printed formulas. It must
not be attributed to the authors as reported data or used to infer actual
homology.

**Starting from the printed Table 1.** In the notation of GSS write
$g_n(z)$ for the putative sphere counts in $\operatorname{Ind}(G_n)$,
where a sphere of dimension $n-1+j$ contributes $z^j$. Normalize $A_n$ in
the same way, and $B_n$ relative to dimension $n$. Denote these auxiliary
polynomials by $\alpha_n$ and $b_n$, respectively. Equations (3) and (4),
repeated as (13) and (14), would give $g_n=b_{n-1}+\alpha_{n-3}$ and
$b_n=g_n+\alpha_{n-1}$.

- Already at length eight equation (3) gives $76+14=90$, whereas the
  $G_8$ entry is $94$.
- Continuing from the printed entries through length eight gives
  $g_9=(136+16z)+21=157+16z$ and
  $g_{10}=g_9+(70+22z)+(42+16z)=269+54z$. Their evaluations at $-1$
  are $141$ and $215$. Direct matching enumeration gives $163$ and $271$.

**Starting from the recurrences alone.** A different calculation starts
from the first two columns and the prescribed length-three cases in
[GSS (3)–(12), pp. 15–22](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=15).
This avoids inconsistent later table entries. For reproducibility, let
$G,B,A,D,J,O,M,Q,F,H$ be generating series in $t$ for these formal
polynomials. The exponent of $z$ measures dimension above $n-1$ for
$G,A,D$, above $n+1$ for $O,Q$, and above $n$ for the remaining families.
Use constant coefficient $1$ in every series except $M,Q$, which have
constant coefficient zero. These constants simply encode the initial
conditions. The formal relations become

$$
\begin{aligned}
G&=1+tB+t^3A, & B&=G+tA,\\
A&=1+2tD+t^3A, & D&=1+tD+t^2J,\\
J&=1+tO+tD, & O&=D+ztQ,\\
M&=tM+t^2F, & Q&=(1+t)M,\\
F&=G+tH, & H&=G+t^2F .
\end{aligned}
$$

The coefficient of $t^n$ in $G$ is $165+2z$ at $n=9$, $285+14z$ at
$n=10$ and $11712+12032z$ at $n=17$. The discrepancy in degree nine
at length nine remains. Substitution of $z=-1$ and elimination give

$$
G(t,-1)=\frac{(1-t)(1-t^3)}{1-2t-2t^3+4t^4+2t^5+t^6}.
$$

This last rational function gives the true normalized
Euler characteristics. Here is an independent check. Use one incoming mask
and one outgoing mask of occupied rows in a column. If they intersect,
the transition weight is zero. Otherwise the weight is $(-1)^{1+|T|}$
times one minus the number of adjacent pairs of rows missed by both masks,
where $T$ is the outgoing mask. This counts the choice of at most one
vertical edge and charges each horizontal edge at its left endpoint.
By reflection, retain one value per mask in the order
$\varnothing,1,2,12,13,123$, with $3$ identified with $1$ and $23$ with
$12$. The update matrix on column vectors is

$$
R=\begin{pmatrix}
1&0&-1&-2&-1&-1\\
0&1&1&1&0&0\\
1&2&0&0&1&0\\
-1&-1&0&0&0&0\\
-1&0&-1&0&0&0\\
1&0&0&0&0&0
\end{pmatrix}.
$$

Starting and ending at the empty mask gives
$\sum_{n\ge0}a_nt^n=((I-tR)^{-1})_{11}$ with $a_0=1$. The upper-left
cofactor of $I-tR$ and its determinant are exactly the displayed numerator
and denominator. Thus the formal rank errors can cancel in the alternating
sum in every length. This explains why a correct alternating sum, including
$-320$ at length seventeen, cannot validate a proposed splitting.

## Neighboring results and methodological precedents

| Source | Scope and relevance |
|---|---|
| [Braun and Hough, 2017](https://doi.org/10.37236/6212) and [Matsushita, 2019, Theorem 1.2](https://arxiv.org/pdf/1812.11000v2#page=2) | The line graph of the **two**-row strip belongs to an auxiliary family $\Delta_n^m$ with $m=2$. Increasing that parameter to $3$ creates another family. A recursive wedge of suspensions in this literature is an important precedent. |
| [Gupta, Sarkar, Sawant and Shukla, Definitions 1.1–1.2 and Theorem 3.5](https://arxiv.org/pdf/2403.15298v2#page=1) | Their explicit width-three calculation uses the categorical product. Both coordinates change along each edge. A Cartesian edge changes just one coordinate. |
| [Chandrakar, Chau, Goyal, Karki and Subhash, 13 November 2026, Theorems 1.1 and 3.5](https://arxiv.org/pdf/2611.18058v1#page=2) | The faces must extend to perfect matchings. For $3\times10$ their formula gives three $4$-spheres. The ordinary complex has an additional class of faces, and a $3\times17$ grid admits no perfect matching. |
| [Bayer, Jelić Milutinović and Vega, Theorem 2](https://arxiv.org/pdf/2411.04601v2#page=2) and [Xu, 17 October 2026, abstract](https://doi.org/10.5281/zenodo.23437630) | Outerplanar graphs have a wedge or contractibility theorem. Every $3\times n$ grid for $n\ge3$ contains a subdivision of $K_{2,3}$, using the three internally disjoint paths between the middle vertices of the left and right sides of a $3\times3$ block. Xu's deposited planar counterexample uses a pentagonal bipyramid with triangles, outside this bipartite family. |
| [Ai, Ramos and Shi, Theorem 1.6, revision 6 December 2026](https://arxiv.org/pdf/2611.27657v2#page=4) | The finite generation and torsion annihilator there are for a fixed homological degree. The degrees tested here increase with strip length. |
| [Anzalone, Baldwin, Bronshtein and Petersen, §§3–4](https://arxiv.org/pdf/math/0304359v2#page=12) and [Oh, Theorem 1, pp. 3–4](https://arxiv.org/pdf/1901.07847v1#page=3) | Weighted monomer–dimer recurrences and a $2^m$-state transfer matrix predate this question. With Oh's weights the normalized count is $(-1)^nG_{3\times n}(1,-1,-1)$. This specialization is my observation. |
| [Bousquet-Mélou, Linusson and Nevo, §2](https://arxiv.org/abs/math/0701890) and [Jelić Milutinović, Jenne, McDonough and Vega, §2.2](https://arxiv.org/pdf/1905.10560v4#page=4) | Matching trees construct acyclic matchings by recursive choices. Critical-cell counts can give bounds. Multiple critical dimensions still require control of the differential. |
| [Adamaszek, Lemma 2.2 and Proposition 4.3](https://arxiv.org/pdf/1109.4914v2#page=3) | Induced matchings in a graph with suitable transversals produce special homology cycles. In a line graph of this strip each matched pair consumes three vertices of the original grid, disjoint from the other pairs. The resulting spheres have dimension at most $n-1$. This particular construction cannot directly exhibit $\widetilde H_n(M_n)$. |
| [Adamaszek, Proposition 3.1](https://arxiv.org/pdf/1106.6250v4#page=3) and [Stacks Project, Lemma 13.10.2 and Proposition 13.10.3](https://stacks.math.columbia.edu/tag/014P) | Vertex deletion in the line graph gives a cofibre sequence. For a cut edge joining two sides the source inclusion on augmented chains has the form $A'\otimes B'\hookrightarrow A\otimes B$, where primes remove endpoints. Factoring through $A'\otimes B$ or $A\otimes B'$ gives two orders of filtering the quotient. The associated exact triangles are instances of the octahedral axiom. This is a methodological comparison, without a claimed strip theorem in either source. |
| [Bar-Natan, Lemma 4.2 and §7](https://arxiv.org/pdf/math/0606318v1#page=5) | Abstract Gaussian elimination and incremental assembly with simplification between steps occur in Khovanov homology. The local inputs are tangles. The strip's occupied-row labels and extension maps require their own checks. |
| [Harker, Mischaikow and Spendlove, Proposition 6.6 and Theorem 6.9](https://arxiv.org/pdf/1810.04552v3#page=32) and [Torras-Casas, Yim and Pennig, §3](https://arxiv.org/pdf/2503.09301v2#page=12) | Poset-graded chain reductions and filtered contractions via algebraic Morse theory are established over vector spaces. Integral computations need invertible pivots or another integral argument. Filtered chain equivalences alone do not establish homotopy splittings of spaces. |

## Reproducible search trail and limits

1. I checked the original PDFs, the journal retraction, version histories and
   the public research pages of [Shukla](https://sites.google.com/view/samir-shukla/research)
   and [Singh](https://sites.google.com/site/anuragshomepage/publications).
   The journal notice takes precedence over database flags and unrevised
   abstracts.
2. The [arXiv metadata search for matching complexes and grid](https://export.arxiv.org/api/query?search_query=all%3A%22matching%20complexes%22%20AND%20all%3A%22grid%22&sortBy=submittedDate&sortOrder=descending&max_results=80)
   gave nine records, including unrelated text matches. The singular query
   gave the same set. A [dated search in math.AT and math.CO](https://export.arxiv.org/api/query?search_query=all%3A%22matching%20complex%22%20AND%20submittedDate%3A%5B202609230000%20TO%20202612312359%5D%20AND%20%28cat%3Amath.AT%20OR%20cat%3Amath.CO%29&sortBy=submittedDate&sortOrder=descending&max_results=100)
   returned CSS plus four records, on perfect matchings, antiprisms,
   graph minors and homology lattices. I also combined independence complex
   with line graph, matching complex with product, and monomer–dimer with
   grid and matching. These are metadata searches. Full-text and ordinary
   web searches supplemented them.
3. The [zbMATH title conjunction](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22matching+complexes%22+%26+ti%3A%22grid%22&results_per_page=10)
   returned [GSS](https://zbmath.org/7431190), [CSS](https://zbmath.org/903179549)
   and the [perfect matching paper](https://zbmath.org/903252754). The plural
   term “grids” reached Matsushita. I also checked 2026 title searches for
   matching complexes and grid graphs.
4. OpenAlex forward searches for [CSS](https://api.openalex.org/works?filter=cites:W7214244171)
   returned only the perfect matching paper. [GSS](https://api.openalex.org/works?filter=cites:W3213418917)
   returned three records including CSS. I also checked citing works for
   [Braun and Hough](https://api.openalex.org/works?filter=cites:W2409545452),
   [Matsushita](https://api.openalex.org/works?filter=cites:W2999045420),
   [the categorical product](https://api.openalex.org/works?filter=cites:W4393178423)
   and [outerplanar graphs](https://api.openalex.org/works?filter=cites:W4404396999).
   The [recent OpenAlex title search](https://api.openalex.org/works?filter=title.search%3A%22matching%20complex%22%20OR%20%22matching%20complexes%22%2Cfrom_publication_date%3A2026-09-23&per_page=100)
   included repository deposits. Crossref title searches also covered the
   period starting 23 September 2026. Citation lists and title indexes
   change and have different coverage.
5. Search terms included the arXiv number, author combinations, exact
   titles, three-row strips, Cartesian path products, ladders, line graphs,
   matching complexes, Euler characteristic, signed matching polynomial,
   Witten index, hard-core fermions, cohomology, suspension, counterexample,
   Betti numbers, the lengths ten and seventeen, and numerical subsequences.
   Method searches used matching trees, transfer matrices, dynamic
   programming, pathwidth, filtered Morse theory, cofibre sequences and
   gluing. GitHub repository and code searches for the identifier and
   title terms were screened for independent work, excluding this project.
6. The [historical KTH link](https://people.kth.se/~jakobj/doc/thesis/grid.pdf)
   to Jonsson returned 404. I recovered and read the five-page author
   manuscript in the [2023 archive capture](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf).
   Direct DataCite searches timed out. Semantic Scholar and OEIS requests
   were limited, so neither service supplies a negative finding here.

Unindexed manuscripts, indexing delays, different terminology and simultaneous
work remain possible. The evidence supports describing independent
calculations and comparisons to named earlier results.

## Endpoint conditions and cyclic boundary

A further search on 31 December 2026 UTC used the CSS title and
identifier with citation, cylinder, strip, three-row, periodic,
path and cycle variants. An arXiv full-text search also used
line graphs of grid graphs. The author record for
[CSS](https://arxiv.org/abs/2609.27366) still gives the three-row
open problem. Separate the earlier [two-row matching
calculation](https://arxiv.org/abs/1606.01204) by Braun and Hough,
[Thapper's cylinders](https://arxiv.org/abs/0812.1165) for vertex
independence, and the [perfect matching problem](https://arxiv.org/abs/2611.18058)
of Chandrakar, Chau, Goyal, Karki and Subhash. Perfect matchings
generate only the faces extendible to such matchings. For
$P_3\square C_n$ the present [second paper](../paper/cylinders)
takes every matching. The search did not locate a prior version
of its support or boundary-map theorems. Coverage of repositories,
citations and unpublished work remains incomplete.

## Sign distribution follow-up, 31 December 2026 UTC

We also searched the initial integers $1,1,2,5,9,16,31,55,94$,
the three-row grid Euler characteristic, nonvanishing, sign and
matching polynomial at one, including negative monomer–dimer activity
terminology. These queries did not identify a previous sharp window or
the same valuation statement. The [new calculation](../research/proofs/sign-runs.md)
starts from the six-state count. It is a corollary of that recurrence
using standard analysis and elementary arithmetic. Priority is uncertain.
