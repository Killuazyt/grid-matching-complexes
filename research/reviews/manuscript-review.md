# Independent mathematical audit of the three-row grid manuscript

31 December 2026. This is an AI audit, with no independent human referee. I first read `research/proofs/graded-series.md` and `homotopy-type.md`, checked the connectivity argument they invoke, derived the transitions, and wrote separate executable checks. I then read all the English manuscript sources, including the new arbitrary-graph theorem. I deferred the repository review notes until after writing the assessment below.

The proof-note snapshots at commit [81242bc](https://github.com/Killuazyt/grid-matching-complexes/commit/81242bc910a76e0471a2982c7c134b9ded9e41a1) have SHA-256 prefixes `9819a7b59596` and `46e84fb6fd47`. Where the manuscript changed during this review, the ranges below refer to the version I read around 14:34 UTC or to the explicitly identified earlier version. The renamed denominator $Q$ is $Q_0$ in the proof notes.

## 1. What had to be checked

Three implications deserved separate scrutiny.

1. Individual homology tables for the eight boundary masks would not certify the transfer. The proof needs maps and chain homotopies that respect all the labels at once.
2. Even an integral chain equivalence on the full complex could miss attaching maps. The lift needs its vanishing hypothesis at the label of every relevant top cell and an actual map in the correct direction.
3. The new theorem about attaching another graph requires a wedge summand after desuspension. A stable retraction alone would leave this unproved.

I tested these implications algebraically and topologically. I found no counterexample to the stated conclusions. The points requiring clarification, including changes made during the audit, are separated from the proof checks below.

## 2. Labelled chains and the exact series

### The transfer and the quotient

In `graded-series.md` lines 43–138 and `chains.tex` lines 12–148 the old restriction for horizontal mask $H$ is $X(H^c)$. This complement is essential. Deleting a bit of $H$ enlarges that restriction. A label-preserving map acts on the old variable, and a map of degree $a$ acts with an extra $(-1)^a$ on a vertical copy. Substitution in the graded commutator gives the lift of $df-(-1)^afd$. The sign $(-1)^{r|H|}$ for an unsigned degree translation $[r]$ likewise checks out. Reflection reverses the selected horizontals, with sign $(-1)^{\binom{|H|}{2}}$.

Each splitting of an old restriction is integral because boundaries and homology there are free. The splitting need not preserve the old filtration. Every element of that copy already has the same new label. Replacing $d_X\ell$ by $d\ell$ adds only smaller horizontal labels. The paired subcomplex has a contraction preserving its new labels. For the splitting $K\oplus Z$, the section $z\mapsto(-h_Kfz,z)$ and homotopy $(k,z)\mapsto(h_Kk,0)$ satisfy the chain equations directly. In particular the chain map needed later from the small complex to the large one exists.

The correction to $d_X\ell$ in the quotient is $-(-1)^{\deg_X\ell}\partial\ell$. Starting at old degree zero it has positive sign. Every correction raises old degree and decreases horizontal size. Old degrees at least two have no representatives. This proves the two-term differential, including the sign of $\pi\partial h\partial i$. A term with three horizontal deletions would end in old degree at least two and hence vanishes. The vertical operation preserves the quotient equivalence.

The two-term splitting in `chains.tex` lines 154–169 uses exactly the stated injectivity and surjectivity. Explicitly $dy$ bounds in $K(S)$ because it bounds in $K$, and the cycle $z+a$ admits a homologous representative in $K(S)$. In $u'=u-w$ the correction may use the full mask, whereas the correction to $y$ is restricted to $S$. This proves both directions of the labelled basis change. These acyclic pairs must remain in later transfers because the two cells have different labels.

### The variable families

I checked the three residues, including $k=0$ and the first occurrence of the exceptional vertex. For $k=3r,3r+1,3r+2$ the respective values of $(p,l,|I|)$ are $(2r,0,2r)$, $(2r+1,1,2r+1)$ and $(2r+1,0,2r+2)$.

* In `graded-series.md` lines 199–303 and `states.tex` under $A_k$, elimination using $dr_i$ removes the $\beta_i$ for $i\ge1$ with unit pivots. The remaining $a_i$ form a filling basis, and $\beta_i-a_i$ represents $w_{i-1}$. The old restrictions at $3,6$ are acyclic. At horizontal singletons $1,2,4$ the respective fillings are $g_i,\beta_i,a_i$ where defined. For a negative pair representative the second-order term is the filling at the smaller bit minus the filling at the larger bit after projection. In residue zero the first-order terms on $a'_0,g'_0$ are $-z,+z$ and the second-order terms are $w_0,0$. This accounts for the exceptional mask $2$ at the next step. Keeping the two vertical lifts of $w_p$ gives the two end generators. No higher boundary uses a surplus vertical, so $s_k$ isolated generators at each of $3,6$ split off.
* In `graded-series.md` lines 307–436 and `states.tex` under $B_k$, the mask $6$ map is the delicate one. The vectors $w_{i-1}-w_i$ for $i\in I$ form the successive differences on the entire ordered basis, including $w_{-1}$ when it occurs. Adding $-w_l$ makes an integral basis by summing along the path from index $l$. In residue one $\gamma_1$ is absent at $6$, yet its full class $w_0$ is in the image by those differences. At $5$ the image omits exactly $w_{-1}$ in residue two. For $i\in I$ the second deletions before the change to negative representatives are $\beta_i-g_i,g_i-a_i,a_i-\beta_i$. The special filling $L_6$ at horizontal mask $1$ in residue zero gives $\delta z=0$ and $\delta u_0=e_1(w_0)-e_2(w_0)-z$. This produces $\gamma'_1=-z$. For the surplus verticals the retained $B_{k+1}[1]$ has the required homology isomorphisms on both $3,6$, so the splitting criterion applies to every pair using the same retained subcomplex.
* In `graded-series.md` lines 438–481 the path argument is valid, including $C_0$ and the one-letter word $4$. A run is indexed by its forbidden colour as well as by its positions. In the one-letter example the two singleton runs occupy the same position and have different forbidden colours. Each new edge has two different endpoint colours. Neighbouring old vertices share one run, and a run cannot contain nonconsecutive old vertices. The new word has $k+1$ letters and exactly $\lceil k/3\rceil$ copies of $2$. Keeping one vertical therefore leaves $k-\lceil k/3\rceil=\lfloor2k/3\rfloor$ copies of $J_7[2]$.

### Finite cases and signs

For $J_3$ the surplus vertical of mask $6$ can be corrected by $e_4$ because $4\subseteq6$. The analogous subtraction for $E$ uses $1\subseteq3$. For $D$ the three remaining horizontal labels are $5,6,7$ and the relation is $6-5$. For $G$ I independently obtained the following explicit correction to test the assertion at `graded-series.md` lines 515–526. Write $w=[e_1-e_2]$, $a=-(e_6-e_2,1)$, $c'=-(e_1-e_2,4)$, $y=(x_0,3)$, $u=(x_0,7)$. Fill $x_0$ at horizontal masks $1,2,5,6$ by $e_6,e_1,e_2,e_1$. Then

$$
\delta y=0,\qquad \delta u=y+a-c',\qquad d(v_3c')=c'-v_3w .
$$

Thus $u+v_3c'$ has boundary $y+a-v_3w$, supported at mask $3$. The original splitting argument was enough. The added calculation at the end of `states.tex` now makes the potentially hidden term visible.

### Formal elimination and the signed obstruction

From the transitions I get

$$
F=1+xb+2x^2sU,\qquad
(1-x-x^3)U=1+x^2+x^3+x^4\bigl(b+(1+2xs)C\bigr),
\qquad C=xtcF .
$$

Substituting $s=(x+x^2)/L$, $c=xs$, $b=s+1/(1-x)$ gives precisely the displayed $P,Q,R$. Since $Q(0)=1$ and $R$ has order ten, inversion in $x$ yields coefficients polynomial in $t$. Now $C(x,0)=0$ and $U(x,0)=(1+x^2+x^3+x^4b)/(1-x-x^3)$ is legitimate despite the initial Laurent coefficient ring. The explicit formula in the revised `series.tex` resolves this small expository concern. Positivity of $P/Q$ follows from $1+xb+2x^2sU(x,0)$, and $R/Q$ has leading coefficient $2$ in degree ten. This proves the exact support, the multiplicity $2^q$ at $n=10q,j=q$, and the inequality $b_{m+10,j+1}\ge2b_{m,j}$. The inequality gives the stated two copies of $\Sigma^{11}M_m$ by dimension matching once the wedge theorem is proved.

For `signed.tex` I recalculated the cofactor and determinant of $I-xB$, the complete vector $B^{16}e$, and the introduction's table. I obtained the numerator $(1-x)(1-x^3)$ and denominator $1-2x-2x^3+4x^4+2x^5+x^6$. The first negative signed value is $-320$ at $17$. Independently, assigning weight $(-1)^{|H|+[V\ne0]}$ to each new column with final occupied mask $H\cup V$ gives the same series at argument $-x$. The sign test misses the seven lengths $10,\ldots,16$.

## 3. From labelled chains to spaces

### Realization

The key hypothesis in `homotopy-type.md` lines 35–105 and `geometry.tex` lines 23–90 is $H_d(C(s))=0$ for every label of a degree-$(d+2)$ generator. In the construction of $W$, its $(d+1)$-skeleton at such a label has the same $H_d$ as the prescribed final chain complex there. It is already $(d-1)$-connected. Thus Hurewicz makes it $d$-connected, and a top cycle specifies an actual attaching sphere with the desired exact cellular boundary.

For the prescribed chain map, $Y_s^d$ has no homology below $d$ in positive degrees and is simply connected because the nonbasepoint cells have dimension at least two. For $i=d+1,d+2$ the lower skeleton $Y_s^{i-1}$ is $(i-2)$-connected at the label of the cell being extended. The second step uses the vanishing hypothesis and the sublevel homology isomorphism. Relative cellular approximation makes $(Y_s^i,Y_s^{i-1})$ $(i-1)$-connected. Hence both Hurewicz maps used in the square are isomorphisms, including $d=2$. The boundary of the relative class and the composed attaching sphere give the same top cellular cycle in $Y_s^{i-1}$, where there are no top boundaries. A based collar homotopy changes the boundary to the specified map while preserving the relative class. Choosing the extension at the cell's own label supplies one map valid on every larger sublevel. This answers the potential coherence objection.

### Comparison, width and desuspension

At a sublevel $U$ allowing edge $e$, the compatible part is exactly $Y(U\setminus e)$. The reduced mapping cone preserves level equivalences by the natural homology sequences and simple connectivity. Forgetting a vertex replaces a principal sublevel with the old principal sublevel allowing that vertex. Wedges commute with these operations. For the comparison with matchings, the arc from the new vertex to the basepoint is a subcomplex in the join triangulation, even though it is half a cell in the coarser suspension structure. Its collapse gives a homotopy equivalence on every sublevel that contains it and is unchanged off those levels. The cell for $\{e\}\cup\sigma$ maps into a cone of dimension at most its original dimension. The case $D=\{\varnothing\}$ works because the initial two poles are still present. The added labelling rule in `geometry.tex` lines 133–136 supplies the definition absent from the first manuscript version.

I checked the entire output in all eight rows of the width table, with both reflected forms as applicable. In the five width-two rows the only top label is $7$ and the full bottom homology is zero. In particular $C_0[2]$ has its top cell at $7$. The needed map goes from the wedge of small output models into the potentially larger cone complex. There is no claim that a single narrow model suffices after many transitions. Induction works by preserving wedges and zigzags of level equivalences. After forgetting labels each individual model has either zero reduced homology or free reduced homology in one degree. Hurewicz and homological Whitehead then give the stated wedge for the triple suspension.

For $n\ge3$ I verified the connectivity bound by the cone induction and checked all eight links in the special $3\times3$ order. The direct checks for $n=1,2$ agree with the formula. For example the second complex has face numbers $7,11,3$ in dimensions $0,1,2$ and each triangle has a free edge. For $n\ge3$ the improved connectivity is $n-2$, so the Freudenthal epimorphism includes the endpoint $2n-3$. The inequality $\lfloor3n/2\rfloor-1\le2n-3$ includes $n=3,4$. Lifting each suspended sphere map separately supplies a homology basis by naturality. The wedge of these maps is a homology equivalence of simply connected CW complexes. This last use of Whitehead is justified.

I checked the relevant versions of [Hatcher, Lemma 4.6](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=355), [Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369), [Theorem 4.32 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375), and [Theorem 4.37](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=380). The collapse and suspension conventions agree with [Proposition 0.17](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=24) and [Example 0.10](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=21).

## 4. Additional theorem on arbitrary graph attachments

I audited `continuations.tex` separately. This theorem requires the fully occupied label at the cut, even when the appended graph has torsion in its matching complex.

**Counting the returns.** One can avoid any issue about the formal variable for a continuation by computing only the weights of paths to the next $J_7$. Give every other stopping point weight zero. Denote the first-return series by $K$ and the corresponding hitting series from $J_3,C_0$ by $U_*,C_*$. The same transitions, with the terminal homology contributions erased, give

$$
C_*=xtc,\qquad
(1-x-x^3)U_*=x^4(1+2xs)C_*,\qquad
K=2x^2sU_*=tR/Q .
$$

Thus every first return has excess one, including both branches of the shortest path of length ten. Concatenation uniquely partitions a path ending in $J_7$ into first returns. The coefficient of $x^\ell t^j$ in $K^j$ counts exactly the copies with shift $\ell+j$. In the manuscript's formulation the terms independent of $y$ include paths stopped at nonreturn states, weighted by their terminal homology. They do not affect the coefficient of $y$.

**Persistence across the cut.** Keep all three grid bits until every added cross edge has been installed. On each indicated sphere every compatible sublevel for a cross edge contains only the basepoint. Its reduced cone adds nothing. Forgetting the grid bits and installing all edges of $H$ therefore yields $\Sigma^{\ell+j}\mathcal S\mathcal M(H)$ on that summand. When $H$ has no edges this is $S^{\ell+j+2}$, in agreement with the special convention after three desuspensions. These are statements about wedge summands up to homotopy. No canonical inclusion in the original matching complex follows.

**Dimension tests.** If $s$ cross edges are used, the number of grid and cross edges is at most $\lfloor(3\ell+s)/2\rfloor\le h$. There is a fixed matching of size $m+r$. The displayed connectivities $c,a$ follow, with $a=\ell-1$ when $r=0$. For the three inequalities it suffices to observe

$$
2c+1\ge m+r-3,\qquad 2a+1\ge2\ell+r-1,\qquad
a+c+2\ge\ell+r+\lfloor(m-1)/2\rfloor .
$$

The first two work because $m\ge\ell+\lfloor\ell/10\rfloor+2$ and $h\le2\ell$. For the last, $h\le m+2$ and $\ell+\lfloor(m-1)/2\rfloor-m-2=\lceil\ell/4\rceil-3\ge0$. This includes the tight parity case $\ell=11$ with even $r$.

**Desuspending the splitting.** For a finite based CW source $D$ and a $b$-connected based CW target $Z$ with $b\ge1$, apply the compression lemma to the reduced mapping cylinder of the unit $Z\to\Omega\Sigma Z$. Its relative homotopy groups vanish through $2b+1$ by Freudenthal. Adjunction gives precisely the required surjection on based mapping sets. Each of the two directions of the retraction has its own dimension bound, and all later simultaneous suspensions improve the bound. Naturality gives $(ps)_*=\mathrm{id}$ without requiring injectivity on homotopy classes. A homotopy inverse of $ps$ adjusts $p$ if desired.

Choose $s$ cellular by based cellular approximation. For its cofiber $C_s$, the split injection $s_*$ gives $\widetilde H_i(C_s)=\operatorname{coker}s_*$ in every degree, even with torsion. Van Kampen and Hurewicz make $C_s$ $c$-connected. The reduced [Künneth sequence for a smash product](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=285) puts the earliest tensor term in degree $a+c+2$ and the earliest Tor term one degree higher. Consequently $(A\times C_s,A\vee C_s)$ has zero relative homology through $a+c+1$. Both spaces are simply connected. Successive relative Hurewicz and compression now deform $(p,q)$ into the wedge. The two coordinate maps induce the isomorphism onto $\widetilde H_*(A)\oplus\widetilde H_*(C_s)$ by the split exact sequence. This proves the actual wedge splitting. The alternate proof in the earlier version using CW models with high first positive cells is also valid when products are handled as specified there.

## 5. Finite checks and their limits

My [separate checker](referee_check.py) was written before reading the repository transition checker. It imports no repository code. The [run log](referee_run.txt) was generated with CPython 3.12.14 and SymPy 1.14.0. With that optional dependency available, run from the repository root

~~~sh
python3 research/reviews/referee_check.py 64 15
~~~

* For $k=0,\ldots,64$, the five finite cases and all reflections, I constructed the raw transfer by adding edges as cones. Unit cancellation at equal masks gives a quotient map whose chain identity was checked on every raw generator. I supplied candidate output basis vectors in that quotient, tested their degrees, masks and full boundaries, and proved every diagonal label block unimodular by unit elimination. This covered 400 transitions and 58,158 output basis columns. A labelled isomorphism of this kind automatically restricts to all down-sets and their subquotients.
* A separate sweep through $n=15$ used alternating row order, interleaving vertical and horizontal edges and retiring each old vertex promptly. It used no transition family formulas to obtain the groups. Every terminal differential reduced to zero over the integers. In particular I obtained ranks $163$ at length nine, $(273,2)$ at ten and $(2739,1134)$ at fifteen.
* I checked the cleared polynomial identities symbolically and computed the signed specialization independently. An additional degree-counting transfer verified all 26 coefficients of the stored matching enumerator at length 17, including a total of 16,841,658,983,944 faces with the empty face.
* After these independent checks I ran the repository Euler, strip and graded-series commands read-only with Python 3.9.6. They passed. The graded-series command compares with the saved 150-column table. I did not regenerate the 22- and 150-column tables, rerun the full repository Morse and $k=100$ transition computations, or build the Lean development. I independently counted 288,721 raw cells for the manuscript's 308 unreflected cases through $k=100$. Counting cells alone does not verify those maps. My finite map verification ends at $k=64$.
* No finite check establishes the uniform transition identities or the geometric realization. The arguments in Sections 2–4 above address those issues directly.

## 6. Manuscript edits, attribution and scope

**Reproducibility issue, fixed during review.** The first `verification.tex` lines 24–26 asserted coefficientwise agreement of two matching enumerators. The old `check_euler.py` only compared the signed aggregate with the transfer and checked the coefficient file against the deletion algorithm that generated it. The amended `coefficient_rows` and revised check now perform the comparison for every length through 40. I inspected and ran the amended code. The manuscript now distinguishes the longer computations from the saved-table comparison.

**Expository points.** The revised geometry section explicitly specifies labels for suspended faces and calls the cup squares cohomological. The revised $G$ calculation, specialization at $t=0$ and reduced mapping cylinder resolve earlier ambiguities. For clarity, state that the source of the mapping-set suspension assertion is a based CW complex, and take $s$ cellular before forming the cofiber. In `states.tex` the phrase “excluded $w_{-1}$ in $M'$” is clearer as “$w_{-1}$ is absent from $M'$.” A run in $C_k$ carries its forbidden colour. The case $k=1$ illustrates why its positions alone are insufficient. These are local presentation points.

**Sources.** The [2026 preprint, p. 22](https://arxiv.org/pdf/2609.27366v1#page=22) states the single-dimension conjecture and records the ranks through nine. Its proved results on connectivity and vanishing at the highest simplicial dimension agree with this work. The earlier [journal article, pp. 2, 25 and 27](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=27) is retracted. Its corrigendum identifies the invalid use of independence-complex inclusions and the discrepancy at nine. The manuscript distinguishes the earlier broader conjecture from the 2026 one. I checked the [2005 Jonsson supplement](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf) from local page images because a fresh archive fetch timed out. Its Theorems 2.2 and 2.4, Lemma 2.3 and Corollary 2.5 support the statements attributed to it. The [categorical product](https://arxiv.org/abs/2403.15298v2) and [perfect matching subcomplex](https://arxiv.org/abs/2611.18058v1) papers concern distinct objects.

One direct attribution merits inclusion. The general matching-number bound in `geometry.tex` is $\lceil q/2\rceil-2$. This is the graph case of [Haxell, Narins and Szabó, Theorem 1.2, p. 4](https://arxiv.org/pdf/1401.0169v3#page=4), which traces it to Aharoni and Haxell. The short proof in the manuscript is valid. Optional background includes [Crainic, §2.4](https://arxiv.org/pdf/math/0403266#page=2) for the perturbation formula, with the opposite convention for $h$, and [Bousquet-Mélou, Linusson and Nevo, §2.2](https://arxiv.org/pdf/math/0701890#page=4) for matching trees. I also checked the stated contexts of [Bar-Natan, Lemma 4.2](https://arxiv.org/pdf/math/0606318v1#page=5), [Harker, Mischaikow and Spendlove](https://arxiv.org/pdf/1810.04552v3#page=18), [Filakovský and Vokřínek, §§3.5 and 3.9](https://arxiv.org/pdf/2104.10152v2#page=8), and [Oh, Theorem 1](https://arxiv.org/pdf/1901.07847v1#page=3). My targeted searches did not identify a later full solution of the same ordinary three-row problem. This search does not establish priority.

**Assessment before reading any internal reviews.** I found the integral formula, wedge classification, threshold, highest multiplicity and arbitrary-graph summand mathematically supported. The concrete coefficient-check mismatch in the first software description was resolved. I recommend the limited clarifications above, with particular attention to the hypotheses for compression and the general connectivity attribution. I have no unresolved mathematical objection to either central proof or the new summand theorem.


## 7. Follow-up on the revised English paper

I inspected the changes through 14:38 UTC. The SHA-256 prefixes of the section files in order were `03acd25c1b0a`, `3d5a034a7e46`, `f9e4cb72d835`, `b8dfdfe54d1f`, `667c9901bdde`, `a103ded4ca81`, `2ee0ee7496a0` and `4b1e86b4f4e7`.

* The clarifications in Section 6 of this report have been made. The new HNS, perturbation and matching-tree citations fit the claims. The shortest-return wording is now exact about which suffix is reflected. The bound of three concerns joining edges *used by a matching*. The total number of added graph edges has no such bound.
* The new corollary in manuscript Section 7 follows from [Jonsson, Theorem 4.2](https://arxiv.org/pdf/1203.5641v1#page=13), attributed to Bouc. Setting $r=2$ gives $\widetilde H_1(\mathcal M(K_7))\cong\mathbb Z/3$. Here $r$ denotes the parameter in the cited theorem. The matching number of $K_7$ itself is three. Since $d_{10,1}=2$, the two summands contribute $(\mathbb Z/3)^2$ in reduced degree twelve under every allowed attachment.
* I read `check_continuations.py` and ran its `check_K7()` separately. After 84 pivots the residual image in the quotient of the edge group is generated by three times a primitive cycle. The quotient by the original second boundary therefore has torsion of order three. Its remaining free rank is $105-84-1=20$, equal to the rank of the first boundary, so first homology has no free part. The displayed cycle generates. This is a correct separate check of the complete graph input. I did not rerun the hundred-column return-count loop. Adding its command to the initial list in manuscript Section 8 would simplify reproduction.

## 8. Comparison made after writing the independent assessment

I then read `research/reviews/first-review.md` and the linked `research/lemmas/transition-audit.md`. The earlier checklist highlights the two precise issues of using the fine join triangulation for the arc and the **natural** relative Hurewicz isomorphism for the prescribed boundary. I agree with both points. They were already addressed in my independent analysis above. The earlier computational audit uses a square basis made of lifts and pairs. My separate calculation constructs the raw cone, projects it by equal-label cancellation and checks a labelled integral isomorphism to the resulting quotient. The two finite checks have different ranges. Both test the full labelled differential. Neither supplies a general realization theorem.

Reading these earlier records did not change my assessment. They do not address the new arbitrary-graph theorem. That theorem received the separate analysis in Section 4 above. I found no outstanding substantive mathematical objection to Sections 1–7 of the revised English manuscript or to the two original proof notes. The residual suggestion concerning the command list is editorial. This assessment is internal to the AI-assisted project.
