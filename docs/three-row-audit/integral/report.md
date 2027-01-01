# Prior art for integral homology of three-row strips with fixed attachments

Independent AI literature check, 1 January 2027 UTC

*Editorial note.* The comparison uses the supplied preliminary bound. See the [updated arithmetic](../exterior.md) for the sharper constant in the manuscript.

## Finding

I found no independent source that states the full fixed-attachment result or gives it by specialization of a more general theorem. There is strong prior art for several steps. In particular, established theory already gives a common torsion annihilator for all six groups at each **fixed** homological degree. It also gives the affine growth law for a two-variable graded module as soon as the required module structure and finite generation are established. The case for originality rests on the construction and control of the boundary states as the homological degree grows.

This search has the limits stated below. It cannot establish global priority or verify the underlying strip decomposition. I treated the supplied statements and the project's open-grid calculation as inputs. I excluded other results of the same project from independent evidence.

## Precise comparison

Fix finite attachments $\mathcal D\subseteq\mathcal D'$ to the three vertices in the **last** column of the Cartesian grid $P_3\square P_n$. The exterior graph and the pattern of joining edges are independent of $n$. Write $A_n\subseteq B_n$ for the resulting matching complexes. In degree $i=n+j-1$, the six groups under review are the reduced homology of each space, the relative homology of the pair, and the kernel, image and cokernel of the inclusion on reduced homology. There is one inclusion map.

The proposed common denominator for the series in $x^nt^j$ is

$$
D(x,t)=Q(x)-tR(x),\qquad
Q(x)=\big((1-x)(1-x^3)\big)^3(1-x-x^3),
$$

$$
R(x)=2x^{10}(1+x+x^2+4x^3+5x^4+3x^5+x^6).
$$

There are three distinct assertions to test.

* Over any field, and for lengths over $\mathbb Z/p^a$, the numerator has $x$-degree at most $3M+18$ and $3aM+18$, respectively. Here $M$ counts all exterior matchings for the larger attachment, including the empty one. The field bound also limits the length needed to detect each torsion prime of the absolute or relative groups.
* One positive integer depending on the fixed pair annihilates all integral torsion for **every** $n$ and **every** $i$. An upper bound on the number of possible primes alone does not prove this.
* The series for the integral free ranks and for each elementary divisor multiplicity have denominators dividing $D$. Only finitely many types of elementary divisor occur. The stated field numerator bound does not by itself cover elementary divisor counts of the integral map groups.

## Closest general theorems

### Graph minors and quivers

**Ai, Ramos and Shi** prove finite generation for each $i,d$ and an annihilator $b_i$ independent of the graph and capacity $d$. The argument in their broader Corollary 3.4 still fixes $i$. Their Question 8.1 concerns effective bounds on the degree-dependent integers. The joint version matters because the first version had a different author list. [Version history](https://arxiv.org/abs/2611.27657v2), [Theorems 1.6 and 1.7, p. 4](https://arxiv.org/pdf/2611.27657v2#page=4), [Corollary 3.4, p. 13](https://arxiv.org/pdf/2611.27657v2#page=13), [Proposition 5.2, p. 17](https://arxiv.org/pdf/2611.27657v2#page=17), [Question 8.1, p. 25](https://arxiv.org/pdf/2611.27657v2#page=25).

Taking $d=1$ gives a uniform bound in $n$ for each ordinary degree of the absolute groups. The sequence $i=n+j-1$ passes through infinitely many degrees even with $j=0$. No finite common multiple of the resulting $b_i$ follows from that statement. Moreover, the original functorial maps preserve ordinary degree. They do not identify degree $i$ at length $n$ with degree $i+1$ at length $n+1$.

**Miyata and Ramos** earlier obtained a bound for fixed $i,d,g$. Their graph genus is the first Betti number. The bare strip has $3n$ vertices and $5n-3$ edges, hence cycle rank $2n-2$. Adding exterior edges cannot lower it. Planarity of the bare grid therefore does not satisfy this bounded-genus hypothesis. [Theorem 4.3 and Corollary 4.4, pp. 22–23](https://arxiv.org/pdf/2012.01679v2#page=22).

**Caputi, Collari and Ramos** compare multipath complexes with bipartite matching complexes. Their torsion bound fixes both $i$ and $g$. A separate discussion of algebraic Hilbert series concerns trees. [Theorem 1.2, p. 2](https://arxiv.org/pdf/2401.01248v1#page=2), [Proposition 4.7, p. 11 and Question 4.14, p. 12](https://arxiv.org/pdf/2401.01248v1#page=11). In the related work of **Ramos**, Theorem 1 sums over planar rooted trees indexed by Dyck paths and gives algebraicity. That indexing and conclusion both differ from the present recurrence. [Theorem 1, pp. 2–3](https://arxiv.org/pdf/2007.05669v1#page=2).

### A stronger fixed-degree specialization

The following argument is my deduction from **Sam and Snowden**, whose Theorems 4.3.2 and 7.1.2 give Noetherianity for representations of ordered finite sets and increasing injections (OI) over $\mathbb Z$. Their Theorem 6.3.2 supplies a language-based Hilbert series theorem under additional structural hypotheses. [Theorem 4.3.2, p. 13](https://arxiv.org/pdf/1409.1670v3#page=13), [Theorem 6.3.2, p. 20](https://arxiv.org/pdf/1409.1670v3#page=20), [Theorem 7.1.2, p. 21](https://arxiv.org/pdf/1409.1670v3#page=21).

For an increasing injection $f:[n]\to[m]$, send each vertical edge in column $a$ to the corresponding edge in column $f(a)$. Send a horizontal edge from $a$ to $a+1$ to the edge from $f(a)$ to $f(a)+1$ in the same row. Keep the exterior edges fixed by name, moving their grid endpoints to column $m$. These are injections on edge sets. They compose and preserve matchings. Indeed, if two grid edges acquire a common endpoint, strict increase forces their old column positions to have already allowed the same intersection. A grid edge can meet a joining edge at column $m$ only if it already reached column $n$ in that row.

A matching of size $s$ uses at most $2s$ grid columns. Retain those columns and the terminal column, compress in order, and recover the face by the corresponding injection. The two endpoints of every chosen horizontal edge stay consecutive. This gives finite generation of each chain group in widths at most $2s+1$. One may put zero modules at width zero. The construction respects both attachments, inclusion and quotient. For fixed $i$, Noetherianity now gives finite generation for all six homology groups as functors and for their integral torsion subfunctors. Taking a common multiple of generator orders yields one annihilator in that degree.

This is a genuine consequence available from earlier theory. Its width estimate grows with $s$. In fact, a finitely generated ordinary ordered-injection module over a field has dimension at most a polynomial in width, since a generator in width $r$ has at most $\binom nr$ images in width $n$. Even the open-grid $j=0$ series in the supplied formula has a pole at the positive root of $1-x-x^3$ inside the unit disk. Thus the same finite-generation argument cannot simply be applied in the shifted degree.

**Nagel** proves rationality for graded modules over specified polynomial OI-algebras and eventual polynomiality in each fixed internal degree. His Betti-table statement also fixes a homological index. Reinterpreting the excess $j$ as that fixed internal degree would still imply polynomial growth, contradicting the open-grid example. [Theorems 1.1 and 1.2, pp. 2–3](https://arxiv.org/pdf/2006.13083v1#page=2), [Theorem 5.18, p. 30](https://arxiv.org/pdf/2006.13083v1#page=30), [Theorem 6.5, p. 34](https://arxiv.org/pdf/2006.13083v1#page=34).

## Where the existing machinery already suffices

**Kernel propagation.** The right filtration of Carlsson and de Silva propagates a subspace by direct image along a forward arrow and by inverse image along a backward arrow. Two such steps give exactly $K\mapsto b^{-1}(aK)$ over a field. Their diamond results connect this calculation to Mayer–Vietoris. [Definition 3.1, p. 10](https://arxiv.org/pdf/0812.0197v1#page=10), [Theorems 5.6 and 5.9, pp. 26–29](https://arxiv.org/pdf/0812.0197v1#page=26). Fersztand, Nanda and Tillmann also treat periodic zigzags over fields via lifts of affine quiver representations. [Theorem B and §6](https://arxiv.org/pdf/2211.07553v2#page=4).

The direct-image and inverse-image formula works over finite-length modules by elementary exactness. An order-preserving update need not start an increasing sequence. The extra ingredient here is a proof of $K_0\subseteq F(K_0)$ for each exceptional starting piece, including after taking a quotient for an attachment pair. Once this is known, finite length gives the stabilization bound. This distinction matters for the explicit numerator estimate.

**Polynomial-ring actions.** An, Drummond-Cole and Knudsen already use commuting stabilization maps and a finitely generated integral chain model to pass from a topological family to eventual polynomial growth. Their objects are configurations of a growing number of particles on a **fixed graph**. [Theorems 1.1–1.2, pp. 2–3](https://arxiv.org/pdf/1806.05585v3#page=2), [Theorem 2.10 and its consequence, pp. 11–12](https://arxiv.org/pdf/1806.05585v3#page=11).

Once the two compatible degree-one actions and finite generation of normalized terminal chains are established, standard module theory applies. A finitely generated graded $\mathbb Z[u,v]$-module $N$ has a finitely generated integer-torsion submodule. One common multiple of the orders of its generators kills it. The same reasoning applies to homology, relative homology and kernels, images and cokernels of module maps. The finiteness of the list of normalized degrees is essential for one integer to work everywhere. [Stacks Project, Lemmas 10.31.1, 10.31.3 and 10.31.4](https://stacks.math.columbia.edu/tag/00FM).

Over a field the Hilbert function in the added-segment grading is eventually affine. The same holds for finite coefficient lengths under the analogous finite-generation hypothesis. Fornasiero's Theorem 5.1 directly gives denominator $(1-z)^2$ for two degree-one variables and a length function finite on each graded piece. [Theorem 5.1, p. 11](https://arxiv.org/pdf/2102.04917v5#page=11), [Stacks Project, Proposition 10.58.7](https://stacks.math.columbia.edu/tag/00K1). Apply this to $N\otimes\mathbb Q$ and to $p^{a-1}N/p^aN$ over $\mathbb F_p$. In each grade the dimension of the latter is the free rank plus the number of cyclic $p$-primary factors of order at least $p^a$. Taking successive differences isolates the exact orders.

Two deductions still require specific information about the strip.

1. Affine laws separately for $k=3q+r$ give denominator $(1-x^3)^2$. To obtain $L=(1-x)(1-x^3)$ one needs equal slopes across the three residues. Indeed, the coefficients of $(1-x^3)W$ are eventually those three slopes in turn. Multiplication by $1-x$ kills this tail exactly when all three agree. A common interior up to a bounded number of cells, and compatible comparison maps for integral subquotients, are substantive inputs.
2. The assembly of the terminal series uses the same return weights for every attachment. Once the part without returns has denominator dividing $Q$ and the return series is $tR/Q$, summing its powers yields $D$. The transfer identity itself is elementary. Showing that every allowed attachment and relative quotient leaves those returns unchanged is specific to the reduction.

**A check against an overbroad inference.** Repeated local blocks and a fixed set of possible primes alone cannot imply bounded exponent. The abelian group on $v_0,\ldots,v_m$ with relations $v_{r+1}=2v_r$ and $v_m=0$ is $\mathbb Z/2^m$. This is an illustrative presentation, with no claim that it comes from a grid. It explains why the two compatible extensions at the ends need justification.

## Which of the six conclusions are formal?

Write $A,B,C$ for the series in length and excess degree for the source, target and relative homology. Let $U$ count the image of the inclusion in the same grading, using dimension or additive length. The long exact sequence gives, coefficientwise in $x$,

$$
(1+t)U=B+tA-C.
$$

Consequently a common denominator $D$ and the same $x$-degree bound for $A,B,C$ suffice for image, kernel and cokernel. After multiplication by $D$, the right side vanishes at $t=-1$ coefficientwise, so division by $1+t$ stays polynomial. Kernel and cokernel are obtained by subtraction. Integral free ranks follow by rationalization. [Hatcher, Theorem 2.16 and the reduced pair sequence](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf#page=21).

The common annihilator also passes automatically from the three integral homology groups to the other three. The kernel is a subgroup of the source, the image is a subgroup of the target and the cokernel injects into the relative group. In particular all primes in the map groups are among those detected in the three homology groups. This does not give a first occurrence bound **within each map group**.

For the absolute and relative groups the universal coefficient theorem for free chain complexes gives the usual identity $(1+t)T_a=F_a-F_{a-1}-F_{\mathbb Q}$ for the count $T_a$ of factors of order at least $p^a$ in the $p$-primary part. Here $F_a$ uses coefficient length over $\mathbb Z/p^a$ and $F_0=0$. [Hatcher, Theorem 3A.3](https://pi.math.cornell.edu/~hatcher/AT/ATch3.4.pdf#page=4). This step should be distinguished from the integral map calculation. For example, multiplication by $p$ on $\mathbb Z$ has zero integral kernel and a one-dimensional kernel after reduction modulo $p$. Exact elementary divisor counts for the integral map groups require control of those groups themselves, as supplied by module maps in the proposed argument.

### A special case that follows immediately from the open-grid calculation

Suppose both joining sets are empty. The two exterior graphs can still be arbitrary. Grading augmented chains by the size of a matching identifies the chain complex of each disjoint union with the tensor product of the strip and exterior complexes. Under the supplied open-grid theorem, the strip has free integral homology. Its finite free chain complex therefore splits up to chain homotopy as its graded homology with zero differential. Choose that splitting once on the strip factor. Tensoring it with the exterior inclusion or its quotient preserves the same comparison on both sides.

Consequently all six groups are direct sums of shifted copies of the corresponding groups of the fixed exterior pair. For any additive statistic under direct sums, write $W(t)$ for the fixed exterior polynomial in size grading, with exponent $r$ in homological degree $r-1$. Its strip series is $(P/D-1)W(t)$, using the open-grid formula with the artificial constant term removed. One common annihilator for the exterior groups suffices. This deduction uses a result of the same project. It isolates the role of actual joining edges in the proposed extension.

## Direct graph precedents and near misses

| Source | What the source actually covers | Consequence for the comparison |
|---|---|---|
| [Chauhan, Sharma and Shukla, Theorems 1.2–1.3 and Corollary 1.4](https://arxiv.org/pdf/2609.27366v1#page=2), [Table 1 and Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22) | Low-degree and top-degree vanishing, nonvanishing in degree $n-1$, connectivity and small values for the ordinary open strip. | Essential overlap in the bare case. No all-degree generating function for general exterior graphs. |
| [Goyal, Shukla and Singh, corrigendum, p. 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27), [withdrawal record](https://arxiv.org/abs/2106.09915v2) | An earlier proposed recurrence for the bare grid relied on inclusions of independence complexes that need not exist for non-induced subgraphs. | A historical attempt, retracted by the authors. It cannot supply the compatible relative maps. |
| [Matsushita, Theorem 1.2 and the specialization on p. 3](https://arxiv.org/pdf/1812.11000v2#page=2) | Wedge recurrences for a family including the line graphs of two-row grids. | All-length sphere recurrences have prior examples. The parameter in this family does not simply give the line graph of a three-row grid. |
| [Kotek and Makowsky, §6.2 and Theorem 30](https://arxiv.org/pdf/1309.4020v1#page=15) | The matching polynomial is among the monadic second-order graph polynomials. Under the indicated bounded operations a finite vector of such polynomials transforms by matrices. | Repeated operations can already give a common denominator for weighted **face counts** with varying initial data. This covers signed specializations. Applying the theorem to homology would require another argument identifying nullities of boundary matrices or their analogues with admissible graph polynomials. |
| [SCOPE, 11 October, finding on orthogonal reflections](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md) | Rational series for alternating Lefschetz numbers at all lengths. | These can lose entire pairs of adjacent homology degrees, and over $\mathbb Q$ lose torsion. |
| [SCOPE, 18 October, reflection-folded strips, finding and limitations](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/reflection-folded-matching-complexes-of-graph-strips--7a0d34eef0d9/RESULT.md) | For a finite simple base graph with at least one edge and $k\ge2$, the reflection-fixed space at length $2k$ is the matching complex of the half-strip of length $k$ with one leaf per terminal vertex. | Setting the base graph to $P_3$ gives this attachment for every $k\ge2$. The source identifies the space and explicitly leaves the general homotopy type of that smaller complex open. |
| [SCOPE, 18 October, degree-ten computation](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md) | The open $3\times 10$ grid has mod-two Betti numbers $273,2$ in degrees $9,10$. | A direct finite precedent that refutes the single-degree conjecture. It leaves integral torsion undecided. |
| [SCOPE, 17 November, six edge orbits](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/17/six-edge-orbit-homotopy-responses-of-the-3-times4-grid-matching--374b91241af5/RESULT.md), [22 November, single-site deletions](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/22/complete-single-site-deletion-homotopy-profiles-for-three-row-gr--090b1a3eca9b/RESULT.md) | Split injectivity and integral cokernel ranks for one-edge deletion inclusions at width four. Related single-site homotopy calculations at widths four to six. | The end-column cases are genuine finite examples of boundary modifications. There is no recurrence over all lengths in these findings. |
| [SCOPE, 11 October, Möbius ladder inclusion](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/an-index-four-inclusion-between-m-bius-ladder-matching-complexes--918c45635d4f/RESULT.md) | An inclusion from the perfect-matching subcomplex to the ordinary matching complex of one ten-vertex graph has cokernel and relative group $(\mathbb Z/2)^2$ in degree two. | Explicit integral invariant factors of natural matching-complex maps have prior examples. This map and family differ from the fixed attachment pair. |

## What happens when the exterior graph varies?

Jonsson's earlier paper proves results for particular primes, including $5,7,11,13$. The general odd-prime assertion appears as a conjecture in that paper. [Theorems 1–3, pp. 3–4](https://arxiv.org/pdf/1203.5658v2#page=3), [Conjecture 1.9, p. 9](https://arxiv.org/pdf/1203.5658v2#page=9). A different earlier route to arbitrary torsion, realization up to suspension by independence complexes of planar graphs or graphs of maximum degree three, does not require the resulting graph to be a line graph. This stops a direct transfer to ordinary matching complexes. [Barmak, Theorems 7.3 and 7.5, pp. 19–20](https://arxiv.org/pdf/1007.0418v1#page=19).

Renji Karasuma's preprints deposited on 25 December 2026 give an external source for unbounded primes. Theorem B on Jonsson's conjectures asserts that every odd prime occurs in some complete-graph matching complex. The companion paper treats complete and complete bipartite graphs in Theorems B and C. I checked these statements in the author's deposited TeX sources without verifying the proofs or running associated software. [Theorem B of the first preprint](https://zenodo.org/records/25630166), [Theorems B and C of the companion](https://zenodo.org/records/25632758).

Conditional on Karasuma's Theorem B, even $n=1$ rules out one annihilator independent of **all** attachments. With no joining edges and $H=K_m$, the matching complex of $P_3\sqcup K_m$ is the join of $S^0$ with the matching complex of $K_m$, hence a suspension. This is an immediate scope check, with no originality claim. The project's separate work on planar universality is excluded from the external comparison. I found no earlier independent proof of unbounded primes for ordinary graph matching complexes in the material checked. This search does not settle the priority of that separate question.

## A sharpness check on the proposed denominator

This is an algebraic observation conditional on the supplied open-grid formula. The empty attachment gives the rank series $P(x)/D(x,t)-1$ for $n\ge1$, with $P$ a nonzero polynomial in $x$ alone. Put $r=R/(2x^{10})$. Its remainders modulo $1-x$, $1+x+x^2$ and $1-x-x^3$ are respectively $16$, $2(x+1)$ and $3(x+1)$. Thus $\gcd(Q,R)=1$ over $\mathbb Q[x]$. Any common divisor of $P(x)$ and $D$ must depend only on $x$ and divide both $Q$ and $R$. The same applies to $P-D$ and $D$. The bare series therefore already requires $D$ as its reduced denominator. A common denominator for the entire family must be a multiple of $D$, even if some individual statistics vanish identically. This sharpness check is a consequence of the open formula and is not separate evidence of priority.

## Search coverage and limits

The search used web and arXiv full-text retrieval, the public arXiv API, OpenAlex, Crossref, DataCite, Zenodo and public GitHub records. Query families combined *matching complexes*, *three-row grid*, *graph strips*, *boundary attachments*, *torsion*, *annihilator*, *bounded treewidth*, *graph minors*, *OI-modules*, *Betti numbers*, *Hilbert series*, *linear recurrences*, *transfer matrices*, *zigzag persistence* and *periodic quivers*. Searches also used *independence complexes* and *line graphs* to detect equivalent formulations. The metadata catalogs and registries served as discovery aids. The comparisons above use the source statements themselves.

The GitHub connector returned no results for a known SCOPE query, and a recursive top-level public tree response was truncated. I therefore checked the September subtree and October and November day directories separately and read selected relevant reports from [the public snapshot](https://github.com/SCOPE-Science/SCOPE2026/tree/213b68b61c092f4355816dd0f2f5120641e70332/2026). The latest dated directory there was 22 November 2026. This was a search of directory names followed by targeted reading, with no assurance of coverage for other repositories, later snapshots or material whose title obscures its relevance. These records are public findings with their own [review policy](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/README.md).

The general web reader could not open the Zenodo landing pages or Hatcher's combined PDF. The Zenodo records were accessible directly and the public API supplied the original deposits. Cornell served the separate chapters. The unauthenticated Zenodo API limited page size to 25. Larger DataCite requests timed out and a smaller request succeeded. The searches did not exhaust subscription databases, all languages, unpublished manuscripts or unindexed work. Absence from these searches cannot establish global priority.

## Suggested scope of a novelty claim

A defensible formulation is that the fixed-pair result supplies **a degree-independent torsion bound and a single explicit bivariate denominator for integral invariant counts, including the inclusion and relative groups, over all strip lengths**. Attribute the graded-module and filtration arguments to their existing theoretical settings. Emphasize the compatible boundary reductions, the two commuting extensions of the normalized families, control of exceptional ends and comparison across residues. Present the extra field statistics and the inherited map annihilator as consequences.
