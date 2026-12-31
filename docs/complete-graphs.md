# Source comparison for complete graphs

Checked 31 December 2026 UTC. Write $M_n=M(K_n)$,
$\nu_n=\lceil(n-4)/3\rceil$ and
$b_n=\dim_{\mathbb F_3}\widetilde H_{\nu_n}(M_n;\mathbb F_3)$.
This question arose from trying to detect classes
[under inclusion of a grid in its complete graph](../research/proofs/detection.md).
The rank calculation and the three-row homotopy theorem are logically
independent.

## Published sources

* John Shareshian and Michelle L. Wachs, [*Torsion in the matching
  complex and chessboard complex*](https://doi.org/10.1016/j.aim.2006.10.014),
  Advances in Mathematics **212** (2007), 525–570.
  We use the numbering in [arXiv v1](https://arxiv.org/abs/math/0409054v1),
  Theorems 1.1 and 1.6 and Lemmas 2.5 and 4.1. Their [§10](https://arxiv.org/pdf/math/0409054#page=44)
  discusses the ranks and the gap between their estimates. The
  generation lemmas are over the integers.
* Jakob Jonsson, [*Exact sequences for the homology of the matching
  complex*](https://doi.org/10.1016/j.jcta.2008.03.001), JCTA **115**
  (2008), 1504–1526. [Theorem 4.2](https://arxiv.org/pdf/1203.5641#page=13)
  records Bouc's cyclic group for $n\equiv1$ and $n\ge7$.
  [Theorems 5.14 and 5.15](https://arxiv.org/pdf/1203.5641#page=26)
  give polynomial bounds. With $n=2k+1+3r$, $d=k-1+r$ the bound
  has degree $3k$ in $r$. The two nonconstant bottom lines are $k=1$
  ($3r+3$) and $k=2$ ($3r+5$). For example, the bound on $b_{15}$
  is 201, compared with the known exact value 92.
* Jakob Jonsson, [*Five-torsion in the homology of the matching
  complex on 14 vertices*](https://doi.org/10.1007/s10801-008-0123-6),
  J. Algebraic Combin. **29** (2009), 81–90.
  [Theorem 1.2](https://arxiv.org/pdf/1203.5650#page=3) gives a finite
  group of exponent divisible by 15.
* Jakob Jonsson, [*More torsion in the homology of the matching
  complex*](https://doi.org/10.1080/10586458.2010.10390629),
  Experimental Mathematics **19** (2010), 363–383. We use
  [arXiv v2](https://arxiv.org/abs/1203.5658v2), Theorem 1(i) and
  Theorem 4(ii)–(iii). The two prime ranks at 14 and the rank 92 at 15
  were already computed. Table 1 and the paragraph after Theorem 4
  specify the caveats on the integral groups. Signed group actions
  for computations are also in that paper. Conjecture 1.3 in this
  version varies $k$ at $r=2$, a different direction from fixing $k$.
* Serguei Norine, Robin Thomas and Hein van der Holst,
  [*On 2-cycles of graphs*](https://arxiv.org/abs/1711.04232v5)
  (v5, December 2022, [journal version](https://www.sciencedirect.com/science/article/pii/S0095895623000473)).
  See §1 on skew 2-cycles and generation by special types of cycles.
  The [short presentation](../research/lemmas/skew-cycles.md) works
  directly with complete graphs over fields of odd characteristic.

## Close overlap with the December 2026 deposits

These documents came to our attention through the OpenAlex citing
records after the flow formulas and filling were developed. The
mathematical overlap matters irrespective of that chronology. We read
the deposited papers. We have not rerun their Lean developments.
They are preprints, and our arguments do not require their correctness.

**Renji Karasuma, [*Torsion in the homology of the matching complex*](https://doi.org/10.5281/zenodo.25630166),
25 December 2026, v1.0.** This paper addresses Jonsson's Conjectures
1.3 and 1.6–1.9. Its [§16, p. 57](https://zenodo.org/records/25630166/files/jonsson_conjectures_1_3_and_1_6_to_1_9.pdf#page=57)
distinguishes the elementary-group assertion from determination of the
ranks. Several key ingredients in our calculation already occur there.

* His cuts are our projections $\rho_e$, and his forks are differences of
  incident edges. Sections 6–7 discuss how they interact. In particular
  Proposition 6.8(c) and Theorem 6.2 imply the single-cut injectivity used
  in the two stable ranges. To check the substitution, write
  $(K,R)$ for his level, with $n=2K+1+3R$ and homology degree $K-1+R$.
  His $Q(K,R)$ is the common kernel of the edge cuts. The proposition
  gives $Q=0$ for $3\nmid K$ under the stated fork-generation
  hypothesis at $(K+1,R-2)$. For $n=3s$ this is $(2,s-3)$, covered
  for $s\ge4$. For $n=3r+5$ it is $(3,r-2)$, covered for $r\ge4$.
  In the latter case the next cut is on $3(r+1)$ vertices. These
  integral injections also give injections over $\mathbb F_3$ in
  these ranges, since all the bottom groups in question are elementary
  3-groups and have vanishing homology below. This argument does not
  supply the 14-vertex resolution.
* [Corollary 8.4 and Lemma 8.8](https://zenodo.org/records/25630166/files/jonsson_conjectures_1_3_and_1_6_to_1_9.pdf#page=30)
  contain triangle-pair generation of the skew flow space and spanning
  of triangle flows by pentagons, respectively. The FI-module bound in
  Corollary 8.4(b) is also relevant to the support size of relations.
  Section 10 gives a much more general filtration by symbols.
  These results make an alternative route to the stable rank formulas
  available by combining cut injectivity with the image and dimension
  calculations here.
* The [proof in this repository](../research/proofs/complete-bottom.md)
  gives the two explicit polynomials and the actual modules of constant
  divergence flows and arrays. The proof uses finite base dimensions,
  explicit six- and seven-point relations and common complementary
  products. It does not use the fork-generation theorem in higher
  homological degrees. We do not claim priority for cuts, their stable
  injectivity, the flow approach or the generation statements.

**Renji Karasuma, [*Universal Odd-Primary Torsion in Matching Complexes,
Linear-Size Chessboard Complexes, and Applications*](https://doi.org/10.5281/zenodo.25632758),
25 December 2026, v1.0.** [Corollary 3.3(2), p. 10](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=10)
identifies the 5-primary group at 14 as elementary of rank 233, and gives
its module $D^{(6,4,4)}$. The [integer certificate](../research/proofs/complete-fourteen.md)
provides a different check of its exponent. It also rules out higher
powers of three and every other prime. The certificate gives no
5-primary module identification.

**Renji Karasuma, [*An Element of Order Nine in the Thirteenth Homology
of the Matching Complex $M_{34}$*](https://doi.org/10.5281/zenodo.25493288),
21 December 2026.** The degree is above the bottom dimension 10.
This result is compatible with the bottom calculation. Nothing here
excludes higher torsion in other degrees.

## Search coverage and limits

In addition to the search for [rectangular grids](rectangular-literature.md),
the search included matching complex, bottom homology, elementary group,
3-rank, 5-rank, exponent, Bouc, Jonsson, disjoint cycle pairs and the
specific ranks 56, 92, 233 and 2,157 in web and full-text searches.
The [zbMATH title query](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22matching+complex%22&results_per_page=100)
identified the earlier journal articles. The OpenAlex citing-work
queries for [Shareshian–Wachs](https://api.openalex.org/works?select=title,doi,publication_date&per_page=100&filter=cites:W2139771308),
[Exact sequences](https://api.openalex.org/works?select=title,doi,publication_date&per_page=100&filter=cites:W2160889635),
[Five-torsion](https://api.openalex.org/works?select=title,doi,publication_date&per_page=100&filter=cites:W2014025705)
and [More torsion](https://api.openalex.org/works?select=title,doi,publication_date&per_page=100&filter=cites:W2087202577)
returned 65, 12, 10 and 14 records respectively, with overlaps.
A [2026 title query](https://api.openalex.org/works?filter=title.search%3Amatching+complex%2Cfrom_publication_date%3A2026-01-01&select=title%2Cdoi%2Cpublication_date&per_page=150)
also returned the deposits. The journal and repository versions of a
work can have different citation coverage.

Some DataCite queries timed out, and general search did not surface
the December preprints at first. A similarly titled
[paper of Bate, Everitt, Ford and Ramos](https://arxiv.org/abs/2312.13750)
concerns the complete hypergraph. We found no explicit display of both
rank polynomials or proof of the full 14-point exponent in the sources
examined. This is a limited search result. In particular it cannot
separate priority for a formula from priority for results implying it.

## Update on the second proof

The [subsequent cut calculation](../research/proofs/complete-cuts.md)
uses the chain homotopy of Karasuma's Lemma 2.2 and the argument
of his Proposition 6.8(c) in the one-cut bottom case. In particular
the cut method has a direct predecessor. Squaring and summing the
transposition operators gives injectivity over characteristic
three at $n\equiv2\bmod3$ in **every** degree. The new route
to the bottom mod-three formulas uses this together with the
image calculations and does not require the general fork-generation
theorem or either finite base dimension. For fourteen vertices the
five-point identity and the cross terms at a partition into five
and nine give annihilation by 15 without a matrix calculation.
The published 5-rank still suffices to specify the group.

A further search on 31 December 2026 UTC used transposition sums,
Jucys, Karasuma, common cuts, the 14-point exponent, matching
complexes, Zenodo and torsion. No new priority conclusion follows.
The explicit filling, its independent rank checks and the first
finite-base argument remain available.
