# Priority audit of the matching complexes of open three-row grids

[Review index](../README.md) · Internal AI report on [revision ade4516](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper)

**Independent source review, 31 December 2026 UTC.** The object is the simplicial complex $X_n=\mathcal M(P_3\square P_n)=\operatorname{Ind}(L(P_3\square P_n))$ of all matchings of the rectangular Cartesian grid with free ends. The comparison is against the dated manuscript *Matching complexes of three-row grids*. This audit addresses priority. Mathematical validation of the manuscript, conditions of independent discovery and human authorship are separate questions.

## Verdict

**An earlier public record explicitly refutes Conjecture 4.1 at ten columns.** SCOPE's [18 October 2026 finding, lines 3–13](https://github.com/SCOPE-Science/SCOPE2026/blob/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13) reports the complete reduced homology over $\mathbb F_2$, with ranks 273 and 2 in degrees 9 and 10, and expressly says this refutes Chauhan, Sharma and Shukla. Together with the conjecture authors' through-nine result, it also identifies the least counterexample. An [11 October 2026 record, lines 72–85](https://github.com/SCOPE-Science/SCOPE2026/blob/05d523736cab04f0fb546f410808cf1b98c5d20e/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85) had already supplied the $-320$ numerical obstruction at 17. These records rule out claiming a first public disproof or the first known failure at ten as a new discovery of this manuscript.

| Claim | Earlier evidence | Assessment for the manuscript |
|---|---|---|
| A single common sphere dimension fails at 10 | SCOPE, 18 October. The original commit describes the contradiction explicitly | Already public |
| Ranks 273 and 2 at 10 over $\mathbb F_2$ | SCOPE's two binary Morse matrices | Already public |
| Signed Euler series and the obstruction at 17 | Read's 1982 specialization, SCOPE's two 11 October records | Prior series and prior numerical value. The manuscript may give another derivation |
| Integral ranks and the actual wedge $273S^9\vee 2S^{10}$ at 10 | The mod-two record disclaims these stronger conclusions | No earlier proof located in this search |
| Positive ranks throughout $n-1,\ldots,n-1+\lfloor n/10\rfloor$, explicit graded generating function and actual wedge for every $n$ | A retracted 2021 proposal used $\lfloor n/9\rfloor$. Related records below give narrower statements | No earlier valid classification located in this search |

A defensible framing is that the proposed theorem extends the known finite-field counterexample to a graded integral and homotopy classification for all lengths, conditional on correctness. Acknowledge the finite counterexample and the signed obstruction prominently. A global priority claim for the stronger classification exceeds the evidence. The term *first failure* is unambiguous if explicitly defined as the least integer $n$, with the earlier calculation cited.

## The decisive records and why they matter

### Ten columns

[SCOPE-20261018-c4be8d96c6fd](https://github.com/SCOPE-Science/SCOPE2026/commit/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be) was introduced in the repository at **2026-10-18 19:08:58 UTC**. The [original result](https://github.com/SCOPE-Science/SCOPE2026/blob/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md) explicitly takes $P_3\square P_{10}$ with 30 vertices, 47 edges and all matchings including the augmented empty face. Lines 3–13 state precisely the two ranks and the counterexample. Lines 19–32 describe a finite acyclic matching, and [lines 37–41](https://github.com/SCOPE-Science/SCOPE2026/blob/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L37-L41) limit the result to width ten and coefficients modulo two. The original import diff already contains the disproof. Its [subsequent review](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/INDEPENDENT_AUDIT_2026-10-23.md) carries 23 October in its filename. The [review commit](https://github.com/SCOPE-Science/SCOPE2026/commit/6be385efecbbdc5128b3c0fa81dd73d09ceffd6d) was entered on 25 October at 20:00:24 UTC.

I independently read each supplied text matrix as a list of binary rows and used a new implementation of pivot elimination over $\mathbb F_2$. Both tests below also gave pairwise distinct row labels with 11 set bits each, as expected for dimension 10. This verifies ranks of the published matrices. I did not regenerate the matrices from all 47,177,097 matchings.

| Published certificate | Matrix | Recomputed rank | Degree 9 | Degree 10 |
|---|---:|---:|---:|---:|
| [Increasing edge order](https://github.com/SCOPE-Science/SCOPE2026/blob/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/ascending_mod2.txt) | $122\times393$ | 120 | $393-120=273$ | $122-120=2$ |
| [Decreasing edge order](https://github.com/SCOPE-Science/SCOPE2026/blob/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/certificates/descending_mod2.txt) | $30\times301$ | 28 | $301-28=273$ | $30-28=2$ |

Any wedge entirely of 9-spheres has zero mod-two homology in degree 10, so the earlier calculation is enough for the disproof. It does not force the integral answer. For example, the wedge of 271 copies of $S^9$ and two Moore spaces $M(\mathbb Z/2,9)$, each made by attaching a 10-cell with degree two, has the same two mod-two ranks but zero integral degree-ten homology. This illustrative space is not claimed to be the grid complex.

[Resultary's provenance file](https://github.com/Resultary/2026/blob/36a7204b5741b75430355c38bf9bf0ef7468c2a4/2026/10/18/SCOPE-degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/SOURCE.json) records synchronization from SCOPE on 25 October at 20:10:08 UTC. [Resultary's import](https://github.com/Resultary/2026/commit/5e3d240240f7c0ecf9a6b43f2ac739ece967d4f7) is dated 20:10:23 UTC. Its [copy](https://github.com/Resultary/2026/blob/36a7204b5741b75430355c38bf9bf0ef7468c2a4/2026/10/18/SCOPE-degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md) has the same Git blob ID as the SCOPE result, 9aad2bcbc6054d24b0be571a38664fb3af2096a4. The two certificate blobs are also identical. Count it once.

### Seventeen columns

* At **2026-10-11 13:18:14 UTC**, the [orthogonal-reflection record](https://github.com/SCOPE-Science/SCOPE2026/commit/9f48b9d671fe73932e6b382ad4c1430b7dfa603e) gave [the generating function for $F_m$](https://github.com/SCOPE-Science/SCOPE2026/blob/9f48b9d671fe73932e6b382ad4c1430b7dfa603e/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md#L8-L13). [Lines 36–50](https://github.com/SCOPE-Science/SCOPE2026/blob/9f48b9d671fe73932e6b382ad4c1430b7dfa603e/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md#L36-L50) identify $F_m$ as the ordinary signed matching count on the three-row half-grid for every $m$. Its generating function becomes the manuscript's normalized series after $z\mapsto -z$.
* At **2026-10-11 13:18:30 UTC**, [SCOPE-20261011-e4fab66f9a1a](https://github.com/SCOPE-Science/SCOPE2026/commit/05d523736cab04f0fb546f410808cf1b98c5d20e) gave the signed eight-state transfer in [equation (2)](https://github.com/SCOPE-Science/SCOPE2026/blob/05d523736cab04f0fb546f410808cf1b98c5d20e/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L34-L41) and the identity trace $\widetilde\Lambda(1;X_n)=-F_n$ in [step 5](https://github.com/SCOPE-Science/SCOPE2026/blob/05d523736cab04f0fb546f410808cf1b98c5d20e/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85). It gives $F_{17}=320$. The [verification script](https://github.com/SCOPE-Science/SCOPE2026/blob/05d523736cab04f0fb546f410808cf1b98c5d20e/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/verify.py#L109-L119) explicitly identifies $-320$ as the identity contribution. This is $\widetilde\chi(X_{17})$. The headline $-51$ belongs to the Klein-four **quotient**. The record's own auxiliary $a_j$ denotes a different sequence.
* The [search log](https://github.com/SCOPE-Science/SCOPE2026/blob/05d523736cab04f0fb546f410808cf1b98c5d20e/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/AUDIT.json#L59-L66) already connects Conjecture 4.1, a counterexample at 17 and $-320$. I checked it in the initial commit. This is a search entry, so I do not treat it as a formal theorem statement. The accompanying result concerns alternating representations. Its identity value alone implies the contradiction because the reduced Euler characteristic of a wedge of 16-spheres is nonnegative.
* [Resultary's initial synchronization](https://github.com/Resultary/2026/commit/fe78186f9ad88fff090634cd40956c39736279dd) is dated 11 October at 13:59:41 UTC. Its [copy](https://github.com/Resultary/2026/blob/36a7204b5741b75430355c38bf9bf0ef7468c2a4/2026/10/11/SCOPE-half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md) and SCOPE have the same result blob a4cb481d25796304355be29e7a2598dd33b63fd7. The [SCOPE review commit](https://github.com/SCOPE-Science/SCOPE2026/commit/287fde318ded90606550c1cd061f46fccb5a1b84) is dated 18 October at 20:08:44 UTC.

[Scope Science](https://scope.science/) describes its AI research programme and the [archive README](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/README.md) distinguishes levels of review. An archive review status is not evidence of external human peer review. For both 10 and 17, the GitHub commits endpoint restricted to the result file returned one commit on each repository path. The UTC times above are commit metadata. They do not independently establish the exact instant a repository became public. The copies, source records and histories together provide substantial documentary evidence of earlier recorded work.


## What the counting literature already determines

Ronald C. Read, [*The dimer problem for narrow rectangular arrays*](https://doi.org/10.1007/BF02193034), Aequationes Mathematicae 24 (December 1982), 47–65, treats arbitrary numbers of nonoverlapping dimers on a $3\times N$ rectangle. Each dimer joins the centres of two adjacent cells, so a placement is a matching in precisely the required graph. The empty placement is included. I checked the printed [equation (3.6), p. 55](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=62) and [recurrence (3.7) and Table 1, p. 56](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356261603_0024/PPN356261603_0024.pdf#page=63) against the page images. The archive PDF page number exceeds the printed number by seven.

Read uses $x$ for a dimer and $t$ for a column. Set $x=-1,\ t=-z$. The numerator in (3.6) becomes $(1-2z+z^2)(1+z+z^2)=(1-z)(1-z^3)$, and the denominator becomes $1-2z-2z^3+4z^4+2z^5+z^6$. In the notation $a_n=(-1)^{n-1}\widetilde\chi(X_n)$, with $a_0=1$, this yields

$$
\sum_{n\ge0} a_n z^n = A_{\rm Read}(-1,-z)
=\frac{(1-z)(1-z^3)}{1-2z-2z^3+4z^4+2z^5+z^6}.
$$

I expanded this rational function by comparing coefficients after clearing the denominator. Independently I evaluated the eight-state matrix from the SCOPE proof, using a fresh implementation of the stated transition. The signed sequences agree after the change of sign $z\mapsto -z$ for $0\le n\le20$. Through the first negative normalized value they give

$$
1,1,2,5,9,16,31,55,94,163,271,432,673,993,1346,1605,1369,-320.
$$

The transfer in the manuscript is the negative transpose of the eight-state SCOPE transfer before the manuscript's reflection compression. The factor $-1$ per column accounts for the normalization. Read's Table 1 lists placement counts only through nine. This substitution and interpretation are a deduction from his printed formula. They do not attribute the 2026 conjecture or a counterexample claim to him. Also, [OEIS A033506](https://oeis.org/A033506) explicitly lists $16\,841\,658\,983\,944$ at index 17. That is the **unsigned** number of matchings, a useful cross-check with no degree information.


## The precise question and its predecessors

* [Chauhan, Sharma and Shukla, arXiv:2609.27366](https://arxiv.org/abs/2609.27366) lists only v1 of 23 September 2026, 05:09:29 UTC, at inspection. [Page 22, Table 1 and Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22) concerns every $n\ge1$ and a wedge entirely in dimension $n-1$. It gives the through-nine ranks $1,2,5,9,16,31,55,94,163$ and explicitly infers the through-nine wedge statement. Its discussion immediately after the conjecture identifies control of auxiliary Betti numbers as a difficulty. The abstract's statement about the top simplicial dimension does not exclude intermediate homology. Width 10 has maximum matching size 15, so degree 10 is intermediate.
* [Goyal, Shukla and Singh, 2106.09915v1](https://arxiv.org/pdf/2106.09915v1#page=21), 18 June 2021, p. 21, Question 5.1 and Conjecture 1 correspond to [journal p. 25, Question 20 and Conjecture 21](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25), published 5 November 2021. They ask for a closed homotopy formula in three rows and a wedge for general rectangles with no common-dimension condition. [Theorem 19(1), p. 22](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=22) would put the upper dimension at $n-1+\lfloor n/9\rfloor$. It thus anticipates higher spheres at 10 even though the theorem is invalid. There is no basis for claiming the first proposal of a wedge, or of multiple dimensions at that length.
* The publisher's [front page](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=1) marks the article retracted. The [corrigendum, p. 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27) states a submission date of 1 March 2025. It explains that taking non-induced subgraphs need not give inclusions of independence complexes and records disagreement with SageMath at nine columns. The separate [arXiv withdrawal, v2](https://arxiv.org/abs/2106.09915v2) is dated 26 November 2025 at 12:13:56 UTC. Treating the journal's submission date for the correction as the arXiv withdrawal date would obscure the chronology.
* As an additional comparison, I read the printed [Table 1 and equations (13)–(14), p. 23](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=23). Record pairs of multiplicities in ascending consecutive dimensions, aligned by the suspensions in those equations. The entries are $B_8=(136,16)$, $A_6=(21,0)$, $A_7=(42,16)$ and $A_8=(70,22)$. Formal substitution gives $G_9=B_8+A_6=(157,16)$, $B_9=G_9+A_8=(227,38)$ and $G_{10}=B_9+A_7=(269,54)$. This is my arithmetic on a withdrawn recurrence as printed. It is neither an explicit 10-column table by the authors nor a valid computation of $X_{10}$. Its normalized Euler sum would be 215, in conflict with 271.
* Jakob Jonsson's [five-page manuscript of 9 May 2005](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf) calls itself a supplement to his thesis. I inspected all five rendered pages. Page 1 distinguishes a vertex-decomposable skeleton from the stronger hypothesis that would give a wedge of spheres. Theorem 2.2, p. 2 already gives rationality with a fixed cross-section for the face enumerator and reduced Euler series. Lemma 2.3 and Theorem 2.4, p. 3, and Corollary 2.5, p. 4 address bottom-degree nonvanishing, the skeleton, and depth. They apply to $3n$ vertices and give the first nonzero degree $n-1$. They do not determine the remaining graded ranks or all attaching maps.


## Author, conference and citation checks

I used the [IIT Mandi school directory](https://smss.iitmandi.ac.in/students.php) to disambiguate Pratiksha Chauhan and Anchal Sharma. [Samir Shukla's research list](https://sites.google.com/view/samir-shukla/research) links the joint three-row homology preprint, the older joint paper and the categorical-product paper. The visible preprint list did not show an all-length replacement. I also checked his [activities page](https://sites.google.com/view/samir-shukla/activities), [Anurag Singh's publication and preprint list](https://sites.google.com/site/anuragshomepage/publications), [his CATGT seminar series](https://sites.google.com/site/anuragshomepage/catgt), [Shuchita Goyal's institutional page](https://www.bits-pilani.ac.in/pilani/shuchita-goyal/), and the [University of the Ryukyus profile for Takahiro Matsushita](https://kenkyushadb.lab.u-ryukyu.ac.jp/html/100001342_en.html). The last profile displayed an update of 20 May 2026. Goyal's institutional profile did not supply a full current bibliography in the retrieved text. The searches did not establish separate comprehensive personal publication pages for both junior CSS authors. These are selective checks of public listings, with no inference about unpublished work.

**A conference contribution concerns exactly the graph model.** The [FroCo 2026 schedule](https://www.bits-pilani.ac.in/froco2026/froco-conference-schedule/) places Anchal Sharma in the first contributed session on 6 July 2026. The HTML omitted the formulas. I retrieved the [official six-page booklet, p. 3](https://www.bits-pilani.ac.in/wp-content/uploads/FroCo_Conference_Booklet.pdf#page=3) and checked that this is the ordinary matching complex on a Cartesian rectangular grid. The abstract describes the general homotopy topic without a width-three conclusion, counterexample, graded ranks or recurrence. It cannot determine what the speaker actually said. [Chauhan's Pisa contribution, 16–19 September 2025](https://indico.sns.it/event/97/contributions/844/) concerns cut complexes of powers of cycles.

| Potential follow-up | Direct check and reason for separation |
|---|---|
| Chandrakar, Chau, Goyal, Karki and Subhash, [2611.18058v1](https://arxiv.org/abs/2611.18058v1), 13 November 2026 | This is an actual citation to CSS on [p. 1](https://arxiv.org/pdf/2611.18058v1#page=1), with reference [9] on [p. 8](https://arxiv.org/pdf/2611.18058v1#page=8). [Theorem 1.1, p. 2](https://arxiv.org/pdf/2611.18058v1#page=2) concerns matchings extendable to **perfect** matchings. Odd lengths have an odd number of vertices, so this model cannot address 17. Even at 10 the perfect-generated subcomplex is different. |
| Gupta, Sarkar, Sawant and Shukla, [2403.15298v2](https://arxiv.org/abs/2403.15298v2), 23 April 2026 | The [opening comparison, pp. 1–2](https://arxiv.org/pdf/2403.15298v2#page=1) and [Question 6.3, p. 30](https://arxiv.org/pdf/2403.15298v2#page=30) separate the categorical product from the Cartesian product. The categorical edges move both coordinates at once. [Clopen OP-00885](https://clopen.solutions/OP-00885/) imports that categorical question. |
| Braun and Hough, [2017](https://doi.org/10.37236/6212), and Matsushita, [2019](https://doi.org/10.37236/8480) | Their grid specializations concern two rows. See [CSS p. 2](https://arxiv.org/pdf/2609.27366v1#page=2) and [Gupta et al., p. 1](https://arxiv.org/pdf/2403.15298v2#page=1). |
| [Matching complexes of outerplanar graphs](https://arxiv.org/abs/2411.04601) and [polygonal line tilings](https://arxiv.org/abs/2211.12559) | The $3\times3$ grid already has three internally disjoint paths, each of length at least two, between the left and right middle vertices, giving a subdivision of $K_{2,3}$. Larger open three-row grids contain it. An outerplanar result cannot apply to the target lengths. |
| [2610.22082v1](https://arxiv.org/abs/2610.22082v1), [2610.37827v1](https://arxiv.org/abs/2610.37827v1) and [2611.27657v2](https://arxiv.org/abs/2611.27657v2) | The first discusses complete-graph matching complexes and circulant independence complexes, including grid **quotients** on pp. 56–57. The second concerns generalized chessboard complexes with row/column capacities. The third concerns the graph minor category. No equivalent graded classification was identified. |
| [2611.22021](https://arxiv.org/pdf/2611.22021#page=2), [2612.15851](https://arxiv.org/pdf/2612.15851#page=1), [2612.16996](https://arxiv.org/pdf/2612.16996#page=1) and [2612.18071](https://arxiv.org/pdf/2612.18071#page=1) | References to related papers in recent full-text hits concern perfect matchings of other graphs or cut complexes of variants of ladders. |
| [Zenodo 23437631](https://doi.org/10.5281/zenodo.23437631), deposited 17 October 2026 | The title mentions a planar counterexample to a sphere-wedge conjecture. Its example is the pentagonal bipyramid, a different graph and a different conjecture. [Zenodo 25632758](https://doi.org/10.5281/zenodo.25632758), 25 December, concerns complete graphs and chessboards. |

### Citation indexes and their blind spots

* The [DataCite CSS record](https://api.datacite.org/dois/10.48550/arXiv.2609.27366) and [OpenCitations CSS query](https://opencitations.net/index/api/v2/citations/doi:10.48550/arXiv.2609.27366) both returned zero citations. The November direct citation above proves that this is an undercount. The [GSS arXiv DataCite record](https://api.datacite.org/dois/10.48550/arXiv.2106.09915) and [OpenCitations query](https://opencitations.net/index/api/v2/citations/doi:10.48550/arXiv.2106.09915) also gave zero.
* The journal DOI for GSS returned one citation in [OpenCitations](https://opencitations.net/index/api/v2/citations/doi:10.37236/10496) and one in [Crossref](https://api.crossref.org/works/10.37236/10496). The identified item is [Rips complexes of integer lattices](https://doi.org/10.1090/tran/9308), dated 31 October 2024. The earlier grid articles by [Matsushita](https://opencitations.net/index/api/v2/citations/doi:10.37236/8480) and [Braun–Hough](https://opencitations.net/index/api/v2/citations/doi:10.37236/6212) gave four and three OpenCitations entries, against six and five [Crossref](https://api.crossref.org/works/10.37236/8480) [counts](https://api.crossref.org/works/10.37236/6212). Their four distinct OpenCitations targets were [perfect complexes of polygonal line tilings](https://doi.org/10.1007/s00026-025-00755-0), [manifold matching complexes](https://doi.org/10.1112/mtk.12049), [tree matching complexes](https://doi.org/10.1007/s00026-022-00605-3) and [multipath cohomology](https://doi.org/10.1007/s10801-022-01180-9). These are title and scope screens.
* [DataCite title search](https://api.datacite.org/dois?query=titles.title%3A%22matching%20complexes%22%20AND%20titles.title%3Agrid&page%5Bsize%5D=80) gave three records, CSS, GSS and the perfect variant. [Crossref title relevance](https://api.crossref.org/works?query.title=matching%20complexes%20grid&rows=80&select=DOI%2Ctitle%2Cissued) returned the requested first 80 of a broad non-exact pool. The [HAL title query](https://api.archives-ouvertes.fr/search/?q=title_t%3A%22matching+complexes%22+AND+title_t%3Agrid&fl=title_s,uri_s&rows=30&wt=json) returned zero. The [Semantic Scholar paper endpoint](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2609.27366?fields=title,citationCount,citations.title,citations.externalIds,citations.year) returned HTTP 429. These limitations preclude a complete citation graph.


## Checks for related public research, later versions and discussion

### SCOPE and Resultary

I inspected the public [SCOPE snapshot](https://github.com/SCOPE-Science/SCOPE2026/tree/213b68b61c092f4355816dd0f2f5120641e70332) dated 26 November 2026 at 23:11:05 UTC and [Resultary snapshot](https://github.com/Resultary/2026/tree/36a7204b5741b75430355c38bf9bf0ef7468c2a4) dated 22 November at 18:28:01 UTC. The SCOPE project describes [Resultary as its archive interface](https://scope.science/). Each repository advertised a single branch, main, and no tags. [Resultary's public organisation listing](https://api.github.com/orgs/Resultary/repos?per_page=50) gave one repository. Public fork lists for [SCOPE](https://api.github.com/repos/SCOPE-Science/SCOPE2026/forks?per_page=100&sort=newest) and [Resultary](https://api.github.com/repos/Resultary/2026/forks?per_page=100&sort=newest) both returned zero. These endpoints cannot detect clones or republications outside the fork network.

A recursive tree API response was truncated. I rechecked through per-date trees, then obtained complete public Git trees with file contents omitted. SCOPE had 480,223 tree and file entries. Of its 43,316 files named `RESULT.md`, 36,616 were under the main archive and 6,700 under failed attempts, including nested paths. Resultary had 389,593 entries and 32,210 date-level record directories, all marked SCOPE. All 31,952 Resultary names ending in the 12-character run identifier matched at least one SCOPE directory by identifier. The remaining 258 Resultary names were numbered records dated no later than 17 September. I compared all 32,210 Resultary `RESULT.md` Git blob identifiers with the SCOPE set. Exactly 31,354 had a byte-identical counterpart and 856 did not. Of the latter, 569 were dated 22 November. A different blob can reflect a textual edit to an existing finding. It does not establish an additional mathematical result. I separately compared the files of the key records below.

I looked for identifier strings, numerical grid sizes and path variants including three-row, three-by, grid, column, strip, P3, Cartesian, Euler, Lefschetz, homology, matching, wedge, mod-two, ten, seventeen, torsion and counterexample. An early filter requiring *matching* or *grid* missed the decisive 10-column directory because its stored slug ends in the truncated word *gr*. I then checked the specific record directly and widened the filename screen. This is an important false negative in a title-only method. The 10-column and both 11 October result files match between repositories. I did not read every record in either repository.

| Other direct evidence | Assessment |
|---|---|
| [Nine columns, 18 October](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/10/18/the-nine-column-grid-matching-complex-is-a-wedge-of-163-eight-sp--ebfafc5fba48/REVIEW.md) and [nine columns, 1 November](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/11/01/an-integral-wedge-of-163-eight-spheres-for-the-three-by-nine-gri--d8f34790726f/REVIEW.md) | Both evaluations were moved to failed attempts. The two [audit records](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/10/18/the-nine-column-grid-matching-complex-is-a-wedge-of-163-eight-sp--ebfafc5fba48/VERIFICATION.md) [agree](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/11/01/an-integral-wedge-of-163-eight-spheres-for-the-three-by-nine-gri--d8f34790726f/VERIFICATION.md) on mathematical correctness and reject novelty because CSS already gives $163S^8$. The [first verifier](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/10/18/the-nine-column-grid-matching-complex-is-a-wedge-of-163-eight-sp--ebfafc5fba48/verification/verify.py) fixes the length to nine. In the [second proof](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/failed-attempts/2026/11/01/an-integral-wedge-of-163-eight-spheres-for-the-three-by-nine-gri--d8f34790726f/RESULT.md) a ten-column minor concerns matrix size. Neither verifier documents the ten-column grid result. |
| [Perfect discrete Morse matchings](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/25/perfect-discrete-morse-matchings-for-five-three-row-grid-matchin--574639d85961/RESULT.md), [length eight](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/01/the-matching-complex-of-a-three-by-eight-grid-is-a-wedge-of-94-s--180881aedb42/RESULT.md) and [length seven](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/08/the-matching-complex-of-the-three-by-seven-grid-is-a-wedge-of-55--88cca1c89c8d/RESULT.md) | Ordinary grids, restricted respectively to lengths 3–7, 8 and 7. |
| [Reflection formula for strips](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/reflection-folded-matching-complexes-of-graph-strips--7a0d34eef0d9/RESULT.md), [common reflection-fixed spaces](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/01/full-reflection-fixed-spaces-of-three-row-grid-matching-complexe--051ff26b1c4f/RESULT.md) and [five even lengths](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/01/first-multiple-sphere-reflection-fixed-loci-in-3-times-n-grid-ma--114760a0c3d5/RESULT.md) | These are fixed loci under symmetries of the realization. The last explicitly reports eleven 5-spheres at 10 for the column-reversal fixed locus. This does not give a homotopy decomposition of the ambient complex. |
| [Extra seven-sphere at seven columns](https://github.com/SCOPE-Science/SCOPE2026/blob/fed5acd0c596d6d9eae740ec4f09e77a6bd234b9/2026/11/17/an-extra-seven-sphere-in-the-matching-complex-of-the-three-by-se--ab25fd2e84a5/RESULT.md) | Periodic $P_3\square C_7$ with wraparound edges. |
| [Edge defects](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/25/exact-edge-defect-homotopy-of-mathcal-m-p-3-square-p-5-and-mathc--9d6b11fc99b5/RESULT.md), [vertex punctures](https://github.com/Resultary/2026/blob/36a7204b5741b75430355c38bf9bf0ef7468c2a4/2026/11/22/SCOPE-complete-single-site-deletion-homotopy-profiles-for-three-row-gr--090b1a3eca9b/RESULT.md), [minimal obstructions](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/22/unbounded-minimal-matching-obstructions-on-three-row-rectangular--fe1038ecfc64/RESULT.md) | Deleted-edge grids at 5 and 6, vertex-deleted grids at 4–6, and extendability to perfect matchings respectively. |

The [public Resultary semantic API](https://resultary.org/search-guide) returned HTTP 403 for the attempted searches *matching complexes of 3 × n grid graphs*, *three-row Cartesian grid matching complexes homotopy equivalence wedges of spheres Betti numbers*, *Chauhan Sharma Shukla Conjecture 4.1 2609.27366*, *signed matching Euler characteristic P3 square P17 counterexample* and *matching complex of the three-by-ten grid P3 Cartesian P10*. They are failures, not zero-result searches. GitHub also imposed a temporary secondary rate limit. I paused requests and later obtained the specific commit histories. The public branch heads examined here supply no coverage guarantee for work after late November.

### Other discovery channels

* [Math 2.0](https://tamnd.github.io/math2/inventory/row/MV/) includes the source identifier under inventory item MVBTDE3QDD, a definition with no linked mathematical node on the inspected page. The [public search index](https://tamnd.github.io/math2/api/search.json) contained 29,434 objects in the retrieved copy. Searching its records case-insensitively for the CSS identifier, matching complex, grid matching, Chauhan, c4be8d96c6fd and homology of matching gave zero matches each. This is an idea index, not all source text.
* [rStation](https://rstation.ai/search?q=2609.27366) gave no hits for 2609.27366 or c4be8d96c6fd. First-page main-section links numbered 26 for [matching complex](https://rstation.ai/search?q=matching+complex), one for [three-row grid](https://rstation.ai/search?q=three-row+grid) and four for [Shukla](https://rstation.ai/search?q=Shukla). Titles concerned other research, including arithmetic and short windows on modular conics. These are page-link counts, not total search counts.
* Browser text search for *matching complex* on [Trureturing's conjectures](https://www.trureturing.org/conjectures.html?lang=en) and [Cited by AGI](https://www.citedbyagi.com/audit.html) gave no matching text, while [Solved Conjectures](https://itsdavis.com/solved-conjectures/catalogue/) returned a substring of *matching complexity*. A [Pith review of CSS](https://pith.science/paper/2609.27366) discusses testing beyond nine. This does not supply such a test. The [MathBench catalogue](https://mathbench.ai/zh/) showed no match to the Chinese term 匹配复形.
* [Zenodo](https://zenodo.org/api/records?q=metadata.title%3A%22matching%20complexes%22&size=10) returned three title matches for plural *matching complexes*, two for singular *matching complex*, zero for the exact CSS identifier, zero for Chauhan AND Shukla AND matching and zero for grid AND homology in the title. A quoted singular phrase plus grid returned one unrelated industrial paper. An initial broader query returned HTTP 400. The later title queries succeeded.
* Stack Exchange API advanced search with the CSS identifier gave [zero on MathOverflow](https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&q=2609.27366&pagesize=50) and [zero on Mathematics](https://api.stackexchange.com/2.3/search/advanced?site=math&q=2609.27366&pagesize=50). A broad search for matching complex gave 41 [MathOverflow](https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&q=matching+complex&pagesize=50) and the first 50 [Mathematics](https://api.stackexchange.com/2.3/search/advanced?site=math&q=matching+complex&pagesize=50) items, with additional Mathematics pages unscreened. The title filter covered matching plus complex in either order, grid, or wedge of sphere. It yielded one and two unrelated titles respectively.


### Additional public repository checks

I obtained public Git tree metadata at the linked commits and screened path names, then checked selected READMEs or findings. The search expressions included c4be8d96c6fd, 2609.27366, grid-match, matching complex, three-row, matching-grid, grid-hom, homotopy type, Chauhan and Shukla, allowing common separators and capitalization. The counts include directory objects. A filename screen cannot exclude a theorem in a generically named file.

| Public repository and snapshot | Commit date as recorded | Entries | Assessment |
|---|---|---:|---|
| [MColbrook/AIM](https://github.com/MColbrook/AIM/tree/29860350ae22fb3bd104cc0ba0c1051a9219b537) | 2026-12-24 | 5,752 | [The historical problem 509](https://github.com/MColbrook/AIM/blob/24edaadc6bb272737d8da0745c662c992db07b22/problems/509-path-product-matching-complexes.md) compares categorically adjacent vertices. The later tree has renumbered material. |
| [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/e68cb248dd59feb96c6c278a80d44930f5b14be8) | 2026-12-30 | 26,456 | [GridMatch](https://github.com/1337isnot1337/solved-conjectures/blob/e68cb248dd59feb96c6c278a80d44930f5b14be8/lean/Conjectures/Erdos66GridMatch.lean) concerns counting lists. [Three rows](https://github.com/1337isnot1337/solved-conjectures/blob/e68cb248dd59feb96c6c278a80d44930f5b14be8/results/erdos-628-antiprismatic/THREE-ROWS.md) concerns graph colouring. |
| [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/4a4db6c3f11ad4b842a25004ba51e3a4831485c6) | 2026-12-31 | 3,636 | No matching path with the tested terms. Numeric Lean paths limit this screen. |
| [Svyable/unsolved-math-lab](https://github.com/Svyable/unsolved-math-lab/tree/ea0c406c93def5f63c04553647f495e4b08fe055) | 2026-12-28 | 1,077 | [MatchingGrid](https://github.com/Svyable/unsolved-math-lab/commit/5bcd28a9a4dd97cb41f442fd25de048e6704a353) is an allocation criterion on three positions. |
| [franherr/Matching_Complexes](https://github.com/franherr/Matching_Complexes/tree/5c29644eb71d3f6c1b4f7c9133b03dd40e7e6aaa) | 2020-08-18 | 15 | [Utilities](https://github.com/franherr/Matching_Complexes/blob/5c29644eb71d3f6c1b4f7c9133b03dd40e7e6aaa/README.md) to construct and draw complexes. |
| [Harmless-Trigger/Matching-Complex-and-Toggling](https://github.com/Harmless-Trigger/Matching-Complex-and-Toggling/tree/b9f611339a8926fc3f703ca1c710b158d358fcbd) | 2025-06-13 | 4 | [Toggling example](https://github.com/Harmless-Trigger/Matching-Complex-and-Toggling/blob/b9f611339a8926fc3f703ca1c710b158d358fcbd/README.md) on cubes. |
| [F1Justin/MathLab](https://github.com/F1Justin/MathLab/tree/5bd50398a4d0ca6a79a05ec85216b35c79f55931) | 2026-12-28 | 4,533 | A GridMatch file for Erdős problem 66. |
| [tamnd/math2](https://github.com/tamnd/math2/tree/35d5da104f2b90e930cd762570f4d67e50027674) | 2026-11-23 | 249,432 | No matching path. See the separate idea-index check above. |

The GitHub search interface returned the following **returned-item counts**. Quotation marks are part of the query. The project named in the manuscript was excluded as self-evidence. A commit search can find a record with no corresponding code-search hit.

| Search surface | Query or scope | Returned | Interpretation |
|---|---|---:|---|
| Repositories | `"matching complexes" grid is:public` | 1 | Same project as the manuscript |
| Repositories | `"matching complex" is:public` | 22 | Mainly phrase collisions and the two general-purpose projects checked above |
| Repositories | `"2609.27366" in:readme is:public`, `"grid matching complex" in:readme is:public` | 0, 0 | Readme scope only |
| Issues | `"2609.27366" is:public`, `"c4be8d96c6fd" is:public` | 0, 0 | No indexed exact hits |
| Issues | `"matching complex" "grid graph" is:public` | 22 | Software issues, arXiv notices and unrelated research topics |
| Issues | `repo:SCOPE-Science/SCOPE2026` alone, with `"grid"`, with `"matching"` | 0, 0, 0 | No visible issue lead |
| Commits | `"matching complexes" "grid" is:public`, `"matching" "three-row" is:public` | 25, 100 | The second hit cap was 100. Included finite cases and variants above |
| Commits | `"three-row" "homology" is:public`, `"c4be8d96c6fd" is:public` | 29, 2 | Both returned the 18 October import and its review |
| Commits | `"2609.27366" is:public`, `"Chauhan" "Shukla" "complex" is:public` | 0, 0 | Commit messages lack many file-level references |
| Commits in SCOPE | `"matching complex"`, `"nine-column" "grid"`, `"ten-column" "matching"`, `"three-by-ten"`, `"3-times10" "matching"` | 100, 1, 0, 0, 0 | First result capped. The known 10-column file is invisible to these last three formulations |
| Commits in SCOPE | `"Lefschetz" "grid"`, `"Lefschetz" "three-row"`, `"matching" "three-row"`, `"e4fab66f9a1a"` | 4, 0, 6, 2 | Found both the reflection series and the half-turn record through the references of the later finite-grid audit |
| Commits in Resultary | `"e4fab66f9a1a"` | 0 | File-specific commit history recovered the batch import |
| Code in SCOPE | `2609.27366` | 0 | Demonstrably incomplete because the opened files cite this identifier |

The record filenames and counts are supplied so a future reader can distinguish search coverage from a positive proof. This report draws no conclusion about work held privately, unrecorded conference statements, removed material, non-indexed research, or the chronology of personal discovery.


## 中文摘要

10 月 18 日的 SCOPE 原始提交已经明确反驳 CSS 猜想 4.1，给出十列的模二约化同调秩 273 和 2。结合 CSS 对前九列的计算，最小反例也已确定。10 月 11 日另一份 SCOPE 记录给出了十七列的约化欧拉示性数 $-320$，其主结果中的 $-51$ 对应对称商空间。Read 在 1982 年发表的二聚体生成函数经代入即可推出同一带符号公式。Resultary 转载的关键文件与 SCOPE 原件相同。

本次独立检索未找到更早的十列整数同伦楔分解、一般列数的完整分次 Betti 数和同伦分类。论文若成立，可以把这些更强的结果作为主要贡献，明确引用此前的反例并说明推广关系。不宜声称首次否定该猜想，也不能由检索结果断言全球首创。

## Search ledger

I ran 96 separate web queries and 14 separate literature queries on 31 December 2026 UTC. The appendix counts 946 labelled web result cards and 490 full-text literature snippets. The latter pointed to 177 distinct arXiv identifiers as returned by the service. These are actual returned counts, including duplicate papers across queries, mirrors, multiple fragments of the same page and occasional irrelevant matches. The searches were relevance ranked and bounded by the requested result and response sizes. They do not estimate how many works exist. Opening a result, following links, checking the primary document and using the repository and citation APIs described above are separate operations excluded from the counts.

The literature service searches body text and can present machine-generated summaries of the matching passages. I used these as leads, checked central claims against primary material and did not treat quotation marks or date filters as guarantees of an exact match. For example, L06 and L07 returned material outside the requested date range. A zero in the tables means no labelled result appeared in that response. W68 and W69 missed a counterexample whose original file I could open by its Git record. The last column identifies principal leads or reasons for excluding hits at the screening stage. It is not a claim that I read every page in full.

### Full-text arXiv search

| ID | Query as run | Returned | Main lead or reason for exclusion |
|---|---|---:|---|
| L01 | `"2609.27366"` | 1 | Direct citation in 2611.18058v1, perfect variant |
| L02 | `"matching complexes" "grid graphs" "Shukla"` | 35 | Cut complexes, perfect matching and variants |
| L03 | `"matching complexes on grids"` | 32 | Two rows and related materials |
| L04 | `"Homology of matching complexes" "Chauhan" "Sharma" "Shukla"` | 38 | Other work by the authors, cut complexes and perfect variant |
| L05 | `"2106.09915"` | 0 | No indexed result |
| L06 | `"3 × n" "matching complexes" "grid graphs" "Goyal" after:2026-09-23` | 38 | Perfect and total cut complexes |
| L07 | `"matching complexes" "grid" line graphs Cartesian wedge spheres after:2026-09-23` | 38 | Two rows, independence and perfect complexes |
| L08 | `"disprove" "matching complexes" "grid graphs" "Chauhan"` | 38 | Recent cut complexes and graph minor categories |
| L09 | `"3 x n" "grid" "Euler characteristic" "signed matching" "Lefschetz"` | 45 | Generic Lefschetz results |
| L10 | `"matching complex" "P_3" "P_n" "Cartesian" homotopy Betti grid` | 45 | Independence and graph products |
| L11 | `"matching" "3×10" "grid" "273" reduced homology spheres` | 45 | Numerical and Euler collisions |
| L12 | `"Euler" "signed matchings" "3" "grid" dimer "-320"` | 45 | Dimer models |
| L13 | `"Matching complexes" "three-row" "homotopy" wedge grid strip` | 45 | Strip independence and perfect complexes |
| L14 | `"independence complex" "line graph" "3 × n" grid homology wedge spheres` | 45 | Line graph, two rows and perfect variant |

### General web search

| ID | Query as run | Returned | Main lead or reason for exclusion |
|---|---|---:|---|
| W01 | `"Homology of matching complexes" "Chauhan" "Shukla" "grid"` | 15 | CSS, authors and mirrors |
| W02 | `"2609.27366" -site:borowiecki.dev -site:arxiv.org` | 22 | CSS index and Math 2.0 |
| W03 | `"Pratiksha Chauhan" "matching complexes" mathematics IIT -site:borowiecki.dev` | 16 | Author and Pisa talk |
| W04 | `"Anchal Sharma" mathematics topology matching complex homepage IIT -site:borowiecki.dev` | 16 | FroCo schedule and namesakes |
| W05 | `"Pratiksha Chauhan" IIT mathematics independent complexes homepage` | 18 | Pisa cut-complex talk |
| W06 | `"Anchal Sharma" Shukla topology "grid" mathematics IIT -site:borowiecki.dev -site:scirate.com` | 18 | FroCo and author listings |
| W07 | `"matching complexes" "grid" "2026" conference talks Shukla Chauhan Anchal homotopy -site:borowiecki.dev -site:scirate.com` | 18 | Same preprint and FroCo |
| W08 | `"Samir Shukla" research group students mathematics matching complexes Shukla slides` | 18 | Shukla pages and GSS |
| W09 | `"matching complexes" "grid graphs" corrigendum Goyal Shukla n=9 or 2026 -site:borowiecki.dev` | 18 | GSS and perfect variant |
| W10 | `"Homotopy type of matching complexes of grid graphs"` | 20 | FroCo and related literature |
| W11 | `"Anchal Sharma" "IIT Mandi" topology graphs conference preprint arxiv` | 20 | FroCo and namesakes |
| W12 | `"Anchal Sharma"  "grid graphs" IIT Mandi seminar 2026 matching Ind` | 20 | FroCo and CSS |
| W13 | `"Pratiksha Chauhan" "IIT Mandi" Shukla seminar topology 2026` | 20 | IIT Mandi directory |
| W14 | `"Anchal Sharma" matching complex homotopy site:youtube.com OR site:drive.google.com OR site:sites.google.com OR site:github.com` | 18 | Shukla and unrelated material |
| W15 | `"Shuchita Goyal" "matching complexes" grid graphs 2026 research publications BITS` | 20 | Goyal and perfect variant |
| W16 | `"Anurag Singh" "matching complexes" grid graphs 2026 homepage preprints topology` | 20 | Singh and other products |
| W17 | `"Jakob Jonsson" "matching complexes on grids" site:kth.se OR site:su.se OR site:diva-portal.org` | 0 | No indexed result |
| W18 | `"Takahiro Matsushita" grid matching complex publications 2026 lattice homology` | 20 | Matsushita and two rows |
| W19 | `"matching complexes" "grid graphs" 2026 conference abstracts OR talk OR slides OR workshop -site:arxiv.org -site:borowiecki.dev -site:arxiv.symmetricfunctions.com` | 20 | FroCo and unrelated talks |
| W20 | `site:bits-pilani.ac.in "Shuchita Goyal" publication preprint research` | 16 | Goyal institutional profile |
| W21 | `"Shuchita Goyal" mathematics profile publication preprint "topology" site:sites.google.com` | 3 | CATGT and Shukla |
| W22 | `"matching complexes" "grid" "3 × n" Shukla Singh thesis pdf matching counterexample revised 2025 corrigendum -site:borowiecki.dev` | 16 | GSS retraction and CSS mirrors |
| W23 | `site:sites.google.com Anchal Sharma Pratiksha Chauhan research mathematics Samir Shukla` | 16 | Shukla pages |
| W24 | `"Matching complexes on grids" Jonsson 2005 grid.pdf manuscript thesis` | 16 | References to Jonsson |
| W25 | `"2609.27366" site:github.com OR site:mathoverflow.net OR site:math.stackexchange.com OR site:zenodo.org OR site:openreview.net` | 0 | No indexed result |
| W26 | `"matching complexes" "grid" "counterexample" homotopy Shukla site:github.com OR site:mathoverflow.net OR site:math.stackexchange.com OR site:zenodo.org` | 6 | General catalogues |
| W27 | `"grid matching complex" "spheres" three ten GitHub SCOPE proof counterexample AI` | 4 | Pith review and noise |
| W28 | `"matching complexes of three-row grids" OR "matching complexes of three-row" OR "matching complex of the three-by-ten"` | 19 | Solved Conjectures and Trureturing |
| W29 | `"Chauhan" "Sharma" "Shukla" "matching" "wedge" after:2026-09-24 -site:borowiecki.dev -site:scirate.com` | 20 | CSS mirrors |
| W30 | `"2609.27366" "conjecture" AI solved arXiv Lean research or "matching complex" -site:borowiecki.dev -site:scirate.com` | 3 | Reviews and indexes |
| W31 | `"Goyal" "Shukla" "matching" "grid" 2026 proof Betti after:2026-11-13 -site:borowiecki.dev -site:scirate.com` | 19 | GSS and categorical variant |
| W32 | `"grid" "matching complex" "ten columns" OR "three by ten" OR "three-by-ten" homotopy` | 5 | Phrase collisions |
| W33 | `"grid matching complex" "SCOPE" "spheres" site:github.com OR site:scope-science.org` | 0 | No indexed result |
| W34 | `"55, 94, 163, 271" grid matching polynomial OR graph OR OEIS` | 9 | Numerical collisions |
| W35 | `"55, 94, 163, 273" homology "grid" OEIS` | 8 | Numerical collisions |
| W36 | `"6352" "6672" "matching complex" grid graph n=17` | 15 | Numerical collisions |
| W37 | `"matching complex" "273" "grid graph" wedge spheres 3×10 enumeration` | 2 | Numerical collisions |
| W38 | `"matching" "grid graph" "-320" "Euler characteristic" domino tiling three rows` | 10 | Numerical collisions |
| W39 | `"16841658983944" "grid" matchings monomer dimer` | 1 | OEIS A033506 unsigned counts |
| W40 | `site:oeis.org "163, 271, 432, 673" OR "163, 273, 444"` | 0 | No indexed result |
| W41 | `"matching polynomial" "3×n" grid rectangular dimer monomer "Read" matching polynomial transfer matrix` | 15 | Related polynomials |
| W42 | `"The dimer problem for narrow rectangular arrays" "3" generating functions pdf` | 12 | Read 1982 scan |
| W43 | `"matching polynomials" "3" grid graph strip monomer dimer polynomials Lundow "rectangular" formula` | 15 | OEIS and matching counts |
| W44 | `"matching complex" "Euler characteristic" "grid graph" Z(-1) dimers squares signed number matching polynomial` | 15 | Two rows and independence complexes |
| W45 | `"monomer-dimer" 3 × n "negative" fugacity -1 Witten index square ladder strips fermions matching` | 15 | Dimer background |
| W46 | `"Half-turn Lefschetz characters" "matching complexes" 3 grid Resultary` | 1 | Other polytopes |
| W47 | `"matching complexes" "grid" site:resultary.com OR site:resultary.org OR site:scope-science.github.io` | 0 | No indexed result |
| W48 | `"SCOPE-20261011-e4fab66f9a1a" OR "e4fab66f9a1a" OR "c1da8c8f4653" solved graph` | 0 | No indexed result |
| W49 | `"Resultary" mathematical sky survey "SCOPE" findings repository 2026 s3 index search` | 15 | SCOPE and Resultary |
| W50 | `"2609.27366" "n=17" counterexample signed Euler characteristic -320 Chauhan` | 0 | No indexed result |
| W51 | `"Chauhan" "Sharma" "Shukla" "Conjecture 4.1" "matching" 320 grid Euler characteristic counterexample` | 15 | Pith and unrelated items |
| W52 | `"matching complex" "Chauhan" "grid" site:math2.ai OR site:tamnd.github.io OR site:trureturing.org OR site:itsdavis.com OR site:openproblems.ai OR site:prove2me.com` | 0 | No indexed result |
| W53 | `"matching complexes" "grid" conjecture site:mathoverflow.net OR site:math.stackexchange.com OR site:discourse.julialang.org OR site:proofassistants.stackexchange.com` | 7 | General sphere and chessboard questions |
| W54 | `"matching complexes" "grid" site:osf.io OR site:zenodo.org OR site:figshare.com OR site:hal.science OR site:viXra.org OR site:openreview.net` | 2 | Unrelated viXra pages |
| W55 | `"2609.27366" site:openproblems.ai OR site:resultary.org OR site:mathstodon.xyz OR site:trureturing.org OR site:arxiv.org/html OR site:alphaxiv.org OR site:leanprover-community.github.io` | 0 | No indexed result |
| W56 | `"matching complex" "grid" "Shukla" site:youtube.com OR site:bsky.app OR site:x.com OR site:mathstodon.xyz OR site:linkedin.com OR site:reddit.com` | 0 | No indexed result |
| W57 | `"matching complex" "grid" "Conjecture" AI Lean SCOPE deep Aristotle OpenAI solved math conjectures proof` | 18 | Pith and Cited by AGI |
| W58 | `"matching complex" "grid" "grid graphs" "homology" counterexample 3xn language:zh 匹配复形 网格 图 同伦` | 18 | CSS and two rows |
| W59 | `"匹配复形" "网格图" 猜想 反例 3×n 同调 十七列` | 10 | Moonlight and MathBench |
| W60 | `"マッチング複体" 格子グラフ 3 × n ホモトピー 松下 2026` | 16 | CSS, GSS and Japanese listings |
| W61 | `"matching complex" "cartesian" "grid" site:huggingface.co OR site:lemmas.ai OR site:deepmind.google OR site:aristotle.harmonic.fun OR site:mathlib.org OR site:openai.com OR site:formal-conjectures.com` | 10 | Unrelated dataset matches |
| W62 | `"grid graph" "matching complex" 2026 "Betti" "Euler" homotopy site:semanticscholar.org OR site:researchgate.net OR site:preprints.org OR site:academia.edu OR site:arxiv.org` | 7 | General and other complexes |
| W63 | `"Homology of matching complexes of" "grid graphs" "conjecture" "Sharma" -site:borowiecki.dev -site:arxiv.org -site:arxiv.symmetricfunctions.com -site:scirate.com` | 7 | FroCo and CSS reviews |
| W64 | `"matching complex" "grid" "Goyal" site:iitmandi.ac.in OR site:iitbhilai.ac.in OR site:bits-pilani.ac.in OR site:cmi.ac.in OR site:isical.ac.in seminar slides` | 0 | No indexed result |
| W65 | `"Chauhan" "matching complexes" site:indico.sns.it OR site:atmschools.org OR site:seminarseries.org OR site:mathmeetings.net 2026` | 7 | Pisa programme |
| W66 | `"Homology of matching complexes" "grid" site:arxiv.org/pdf/ -site:arxiv.org/abs/ integral homology` | 0 | No indexed result |
| W67 | `"The dimer problem for narrow rectangular arrays" 1982 R. C. Read 10.1007/BF02193034` | 14 | Read 1982 and DOI |
| W68 | `"Degree-ten mod-two homology" "three-row" matching grid` | 0 | No indexed result despite Git evidence |
| W69 | `"c4be8d96c6fd" OR "SCOPE-20261018-c4be8d96c6fd" OR "verify_grid10.cpp"` | 0 | No indexed result despite Git evidence |
| W70 | `"three-row" "grid" "273" homology "Shukla" "mod-two" complete integral homotopy` | 1 | Unrelated arithmetic at rStation |
| W71 | `"matching" "grid" "mod-two" "Chauhan" counterexample homotopy SCOPE project` | 13 | Broad indexes |
| W72 | `site:rstation.ai "grid matching complex" OR "homology of matching complexes" OR "three-row grid"` | 0 | No indexed result |
| W73 | `site:tamnd.github.io/math2 "2609.27366" conjecture OR "matching complexes of" homology` | 1 | Math 2.0 definition |
| W74 | `"matching complexes" "three-row" mathematics site:github.com OR site:gitlab.com OR site:codeberg.org OR site:gitee.com OR site:math.codex.org` | 1 | Unrelated gist and robots exclusion |
| W75 | `"grid matching complex" "homotopy" "2026" site:github.com OR site:arxiv.org OR site:resultary.org OR site:openproblems.ai` | 0 | No indexed result |
| W76 | `"matching complexes" "grid graphs" "counterexample" site:trureturing.org OR site:openreview.net OR site:mathstodon.xyz OR site:openproblems.ai OR site:rstation.ai OR site:research.google OR site:combinatorics.org` | 1 | Trureturing catalogue |
| W77 | `site:rstation.ai "matching complexes" wedge homology Shukla matching complex grid` | 13 | rStation arithmetic and Hodge hits |
| W78 | `site:math2.tamnd.com "matching complexes" "grid" OR "Chauhan" matching complexes` | 0 | No indexed result |
| W79 | `"degree-ten" "three-row" "homology" "matching complexes" Cartesian counterexample arxiv preprint` | 3 | Index and noise |
| W80 | `"matching complexes" "grid" "homotopy" site:formal-conjectures.org OR site:leanprover-community.github.io OR site:mathlib.org OR site:aristotle.harmonic.fun OR site:openai.com OR site:deepmind.google` | 10 | Mathlib dashboards |
| W81 | `"matching complexes" "homotopy" "3" grid graphs solved-conjectures AI formal math research repository "2026" github proof` | 16 | CSS and perfect subcomplex |
| W82 | `"matching complex" mathematics "GitHub" homology computational Betti combinatorial topology grids algorithms` | 16 | Clopen OP-00885 categorical |
| W83 | `"matching complex" "degree ten" "Euler" grid n=10 spheres math "Morse" AI 2026` | 2 | Unrelated and generic results |
| W84 | `"grid matching complexes" "counterexample" "Chauhan" "Sharma" "Shukla" proof paper ` | 0 | No indexed result |
| W85 | `site:clopen.solutions "matching complexes" "grid" Shukla` | 0 | No indexed result |
| W86 | `site:github.com/MColbrook "grid" "matching complexes" Shukla 2609.27366` | 16 | Unrelated and generic lists |
| W87 | `site:trureturing.org OR site:androma.org OR site:itsdavis.com OR site:mathlib.org "matching complex" homology of grid graphs wedge spheres` | 3 | Attribution and general catalogues |
| W88 | `site:github.com OR site:zenodo.org OR site:arxiv.org "matching complexes" "three row" homotopy "Euler characteristic" "singular"` | 1 | Unrelated gist |
| W89 | `"Chauhan" "Sharma" "Shukla" "matching complexes" counterexample wedge "proof" -site:borowiecki.dev -site:arxiv.org -site:scirate.com -site:arxiv.symmetricfunctions.com` | 15 | CSS author and reviews |
| W90 | `"matching complexes" "3×n" "grid graphs" homology proof counterexample 2026 -site:arxiv.org -site:borowiecki.dev -site:arxiv.symmetricfunctions.com -site:scirate.com -site:combinatorics.org -site:pith.science -site:themoonlight.io` | 18 | GSS and cut-complex papers |
| W91 | `"matching complexes" "3×n" "grid graphs" preprint university thesis "Mandi" -site:arxiv.org -site:borowiecki.dev -site:scirate.com -site:arxiv.symmetricfunctions.com` | 4 | Preprint listings |
| W92 | `"matching complexes" "Goyal" "Shukla" "Singh" 2026 counterexample general matching complexes grids 3xN "corrigendum"` | 16 | Publisher and metadata |
| W93 | `"Pratiksha Chauhan" "Samir Shukla" 2026 preprints December "matching" "complexes" November -site:scirate.com -site:borowiecki.dev` | 20 | Shukla and CSS |
| W94 | `"Shuchita Goyal" "Anchal Sharma" "grid" December 2026 "homology" meeting seminars -site:scirate.com` | 4 | Author indexes |
| W95 | `"Homotopy type" "matching complex" "3" grid graphs India meeting conference 2026 Betti December November Bangalore Mandi` | 20 | FroCo and GSS |
| W96 | `"matching complexes" "Pratiksha" conference 2026 site:youtube.com OR site:sites.google.com OR site:iitmandi.ac.in OR site:indico.sns.it OR site:atmschools.org` | 8 | Pisa and Shukla |
