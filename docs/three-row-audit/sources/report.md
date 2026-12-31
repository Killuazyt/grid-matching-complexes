# Source audit for *Matching complexes of three-row grids*

[Review index](../README.md) · Internal AI report on [revision ade4516](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper)

**31 December 2026 UTC · Independent AI check of the frozen research draft**

The audit covered all 23 citation commands in nine TeX files and all 16 entries in the bibliography on p. 19. All citation keys resolve. The 18 distinct bibliography URLs embedded in the PDF match the source file. I checked the cited versions against primary sources, with one access limitation for Jonsson’s 2005 supplement described below. Bracketed numbers refer to this draft. Source page numbers use the printed pagination unless stated otherwise.

**Finding.** The sources support the draft’s identification of the conjecture and its account of the retraction. No numbered citation in the frozen draft requires replacement. Two edits would make the paper more precise.

1. On p. 2, give the ranges in Chauhan, Sharma and Shukla explicitly and include Corollary 1.4. The top simplicial homology vanishing starts at $n=2$. It fails for $M_1=S^0$.
2. On p. 18, credit Jonsson’s proof of Theorem 4.2 for the particular generator of $\widetilde H_1(M(K_7))$. The manuscript’s integer calculation independently tests that known generator.

This is an AI source audit. It does not establish priority, certify the manuscript’s proof or software, or constitute human peer review.

## The conjecture and the withdrawn classification

**[5] Chauhan, Sharma and Shukla, draft pp. 1–2 and 15.** The [arXiv history](https://arxiv.org/abs/2609.27366) lists v1 on 23 September 2026. The [graph on p. 1](https://arxiv.org/pdf/2609.27366v1#page=1) is the finite Cartesian grid used in the draft. The [results on p. 2](https://arxiv.org/pdf/2609.27366v1#page=2) have different ranges.

| Result | Range | Conclusion for the ordinary matching complex |
| --- | --- | --- |
| Theorem 1.2 | $n\ge2$ | Reduced homology vanishes for $i\le n-2$ and $i=\dim M_n$, and is nonzero for $i=n-1$. |
| Theorem 1.3 | $n\ge3$ | $M_n$ is simply connected. |
| Corollary 1.4 | $n\ge3$ | Connectivity is exactly $n-2$. |

[Table 1 and Conjecture 4.1, p. 22](https://arxiv.org/pdf/2609.27366v1#page=22), concern the same grid. The table covers **every** $n=1,\ldots,9$. The reduced integral homology is free in degree $n-1$ with ranks $1,2,5,9,16,31,55,94,163$, respectively, and zero elsewhere. The authors use their equation (2) for $n=1,2$ and their table and simple connectivity for $3\le n\le9$. The conjecture predicts a wedge of $(n-1)$-spheres for all $n\ge1$. Theorem 1.2 leaves the degrees strictly between $n-1$ and $\dim M_n$ open. The draft distinguishes the least counterexample at $n=10$ from the first negative signed count at $n=17$. The latter test alone cannot locate the former.

**[8] Goyal, Shukla and Singh, draft p. 2.** The [journal record](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16) identifies *Electronic Journal of Combinatorics* 28(4), P4.16, published 5 November 2021, [DOI 10.37236/10496](https://doi.org/10.37236/10496). The record marks the article as retracted at the authors’ request.

- The retracted [Theorem 1, p. 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=2), predicted spheres in every degree from $n-1$ through $n-1+\lfloor n/9\rfloor$ for $n\ge1$. It already predicted degree ten at ten columns. [Question 20 and Conjecture 21, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25), respectively ask for a closed formula in three rows and propose a wedge of spheres for general rectangles without specifying one common dimension.
- The [corrigendum, p. 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27), gives **1 March 2025 as its submission date**. It supplies no separate publication or retraction date. Independent sets of a non-induced subgraph may cease to be independent in the ambient graph, invalidating the assumed inclusions. At $n=9$ the reported computation finds only degree eight, while the recurrence predicts both eight and nine.
- The [arXiv v2 withdrawal](https://arxiv.org/abs/2106.09915v2) is dated **26 November 2025**. The older [v1, p. 1](https://arxiv.org/pdf/2106.09915v1#page=1), calls the main claim Theorem 1.1. Its [p. 21](https://arxiv.org/pdf/2106.09915v1#page=21) uses Question 5.1 and Conjecture 1. Retain journal numbering and use the withdrawn result only as historical context.

## Earlier work and graph conventions

**[13] Jonsson, draft pp. 2–3.** The five-page [2005 supplement](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf) is dated 9 May. I read the rendered pages of the cached original. Its recorded archive capture is dated 21 November 2023. The archive could not be retrieved again during this audit and the former [KTH address](https://people.kth.se/~jakobj/doc/thesis/grid.pdf) returned HTTP 404. The [bibliography in Gupta et al.](https://link.springer.com/article/10.1007/s41468-026-00238-y) independently identifies the source. The following checks rely on the cached copy. Its SHA-256 digest is `719041e273fcaf47d70de74d9fa697416efc036495fb80d27e047183754a2cfe`.

- Theorem 2.2 on p. 2 varies one positive side length and fixes the other positive side lengths. It proves rationality of the face polynomial series and hence the reduced Euler series. With the source’s notation, the draft’s signed series is $1+G_{(3)}(-1,-x)$. Rationality of the full Betti series requires a further argument.
- Lemma 2.3 on p. 3 gives nonvanishing in degree $\lceil(N-4)/3\rceil$ when $N\equiv0,1\pmod3$. For $N=3n$ this is $n-1$. Theorem 2.4 on pp. 3–4 gives vertex decomposability of the $(N/3-1)$-skeleton when $3\mid N$. Page 1 distinguishes this property, $VD(n-1)$, from the stronger $VD^+(n-1)$ that gives a wedge in one degree. Corollary 2.5 on p. 4 gives **shifted** connectivity and homotopical depth $n-1$. Ordinary connectivity is $n-2$.

The proof of Lemma 2.3 on p. 3 appears to mislabel its reference to Theorem 1.2 on p. 1 as a corollary. For a three-row grid, the partition into $n$ three-vertex columns supplies the required paths directly. This numbering issue is internal to the supplement.

**[3, 15] Two rows, draft p. 2.** [Braun and Hough, P4.18](https://doi.org/10.37236/6212), [Definitions 1 and 3, pp. 2–3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v24i4p18/pdf#page=2), count interior rungs, so $D_r$ corresponds to the line graph of a two-row grid with $r+2$ columns. [Matsushita, P3.1](https://doi.org/10.37236/8480), [pp. 2–3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i3p1/pdf#page=2), counts all rungs. Footnote 1 explains the offset. Theorem 1.2 covers $n\ge5$ and $m\ge2$ in that paper’s notation. Proposition 1.4 supplies $1\le n\le4$.

**[9, 4] Related complexes, draft p. 2.** [Gupta et al., v2, Definitions 1.1–1.2 and Theorem 1.3, pp. 1–2](https://arxiv.org/pdf/2403.15298v2#page=1), require both coordinates to move along an edge in the categorical product. Their theorem takes $n\ge2$ and $3\le m\le5$. The draft title entry follows the [arXiv metadata](https://arxiv.org/abs/2403.15298v2). The PDF and [journal title](https://doi.org/10.1007/s41468-026-00238-y) add the article “the” before “categorical”. [Chandrakar et al., v1, Theorem 1.1 and §3, pp. 2–3](https://arxiv.org/pdf/2611.18058v1#page=2), study the subcomplex generated by perfect matchings of a $3\times 2n$ grid. Neither result decides the ordinary Cartesian problem.

## Connectivity and the torsion example

**[12] Haxell, Narins and Szabó, draft p. 15.** In [v3, p. 4](https://arxiv.org/pdf/1401.0169v3#page=4), the label is **Theorem 1.2**. The proof is in the appendix. For an $r$-uniform hypergraph $G$, a subgraph $J$ of its line graph, and a matching $M$ of $G$ contained in $V(J)$, the connectivity of the independence complex of $J$ is at least $|M|/r-2$. Take $J=L(G)$ and $r=2$. For an integer matching size $q\ge1$ the resulting integer bound is
$\lceil q/2\rceil-2=\lfloor(q-1)/2\rfloor-1$.
There is no bipartiteness assumption here. The authors trace the bound to work of Aharoni and Haxell.

The [v3 deposit](https://arxiv.org/abs/1401.0169v3) is dated 20 June 2016 despite the 2018 date printed inside the document. The [broader journal article](https://doi.org/10.1016/j.jcta.2018.04.004) uses [Definition 2.1 and the discussion immediately following](https://www.sciencedirect.com/science/article/pii/S0097316518300578) for $\eta=\operatorname{conn}+2$ and Theorem 2.2 for the matching complex bound $\eta(M(G))\ge\nu(G)/r$. Keep the draft’s version and numbering together.

**[14] Jonsson and Bouc, draft pp. 17–18.** [Jonsson, v1, Theorem 4.2, pp. 13–14](https://arxiv.org/pdf/1203.5641v1#page=13), attributes to Bouc the integral group $\widetilde H_{r-1}(M(K_{3r+1}))\cong\mathbb Z/3$ for $r\ge2$. Taking $r=2$ gives degree one for $K_7$, which eleven suspensions move to degree twelve. Equation (4) and the [proof on p. 14](https://arxiv.org/pdf/1203.5641v1#page=14) identify the same cycle $(12-23)*(45-56)$ up to orientation. The [preprint upload](https://arxiv.org/abs/1203.5641v1) in 2012 postdates the [2008 journal publication](https://doi.org/10.1016/j.jcta.2008.03.001).

[Bouc’s 1992 paper](https://doi.org/10.1016/S0021-8693%2805%2980054-7) uses the [poset of nontrivial partitions into singletons and pairs, p. 158](https://www.lamfa.u-picardie.fr/bouc/article-jofa.pdf#page=1). Its order complex is the barycentric subdivision of the matching complex. [Proposition 3, p. 169](https://www.lamfa.u-picardie.fr/bouc/article-jofa.pdf#page=12), gives the fundamental group at seven vertices. The [integral calculation on p. 180](https://www.lamfa.u-picardie.fr/bouc/article-jofa.pdf#page=23) and [Proposition 7 on p. 182](https://www.lamfa.u-picardie.fr/bouc/article-jofa.pdf#page=25) confirm the group, with $k=r-1\ge1$ in the general formula.

## Topological hypotheses

**[11] Hatcher, draft pp. 12–15 and 17.** The [Cornell online edition](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) uses printed pages nine below the PDF page indices counted from one. The following links point to the corresponding PDF pages.

| Source | Application and scope |
| --- | --- |
| [Lemma 4.6, pp. 346–347](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=355) | Cellular compression requires a CW pair in the domain. The target pair may be arbitrary with nonempty subspace. Relative homotopy must vanish in the cell dimensions outside the domain subcomplex, at every basepoint in the target subspace. This permits compression relative to the basepoint in the mapping cylinder argument. |
| [Corollary 4.24, p. 360](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369) | For a $b$-connected CW complex, suspension induces isomorphisms below $2b+1$ and a surjection at $2b+1$. With $b=n-2$ the endpoint is $2n-3$. Each further suspension adds two to the bound and one to the required degree. |
| [Theorem 4.32, p. 366](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375) and [Theorem 4.37, pp. 370–371](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=379) | Absolute and relative Hurewicz apply in degree $k\ge2$ with $(k-1)$-connectivity of the space or pair. For the ordinary relative isomorphism the lower space here is nonempty and simply connected. The general theorem’s quotient by the fundamental group action is therefore harmless. At the extension step $i=d+1,d+2$, the lower skeleton is $(i-2)$-connected and the pair is $(i-1)$-connected. Taking the boundary of an oriented disk gives compatibility of the two maps. |
| [Corollary 4.33, p. 367](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=376) | An actual map inducing integral homology isomorphisms between simply connected CW complexes is a homotopy equivalence. Reduced homology suffices here since the spaces are connected. A chain equivalence by itself would not meet the hypothesis. |
| [§3.B, p. 276](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=285) | The unnumbered relative Künneth formula following Corollary 3B.7 works over a principal ideal domain. For the pair $(A\times C_s,A\vee C_s)$ the tensor terms begin no earlier than $a+c+2$ and the torsion terms no earlier than $a+c+3$. Both spaces are simply connected, allowing successive relative Hurewicz applications. |

The [suspension and loop adjunction, p. 395](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=404), explains the extra step on draft p. 17. Collapsing the interval over a basepoint vertex identifies ordinary and reduced suspension up to homotopy. The unit into the loop space of the suspension is then $(2b+1)$-connected. Lemma 4.6 gives the required surjectivity for based maps out of finite CW complexes of dimension at most $2b+1$. The argument uses only surjectivity at the endpoint. Useful additional references are [Propositions 0.16–0.17, p. 15](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=24), for collapsing a contractible CW subcomplex and [Corollary 4.12, p. 351](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=360), for skeleton connectivity.

## Counting, reduction and verification methods

**[16] Oh, draft p. 3.** [Theorem 1, v1, pp. 3–4](https://arxiv.org/pdf/1901.07847v1#page=3), and its [journal version](https://doi.org/10.1016/j.disc.2019.01.022) give a weighted rectangular monomer–dimer recursion. As an arithmetic check, I evaluated the recursion with monomer weight $v=1$ and dimer weights $x=y=-1$. The extra column sign gives $-A_3$ in Oh’s notation. All 64 entries agree with the draft’s $A$. Summing incoming columns in each reflection orbit for one output representative reproduces all 36 entries of $B$. Iteration through $n=17$ reproduces the displayed first coordinates, including $a_{10}=271$, $a_{16}=1369$ and $a_{17}=-320$. This calculation is a specialization made for this audit.

**[1, 10] Reduction, draft p. 4.** [Bar-Natan, v1, Lemma 4.2, p. 5](https://arxiv.org/pdf/math/0606318v1#page=5), permits elimination of an isomorphism block in an additive category. [Harker, Mischaikow and Spendlove, v3, Definition 5.10, p. 28](https://arxiv.org/pdf/1810.04552v3#page=28), and [Proposition 6.6, p. 32](https://arxiv.org/pdf/1810.04552v3#page=32), discuss poset-graded reductions in a field-based setting. The draft separately supplies its integral and label compatibility arguments.

**[6] Crainic, draft p. 4.** [Sections 2.1–2.4, v1, pp. 1–2](https://arxiv.org/pdf/math/0403266v1#page=1), use the opposite sign for the contraction homotopy. Put $\Delta=(-1)^q\partial$ and $h_{\mathrm C}=-h$. Then $1+\Delta h$ is invertible because $\Delta h$ lowers the horizontal count. In the transferred differential $\pi(1+\Delta h)^{-1}\Delta i$, the term $-\pi\Delta h\Delta i$ becomes $+\pi\partial h\partial i$ because $h$ raises $q$ by one. Higher terms vanish after projection in the stated degree range.

**[7] Filakovský and Vokřínek, draft p. 12.** [Sections 3.5 and 3.9, v2, pp. 8–10](https://arxiv.org/pdf/2104.10152v2#page=8), describe cellular diagrams of simplicial sets and chain complexes using representables. Their contravariant convention corresponds to using the opposite indexing poset. The draft correctly treats this as background and proves its own realization lemma.

**[2] Bousquet-Mélou, Linusson and Nevo, draft p. 18.** [Section 2.2, v2, pp. 4–7](https://arxiv.org/pdf/math/0701890v2#page=4), constructs matching trees on independence complexes. [Proposition 5, p. 7](https://arxiv.org/pdf/math/0701890v2#page=7), proves acyclicity. Apply this to the line graph. The critical cell counts, differential and unit pivots belong to the manuscript’s computation.

The cited preprint years and locators should travel together. Journal records are also available for [Bar-Natan](https://doi.org/10.1142/S0218216507005294), [Bousquet-Mélou et al.](https://doi.org/10.1007/s10801-007-0096-x), [Harker et al.](https://doi.org/10.1007/s41468-021-00073-3) and [Filakovský and Vokřínek](https://doi.org/10.1007/s00454-023-00513-0). The theorem and section checks for these four works use the cited arXiv texts. I did not assume identical numbering across editions.
