# Priority check for matching complexes of open three-row grids

[Review index](../README.md) · Internal AI report on [revision ade4516](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper)

**Cutoff 31 December 2026 UTC.** This search covers prior disclosure, including results under other names. It incorporates three decisive GitHub records flagged by the coordinating reviewer and checked directly in this review. It does not certify that the proposed proof is correct. I treat a published formula, its specialization in this review, and a previously published topological conclusion as three different kinds of evidence.

## Findings

| Claim under review | What I could substantiate |
| --- | --- |
| Signed transfer and the rational Euler series | **Direct algebraic precedent.** Read gave the full finite-length, width-three matching polynomial series in 1982. The Euler series follows by substituting two signs. Hosoya and Motoyama, OEIS and Kong give further routes to the same calculation. A SCOPE record on 11 October 2026 gives the signed series itself. |
| The first negative normalized Euler coefficient is −320 at 17 columns | **Explicit prior value.** A second 11 October SCOPE record gives the ordinary reduced Euler characteristic $-320$. I verified the earlier signs using the 1982 formula. The sign obstruction is immediate. |
| The first failure occurs at 10, with precisely 273 copies of the 9-sphere and two of the 10-sphere | **Explicit prior disproof.** On 18 October 2026 SCOPE published the complete mod-two groups with dimensions 273 and 2 at 10 columns. Together with CSS through 9 this identifies the first failure. I verified the integral decomposition in this review by adding signs and computing a unit minor for the earlier pairing. |
| The full integral homology, wedge classification, dimension range, bivariate Betti series and arbitrary continuations | No earlier proof or equivalent all-length formula surfaced. Known connectivity results, finite examples and the signed enumerator each leave some of these questions open. |
| The geometric ten-column certificate | There are close precedents for detecting classes by maximal faces, using a choice of two tiles to obtain many classes, and splitting off spheres by deleting a facet. The specific three 8-cycles and two paths on this rectangle, with the two distinguished faces, did not surface. The earlier induced-matching criterion alone cannot witness the high class. |

Credit the older counting formula and both October calculations. Neither the disproof, the first failing width, the two mod-two dimensions, nor the value $-320$ can be claimed as new on this evidence.

## Explicit prior results in the October archive

The following links pin one [SCOPE snapshot](https://github.com/SCOPE-Science/SCOPE2026/tree/213b68b61c092f4355816dd0f2f5120641e70332). Its dates describe a public computational archive. I draw no conclusion about human peer review from the archive's check labels.

**11 October 2026.** The [orthogonal-reflection record, lines 8–14](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md#L8-L14) gives the generating function of signed matching counts $F_n=Z_n(-1)$ on this open grid. Replacing $z$ by $-z$ in that function gives the normalized series in the enumeration section exactly. The [half-turn record, §5, lines 72–85](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85) states that the reduced Lefschetz number of the identity is $-F_n$ and that $F_{17}=320$. The [companion program, lines 109–119](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/verify.py#L109-L119) labels the identity value $-320$ explicitly. This is the reduced Euler characteristic of the original complex. The quotient value $-51$ in the same calculation belongs to another space. A wedge of 16-spheres cannot have the former sign. The main statement concerns symmetry and does not announce a solution to the wedge conjecture.

**18 October 2026.** [Degree-ten mod-two homology at the first uncomputed three-row grid, lines 3–13](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13) specifies the same 30-vertex grid and all its matchings. It gives reduced homology over $\mathbb F_2$ of dimensions 273 in degree 9 and 2 in degree 10, zero elsewhere, and explicitly refutes Conjecture 4.1. Its [metadata](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/METADATA.json) separate the source preprint date, 23 September, from the archive record date, 18 October. See the [introducing commit](https://github.com/SCOPE-Science/SCOPE2026/commit/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be) and [mirror](https://github.com/Resultary/2026/commit/5e3d240240f7c0ecf9a6b43f2ac739ece967d4f7). They document one result.

I checked the [proof, lines 18–32](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L18-L32) and wrote a separate column elimination using symmetric differences of supports. The stored [increasing-order matrix](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/ascending_mod2.txt) has shape $122\times393$ and rank 120 over $\mathbb F_2$. The [decreasing-order matrix](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/descending_mod2.txt) has shape $30\times301$ and rank 28. Subtracting each rank from the two matrix dimensions gives 2 and 273 in each case. This check tests the archived matrices. It does not establish on its own that they came from all 47,177,097 faces. The authors' discrete Morse construction gives critical faces only in dimensions 9 and 10, and the unit incidences permit the same cancellations over the integers. The unsigned binary entries alone do not specify the integer differential.

## Independent integral calculation made on 31 December 2026

This section reports **new verification work in this review**. The starting pairing and graph labeling are specified in the October archive. The signed matrix and its determinant check below require additional computation. They are not claims of the October record.

**Pairing and orientations.** I generated all matchings of the 47 grid edges, including the empty matching, by recursively excluding and then including successive edges starting at index 46. Number the grid vertices by rows, starting at zero. At each vertex list first its downward edge and then its rightward edge when present. The corresponding edge indices are $0,\ldots,46$. The recursion gives the face masks in increasing order. At step $k$, within each common prefix of bits above $k$, merge the two sorted lists of remaining masks with bit $k$ clear and set, respectively. Match equal suffixes and remove both faces. Continue from $k=46$ down to zero. This implements the stated matching without the archive's source code. A closed gradient path would have an earliest toggled bit on its up-steps. On removing that bit later both adjacent faces would have been present at the earliest stage and would have been matched there. This rules out such a path.

The run yielded 47,177,097 faces, 23,588,383 pairs, 301 critical faces of size 10, and 30 of size 11. Removing the empty face from the poset leaves a single additional critical vertex. [Forman, *A User's Guide to Discrete Morse Theory*, 2002, Theorem 6.3, p. 22](https://www.mat.univie.ac.at/~slc/s/s48forman.pdf#page=22) gives the corresponding CW model.

**Signed differential.** Orient each face in increasing edge order. For a facet $f$ of $u$ write $[u:f]=(-1)^j$ if the omitted edge is in position $j$ starting at zero. Let $P$ send each critical size-10 face to its coordinate vector and each such face paired downward to zero. For a size-10 face $f$ paired upward to $u$, use

$$
P(f)=-[u:f]\sum_{g\lessdot u,\ g\ne f}[u:g]P(g).
$$

The differential of a critical size-11 face $r$ has coordinates $\sum_{f\lessdot r}[r:f]P(f)$. This is the signed path recursion of [Forman, Theorem 7.3, p. 24](https://www.mat.univie.ac.at/~slc/s/s48forman.pdf#page=24). The recursion terminates by acyclicity. I computed all 385,524 reachable upward relations with arbitrary-precision integers. This count omits downward terminals and critical faces.

**Result.** Sort rows and columns separately by increasing mask. The $30\times301$ array has 8,673 zeros, 187 entries $+1$, 167 entries $-1$, one $+2$ and two $-2$. Its reduction agrees entry by entry with the October decreasing-order certificate. Row numbers 4 and 19, with masks 2347275716642 and 9930033877129, are zero over the integers. Take the other rows in order. For the following one-based column numbers in the displayed order the minor has determinant $-1$.

```
64 89 91 111 83 82 84 92 85 95 96 97 98 103
116 124 125 139 140 152 153 154 160 164 256 257 288 262
```

Consequently the rank is exactly 28 and every nonzero Smith invariant is one. The only nonzero reduced integral groups are $\mathbb Z^{273}$ in degree nine and $\mathbb Z^2$ in degree ten. The nine-skeleton in the Morse model is a wedge of 301 nine-spheres. By Hurewicz the 30 attaching maps of the ten-cells are determined by their integer degree vectors. The integral homology just computed forces that attaching matrix to have 28 unit Smith invariants and all remaining entries zero after basis changes. Unimodular basis changes on the source and target wedges of nine-spheres are realized by homotopy equivalences. Taking the homotopy cofiber leaves 273 nine-spheres and two ten-spheres. This argument verifies the ten-column decomposition independently of the proposed all-length calculation. It also shows how close the October method comes to the integral result.

**Reproduction.** The local files `descending.cpp`, `integer_boundary.py` and `unit_pivots.py` implement these steps. Use a separate working directory containing those three files. For the optional argument to the Python script, supply [the binary matrix](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/descending_mod2.txt) there.

```sh
clang++ -std=c++17 -O3 descending.cpp -o descending
./descending > descending_graph.txt
python3 integer_boundary.py descending_mod2.txt
python3 unit_pivots.py
```

In `descending_integer.txt` each row begins with a decimal mask followed by a single space and then 301 single-space-separated signed decimal integers. Line endings are LF, including the final one. Its SHA-256 is `05921029c0c5f473bb5509863e3ed2674d7eb20dbce1cdf5d6a754baa63f0f60`. The file `descending_columns.txt` gives one decimal column mask per line with SHA-256 `4bf6ba6dbdd8bb95ed6ace0a58d446bc53a9b9b861071133d86fe4f2ae6a00b7`.

## The exact earlier enumerator

Write $G_n=P_3\square P_n$, with all four sides open. Let $Z_n(u)=\sum_k m_k(G_n)u^k$ count **all** matchings by size, including the empty matching. A face of cardinality $k$ has dimension $k-1$. Thus for $n\geq1$,

$$
\widetilde\chi(M(G_n))=-Z_n(-1),\qquad
a_n=(-1)^{n-1}\widetilde\chi(M(G_n))=(-1)^n Z_n(-1).
$$

Equivalently $Z_n(-1)=\mu_{G_n}(1)$ in the convention $\mu_G(y)=\sum_k(-1)^km_k(G)y^{|V|-2k}$. This is also the hard-core partition function at activity $-1$ on the **line graph** $L(G_n)$. In all series below $Z_0=1$.

1. Ronald C. Read, [*The dimer problem for narrow rectangular arrays*](https://doi.org/10.1007/BF02193034), *Aequationes Mathematicae* **24** (1982), 47–65. [Page 47](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=54) defines placements of any number of disjoint nearest-neighbor dimers, allowing single squares. The paper records receipt on 13 January 1981. [Page 55, equation (3.6)](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=62) gives $A(x,t)=\sum_{N\geq0} Z_N(x)t^N$ explicitly for width three. [Page 56, equation (3.7) and Table 1](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=63) give the order-six polynomial recurrence and entries for $2\leq N\leq9$. Page 57 studies the unsigned specialization. This is the earliest exact three-row rational function I verified.
2. Haruo Hosoya and Akiko Motoyama, [*An effective algorithm for obtaining polynomials for dimer statistics*](https://doi.org/10.1063/1.526778), *J. Math. Phys.* **26** (1 January 1985), 157–167. Section VI.A, p. 161, equation (26), gives the same polynomial recurrence for the open $3\times n$ lattice. Table V on p. 162 lists coefficients through $n=9$. Their topological index $Z$ in equation (27) is the sum of the coefficients at activity $+1$. I checked searchable OCR of the journal issue against Read and OEIS. I could not retrieve a facsimile from the publisher, so the Read scan is the stronger check on every sign.
3. Emeric Deutsch, [OEIS A100245](https://oeis.org/A100245/internal), dated 28 December 2004, revision shown as 2 May 2016. Its formula field gives the factored rational function and order-six recurrence. Its reference field points to Hosoya and Motoyama. These dates describe the entry and revision, without assigning a date to each edit.
4. Yong Kong, [*Exact asymptotics of monomer-dimer model on rectangular semi-infinite lattices*](https://arxiv.org/abs/cond-mat/0611449v1), 17 November 2006, published as [*Asymptotics of the monomer-dimer model on two-dimensional semi-infinite lattices*](https://doi.org/10.1103/PhysRevE.75.051123), *Phys. Rev. E* **75**, 051123 (2007). [Equation (7), p. 2](https://arxiv.org/pdf/cond-mat/0611449#page=2) defines the finite-length generating function. [Appendix, subsection 2, p. 8](https://arxiv.org/pdf/cond-mat/0611449#page=8) gives $G^{\rm fb}_3(x,y)$ for free boundaries. The cylinder expression in subsection 1 is different. I checked the displayed free-boundary numerator and denominator visually.

### Specialization and computation in this review

Read's numerator at $(x,t)=(-1,-z)$ becomes $(1-2z+z^2)(1+z+z^2)=(1-z)(1-z^3)$. The denominator at that point gives

$$
A(-1,-z)=G^{\rm fb}_3(-1,-z)
=\frac{(1-z)(1-z^3)}{1-2z-2z^3+4z^4+2z^5+z^6}.
$$

The first six coefficients are $1,1,2,5,9,16$. For $n\geq6$ the resulting recurrence is

$$
a_n=2a_{n-1}+2a_{n-3}-4a_{n-4}-2a_{n-5}-a_{n-6}.
$$

It gives $a_6,\ldots,a_{17}$ equal to $31,55,94,163,271,432,673,993,1346,1605,1369,-320$. In particular $a_{17}=2(1369)+2(1346)-4(993)-2(673)-432=-320$. Here $Z_{17}(-1)=+320$ and $\widetilde\chi(M(G_{17}))=-320$. A wedge of 16-spheres would have nonnegative reduced Euler characteristic. At length 10 the same calculation gives $271=273-2$ and cannot recover the two summands separately.

I independently propagated the eight incoming row masks while counting by number of matched edges and checked both $Z_n(1)$ and $Z_n(-1)$ against Kong's rational function for every $0\leq n\leq30$. The unsigned count at 17 is $16{,}841{,}658{,}983{,}944$, already printed in [OEIS A033506](https://oeis.org/A033506/internal). These are independent arithmetic checks on results that overlap the 11 October records.

### Broader enumeration precedents

- Jakob Jonsson, [*Matching complexes on grids*](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf), 9 May 2005, p. 2, Theorem 2.2, explicitly identifies the negative of the face enumerator at $q=-1$ with the reduced Euler series and gives rationality at every fixed cross-section. The series starts at length one. No width-three numerator or threshold appears in this five-page supplement. I checked a locally retained facsimile of the archived original.
- Seungsang Oh, [Theorem 1, pp. 3–4](https://arxiv.org/pdf/1901.07847#page=3), preprint 23 January 2019, gives the weighted rectangular monomer–dimer partition function by a matrix entry. Take monomer weight one and both dimer weights $-1$. Svenja Huntemann and Neil A. McKay, [*Counting Domineering Positions*, pp. 3–4 and Theorem 1, p. 6](https://arxiv.org/pdf/1909.12419#page=6), 26 September 2019, revised 30 March 2020, give the same counting object as the positional polynomial with both orientations weighted equally. Their maximal-position polynomial counts a different family.
- [*A Reciprocity Theorem for Monomer-Dimer Coverings*](https://arxiv.org/pdf/math/0304359#page=9), 23 April 2003, revised 20 May 2003, Theorem 2, p. 9, concerns continuation to negative lengths with signed graphs. A negative length and a uniform negative dimer weight are different specializations.

## The same topology and the closest competing claims

**Jonsson, 9 May 2005.** In [the grid supplement](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf), Lemma 2.3 and Theorem 2.4 on p. 3 and Corollary 2.5 on p. 4 apply when the total number of grid vertices is divisible by three. At $3n$ vertices they give nonvanishing in degree $n-1$ and vertex decomposability of the skeleton in that degree. They give no upper support formula for all homology groups. In particular, vertex decomposability of a skeleton should not be used as vertex decomposability of the entire complex.

**Goyal, Shukla and Singh, 5 November 2021, retracted.** [Theorem 19(1), p. 22](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=22) proposed the interval from $n-1$ to $n-1+\lfloor n/9\rfloor$. [Question 20 and Conjecture 21, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25) separate a closed three-row formula from a general conjecture about wedges for rectangular grids. [The corrigendum, submitted 1 March 2025, p. 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27), identifies the issue with inclusions for non-induced subgraphs and the failure at nine columns. [The arXiv withdrawal](https://arxiv.org/abs/2106.09915v2) is dated 26 November 2025.

There is a sharper numerical comparison. I read [the printed Table 1 and equations (13)–(14), p. 23](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=23) literally, ignoring their invalid proof for this diagnostic calculation only. In the ordered pair of degrees $(n-1,n)$, equation (13) would give $(136+21,16)=(157,16)$ for $G_9$. Applying (14) then (13) would give $(157+70+42,16+22+16)=(269,54)$ for $G_{10}$. The differences are 141 and 215, whereas the independently verified Euler values are 163 and 271. These pairs are **my inferences from the printed rules**. Neither pair is an explicit entry in their table. The old paper is evidence of an earlier prediction of higher-dimensional spheres, with neither a correct threshold nor the multiplicities under review.

**Chauhan, Sharma and Shukla, 23 September 2026.** [Theorems 1.2–1.3 and Corollary 1.4, p. 2](https://arxiv.org/pdf/2609.27366v1#page=2) give lower-degree vanishing, nonvanishing at $n-1$, top-dimensional vanishing, and simple connectivity in the specified range. [Table 1 and Conjecture 4.1, p. 22](https://arxiv.org/pdf/2609.27366v1#page=22) cover the ordinary complexes through nine columns and predict only $(n-1)$-spheres at every length. Table 2 concerns **auxiliary** independence complexes. Their higher groups do not furnish a counterexample on the unmodified grid. In particular the degree-ten group in the ten-column claim lies strictly between $9$ and $14$, consistent with all the stated theorems.

**Earlier announcement.** The [FroCo programme, 6–10 July 2026](https://www.bits-pilani.ac.in/froco2026/froco-conference-schedule/) lists Anchal Sharma's first contributed talk on day one. I checked the [booklet, p. 3](https://www.bits-pilani.ac.in/wp-content/uploads/FroCo_Conference_Booklet.pdf#page=3), because the HTML omitted formulas. The abstract identifies $M(G_{m\times n})$ as the topic. It gives no theorem identifying the ten-column threshold, ranks or a recurrence. The content of an unrecorded talk cannot be inferred from this abstract.

## The geometric construction

### Prior ingredients

- The well-known cycle computation gives $M(C_8)=\operatorname{Ind}(C_8)\simeq S^2$. See Kozlov's 1999 Proposition 5.2 as restated in [Chauhan, Sharma and Shukla, Lemma 2.12, p. 4](https://arxiv.org/pdf/2609.27366v1#page=4). The complex itself also contains tetrahedra. A particular embedded triangulated sphere needs to be specified for a facet argument.
- Jakob Jonsson, [*Certain Homology Cycles of the Independence Complex of Grids*](https://link.springer.com/content/pdf/10.1007/s00454-009-9224-9.pdf#page=7), *Discrete Comput. Geom.* **43** (2010), 927–950, Proposition 3.1, p. 933, characterizes cross-cycles through an induced matching and a transversal that is a maximal independent set.
- Michał Adamaszek, [*Special cycles in independence complexes and superfrustration in some lattices*](https://arxiv.org/abs/1109.4914v2), 22 September 2011, revised 2 January 2012. [Lemma 2.2, p. 3](https://arxiv.org/pdf/1109.4914#page=3) uses the maximal-face cocycle and a pairing of absolute value one. [Proposition 3.1, p. 4](https://arxiv.org/pdf/1109.4914#page=4) uses two choices on each tile and a triangular matrix of pairings for a hexagonal dimer lattice. [Lemma 4.1, Proposition 4.3 and Remark 4.4, pp. 5–6](https://arxiv.org/pdf/1109.4914#page=5) split off spheres by deleting a maximal face whose boundary bounds a disk in the remaining complex. This is a particularly close methodological precedent.

There is a precise limitation on these cited cross-cycles. An edge of an induced matching in $L(G_n)$ consists of two incident edges of $G_n$. They occupy three original vertices. Different pairs must use disjoint sets of three, since a shared endpoint would introduce an extra adjacency in the induced line graph. The induced matching therefore has size at most $n$, and its cross-polytope sphere has dimension at most $n-1$. At $n=10$ this particular criterion cannot detect $H_{10}$. The 8-cycle factors allow a different ratio of occupied vertices to sphere dimension.

### Independent check made for this review

I enumerated vertex partitions of $P_3\square P_{10}$ into three simple 8-cycles and two 3-vertex paths, retaining their edges. For each cycle with edges $e_0,\ldots,e_7$ in cyclic order, the eight triangles $\{e_i,e_{i+2},e_{i+5}\}$ with indices modulo eight form the lateral band of a square antiprism. Each square rim can be triangulated along a diagonal inside the corresponding alternating four-edge matching. The two path complexes are each $S^0$. Their join with the three capped bands is a triangulated $S^{10}$. Any maximal face of the full grid of size 11 in this join must use a lateral triangle in each cycle, because each cap triangle extends inside a four-edge matching.

The enumeration found two such tilings admitting a maximal grid face covering the entire last column, with six choices of such a face per tiling. One example follows. Letters denote the three rows. Consecutive entries in each cycle give the edges and the last entry joins back to the first.

| Piece | Vertices in order |
| --- | --- |
| Cycle | A1 B1 C1 C2 B2 B3 A3 A2 |
| Cycle | A4 B4 B5 B6 B7 A7 A6 A5 |
| Cycle | A8 B8 B9 C9 C10 B10 A10 A9 |
| Path | C3 C4 C5 |
| Path | C6 C7 C8 |

Take the face formed by A1–A2, A4–B4, A6–A7, A9–A10, B10–C10, B2–B3, B5–B6, B8–B9, C1–C2, C4–C5, C7–C8. Its uncovered vertices are B1, A3, C3, A5, C6, B7, A8 and C9. They are independent and avoid column ten. Swapping A and C gives the second tiling and face. For instance B8–B9 is common to both tilings, but A4–B4 does not occur in the reflected tiling. The two face evaluations are diagonal up to orientation. This gives a lower bound of two independent integral classes.

Here is the attachment argument rederived in this review. Let $\sigma$ be the indicated 11-edge face in its sphere $S$. For any graph $H$ joined to the last column as in the proposed theorem, write $X$ for the resulting matching complex and $D$ for the subcomplex of faces not containing $\sigma$. Maximality inside the grid and coverage of all three boundary vertices imply $\operatorname{lk}_X\sigma=M(H)$. We have
$$
X=D\cup (\sigma*M(H)),\qquad D\cap(\sigma*M(H))=\partial\sigma*M(H).
$$
The inclusion of the intersection into $D$ is null-homotopic since it factors through $(S\setminus\operatorname{int}\sigma)*M(H)$, a join with a ball. The other side is contractible. The pushout gives the wedge summand $\Sigma^{11}M(H)$, interpreted as $S^{10}$ when $H$ is edgeless. Deleting the first face and its cofaces preserves the second sphere and its distinguished face's entire link, so the splitting applies twice. This is a short adaptation of the classical deletion argument. It verifies the two summands at length ten and does not by itself compute the proposed all-length return multiplicities. I did not find the specific supporting tilings in earlier sources.

### What the earlier binary calculation adds to the geometric check

This paragraph draws a further inference in the present review. The two integral classes and the 18 October result force the integral free rank in degree ten to be exactly two, by the universal coefficient theorem. They also exclude 2-primary torsion in degree nine, since it would increase the mod-two dimension in degree ten. The same Morse pairing over the integers leaves a free chain complex in degrees ten and nine. Its upper kernel is free, and the Euler characteristic gives free rank 273 in degree nine. An odd-order torsion summand in degree nine remains possible on these inputs alone. The archive makes no integral assertion. The separate signed calculation above rules out that remaining possibility.

## Other formulations screened

### Statistical mechanics and supersymmetric fermions

For a hard-core model on $L(G_n)$, a state with $f$ fermions is a matching with $f$ edges. In the cochain description the corresponding simplicial degree is $f-1$. The Witten index is the signed sum over these states, with cancellation between opposite parities. The proposed integral free ranks at ten columns would correspond to $f=10,11$ and index $273-2$. An index cannot distinguish those two sectors.

- Hendrik van Eerten, [*Extensive ground state entropy in supersymmetric lattice models*](https://arxiv.org/abs/cond-mat/0509581), 22 September 2005, [pp. 4–5, equation (6) and transfer description](https://arxiv.org/pdf/cond-mat/0509581#page=4), [Tables 2–3, pp. 7–8](https://arxiv.org/pdf/cond-mat/0509581#page=7). This is the closest signed square-dimer calculation I found. At width three and lengths 3 through 10 its entries are $-26,44,-92,188,-338,572,-818,668$. **Boundary check performed here.** Allowing the extra width edge from row 1 to row 3 and taking the trace of the transfer power reproduces all eight entries exactly, giving the doubly periodic graph $C_3\square C_n$. Open width and an empty-to-empty transfer give $-5,9,-16,31,-55,94,-163,271$. A cylinder also differs. This numerical identification is my check of the table, beyond the paper's description of periodic transfer.
- Alexander Engström, [*Upper bounds on the Witten index for supersymmetric lattice models by discrete Morse theory*, §4, p. 8](https://arxiv.org/pdf/0805.2163#page=8), 14 May 2008, gives a bound involving Fibonacci numbers for even-by-even square dimer lattices. The bound does not calculate the graded groups in question.
- Liza Huijse and Kareljan Schoutens, [*Supersymmetry, lattice fermions, independence complexes and cohomology theory*](https://arxiv.org/pdf/0903.0784#page=7), 4 March 2009, revised 13 October 2009. Pages 7–8 give the correspondence. Their [Theorem 1 on p. 10](https://arxiv.org/pdf/0903.0784#page=10) treats hard-core fermions on square-lattice **vertices** with specified periods. The open line graph required here has triangles at trivalent grid vertices and four-cliques at interior vertices.

### Edge ideals and torsion

Let $K$ be a field and $S$ a polynomial ring with $d=5n-3$ variables, one per edge of $G_n$. For the edge ideal $I(L(G_n))$, [Hochster's formula, as stated by Klee and Stamps, Theorem 2.1, p. 1, 4 April 2015](https://arxiv.org/pdf/1504.00997#page=1), gives

$$
\beta_{d-i-1,d}(S/I(L(G_n)))=\dim_K\widetilde H_i(M(G_n);K).
$$

At $n=10$ the equivalent field-valued targets are $\beta_{37,47}=273$ and $\beta_{36,47}=2$. A regularity bound alone need not establish either full-support number, since homology of proper induced subcomplexes also enters the regularity. An equality over one field alone would leave integral torsion open. This is a translation used to search for equivalent work.

- [Shan, Lu and Wang, p. 1](https://arxiv.org/pdf/2609.02621#page=1), 2 September 2026, revised 17 November 2026, study edge subsets whose matching number is less than a specified $t$. At $t=2$ this allows incident pairs, the opposite condition to disjointness.
- [Limonchenko and Yu, p. 1](https://arxiv.org/pdf/2610.37827#page=1), 27 October 2026, treat three-row generalized chessboards with row and column capacities. Their full board at unit capacities is a complete bipartite graph. Encoding the $3\times10$ grid as an allowed-square board instead uses two parts of size 15 and only 47 allowed squares.
- For torsion after attachment, Bouc's theorem gives $\widetilde H_1(M(K_7);\mathbb Z)=\mathbb Z/3$. [Jonsson, Theorem 4.2 and its base-case proof, pp. 13–15](https://arxiv.org/pdf/1203.5641#page=14), 2012 preprint, is a convenient source. The direct summand $(\mathbb Z/3)^2$ in degree 12 after arbitrary links from the last column follows from the two suspension summands above. The torsion input is classical. I found no earlier application to this particular attachment, and this says nothing about torsion in the unmodified strip.
- The alternative route via extreme Khovanov cohomology uses the independence complex of a Lando graph. [The geometric description, p. 10](https://arxiv.org/pdf/1511.05845#page=10) notes that Lando graphs are bipartite. Thus the present line graph, which has triangles, cannot literally be a Lando graph. This check does not exclude indirect homotopy equivalences.

### Adjacent graph families and finite-state calculations

| Public source | Why the scope differs |
| --- | --- |
| [Okura, Theorems 1.2–1.3, p. 2](https://arxiv.org/pdf/1908.09356#page=2), 25 August 2019 | A genuine precedent for a local suspension rule with other graph structure left in place. The three-row replacement uses a full $P_3\square P_2$ in the graph whose **independence** complex is taken. That subgraph has an induced claw at a middle vertex, impossible in a line graph. |
| [General polygonal line tilings, Definition 12 and Theorem 13, pp. 5–6](https://arxiv.org/pdf/2211.12559#page=5), 22 November 2022, revised 10 March 2023 | A string of cycles glued on disjoint edges, with optional terminal paths. Such a graph has maximum degree at most three. Interior vertices of the target strip have degree four. |
| [Matching Complexes of Outerplanar Graphs, Theorem 2, p. 2](https://arxiv.org/pdf/2411.04601#page=2), 7 November 2024 | The three-by-three subgrid has a subdivision of $K_{2,3}$, using the top and bottom middle vertices joined through the three columns. Hence the target is outside the outerplanar class from length three onward. |
| [Gupta, Sarkar, Sawant and Shukla, Theorem 1.3 and Fig. 1, p. 2](https://arxiv.org/pdf/2403.15298#page=2), 22 March 2024, revised 23 April 2026 | Their categorical product takes a step in **both** coordinates. The Cartesian grid takes a step in just one. |
| [Wang and Li, Theorem 7.1, p. 26](https://arxiv.org/pdf/2610.22082#page=26), 15 October 2026 | The finite-state series counts Morse critical faces of bounded-jump circulant graphs. The paper itself separates critical cells from attaching maps on p. 4. The target here is a nonregular line graph and the proposed series counts homology ranks. |
| [Chandrakar et al., Theorem 1.1, p. 2](https://arxiv.org/pdf/2611.18058#page=2), 13 November 2026 | Their faces must extend to perfect matchings. At 10 columns their formula gives three 4-spheres for the subcomplex. An 11-edge maximal matching in the whole grid cannot be such a face. |

## Public computations and records

**OEIS.** I scanned the [stripped numerical data](https://oeis.org/stripped.gz) with the [sequence names](https://oeis.org/names.gz), using the 31 December 2026 files, whose recorded last-modified times were 06:00:26 and 06:00:06 UTC respectively. There were 403,337 numerical records. The test looked for any eight consecutive values among the first 25 available terms of each test sequence at any offset in the stored prefix of any OEIS sequence. I tested the signed count, its normalized and absolute forms, reduced and ordinary Euler forms, several sign variants, the bottom ranks, the next nonzero diagonal beginning at 10, the second excess diagonal beginning at 20, the total ranks, and selected even and odd subsequences. No match was found for these. Shorter diagnostic strings including the four entries 31, 55, 94, 163 were also absent.

Positive controls were [A033506](https://oeis.org/A033506) for the unsigned count and [A100245](https://oeis.org/A100245) for the row-flattened matching counts. The latter also hits [A100265](https://oeis.org/A100265) through the common $3\times4$ rectangle after exchanging grid directions. This is an exact prefix-data search, with no coverage guarantee for separate b-files, unspecified formulas, transformations or unpublished sequences. The downloadable files change over time. The recorded SHA-256 digests are `002d41dfc6a653bff14b770b235907fa5bb46bf026c0624365ff32173538b0f3` for stripped and `fd292636f9664b2fd2dcaa54c29222a82d9bfbc00349438e1b5c387b0c664aef` for names.

**GitHub.** The [SCOPE 2026 archive](https://github.com/SCOPE-Science/SCOPE2026#readme) contains the following additional small-width records. I checked the reported scopes and record locations, without independently auditing these three implementations.

| Record | Result and limit |
| --- | --- |
| [18 October 2026, nine columns](https://github.com/SCOPE-Science/SCOPE2026/blob/main/failed-attempts/2026/10/18/the-nine-column-grid-matching-complex-is-a-wedge-of-163-eight-sp--ebfafc5fba48/RESULT.md) | Describes 163 eight-spheres by a matching tree. The [original import](https://github.com/SCOPE-Science/SCOPE2026/commit/b09f810d9ab78a65f4627dc8a9dd1338f0aa95c1) is now represented in the failed-attempts area. I would not use this record as an accepted proof. Its status does not invalidate the independent CSS computation. |
| [1 November 2026, eight columns](https://github.com/SCOPE-Science/SCOPE2026/blob/main/2026/11/01/the-matching-complex-of-a-three-by-eight-grid-is-a-wedge-of-94-s--180881aedb42/RESULT.md) | A finite discrete Morse calculation for 94 seven-spheres. |
| [8 November 2026, seven columns](https://github.com/SCOPE-Science/SCOPE2026/blob/main/2026/11/08/the-matching-complex-of-the-three-by-seven-grid-is-a-wedge-of-55--88cca1c89c8d/RESULT.md) | A finite discrete Morse calculation for 55 six-spheres. |

A public search also returned the [project under review](https://github.com/Killuazyt/grid-matching-complexes). Its own files are not independent corroboration. My initial title and repository searches missed the October records on degree-ten homology and on ordinary identity terms embedded in symmetry calculations. The coordinating reviewer located those records. I then read their pinned primary sources and checked their numerical consequences. A result about a fixed set or a quotient may still contain an exact calculation for the original space.

## Search trail and limitations

I used both general web search and the separate full-text arXiv literature search. I followed citations and checked primary texts wherever a hit might plausibly have the same result. Representative queries are listed below to make the coverage testable. Search term groups were also tried separately.

| Route | Representative search strings |
| --- | --- |
| Exact topology and post-publication discussion | `"2609.27366" matching complexes "Conjecture 4.1"`, `"matching complexes" "3 × n" "grid graphs" higher homology`, `"matching complexes" "treewidth" wedge spheres torsion planar graph`, `"matching complex" "3 × 10" grid graph homology sphere` |
| Signed dimer counts | `"monomer-dimer" "generating functions" width dimer density Kong`, `"dimer problem for narrow rectangular arrays" Read formulas`, `"polynomials for dimer statistics" rectangular torus lattices`, `"alternating number of matchings" graph grid`, `"monomer-dimer" "negative activity" rectangular lattice width 3` |
| Fermion models | `"checkerboard lattice" "Witten index" hard-core fermions`, `"square dimer lattice" "Witten index" free open boundaries`, `"line graph" "Witten index" hard-core fermions square lattice cohomology` |
| Topological mechanisms | `"cross-cycles" independence complexes higher matching complex spheres`, `"independence complex" "maximal simplex" "wedge" induced matching`, `"antiprism" "independence complex" C8`, `"matching complexes" "3-torsion" graph extension wedge copies`, `"independence complex" "transfer matrix" "homology" grid graded series` |
| Algebra, knots and games | `"regularity" "line graph" "grid" edge ideal`, `"36,47" "37,47" "Betti numbers" graph grid`, `"matching complex" "bipartite" "rook" banded matrices`, `"matching complex" "grid graph" Khovanov Lando`, `"Domineering" "legal complex" "grid" homology` |
| Numerical signatures | `"1,1,2,5,9,16,31,55,94,163,271"`, `"1,1,2,5,9,16,31,55,94,163,273"`, `"271, 432, 673, 993, 1346, 1605"`, `"grid matching" "n=17" "320" homology` |
| Public code and records | GitHub public repository search for `"matching complexes" homotopy in:readme`, `"matching complex" homology in:readme`, `"2609.27366" in:readme`, and public commit search for `"matching complexes" "grid"`, `"3xn" "matching complex"` and `"2609.27366"`. I checked targeted repository files and searched the open web for GitHub, MathOverflow, Math Stack Exchange, Zenodo and SciRate hits. |
| Follow-up on SCOPE | `"degree-ten mod-two homology" "grid" "integral"`, `"c4be8d96c6fd" "grid" "integral"`, `"47,177,097" "matching complexes"`, `"2609.27366" "273" grid homology`. These broad engines did not reliably return even the known records. I checked identified files directly at the pinned GitHub revision. |
| Other languages | `"网格图" "匹配复形" 同伦`, `"格子グラフ" "マッチング複体"`, `격자 그래프 매칭 복체` |

The local review includes four further standard-library scripts. `certificates.py` reads the two archived binary matrices and computes column ranks over the two-element field. `scan.py` compares direct signed and unsigned transfer with the free-boundary rational function and searches local copies of the two OEIS exports. `boundaries.py` distinguishes the four cylindrical, periodic and open choices using width-three masks. `tiles.py` generates simple grid paths and 8-cycles, recursively covers the first unused vertex, and tests the distinguished facets by independence of their uncovered vertices. These are checks performed for this review. They are not evidence of prior publication.

Indexing gaps matter. A search for a phrase may miss the formula printed as mathematical notation, and a full-text engine may omit an entire recent preprint. Public repository and commit searches are limited by indexing and access to particular branches. GitHub applied a temporary secondary limit during this search. I resumed later and read the relevant records directly. Private computations, oral proofs, inaccessible proceedings and unpublished work remain outside these observations. A negative search cannot establish worldwide priority. The most direct overlaps are the 1982 enumerator, the explicit October sign computation, and the October disproof with both mod-two dimensions. The remaining distinctions concern integral torsion, a geometric splitting and the proposed all-length graded and homotopy results.
