# Independent mathematical audit of the threshold and the classification

**Scope.** I reviewed the supplied source of *Matching complexes of three-row grids*, §§1–6, with particular attention to the passage from chains to spaces. Line numbers below are source line numbers in the supplied version. I used no other reviews, project proofs, project programs, online sources or formal certificates. The three accompanying programs are independent finite checks. This is an AI-assisted mathematical review. It makes no claim of human peer review.

**Verdict.** I found no counterexample, incorrect transition, missing sign or unresolved topological step in the proof of the classification for the open strip. My conclusion is that the first failure is at ten, that the two ten-dimensional spheres are genuine wedge summands, and that the given multiplicities in *all* dimensions follow from the proof. There is no required mathematical correction in §§1–6. I give two optional clarifications below. I have treated the usual cellular approximation, Hurewicz, van Kampen, CW gluing and homological Whitehead theorems as background. Their applicability is checked below.

In the notation of the paper, the result I accept for every $n\ge1$ is
$$
 M_n\simeq \bigvee_{j=0}^{\lfloor n/10\rfloor}
 \bigvee^{\,b_{n,j}}S^{n+j-1},
 \qquad b_{n,j}=[x^n]\frac{P(x)R(x)^j}{Q(x)^{j+1}}.
$$
The exact polynomial expressions are rederived in part 4 below.

## 1. Statement and the two obstructions

**Introduction, lines 3–25, 34–91, 134–140.** A matching of size $q$ represents simplicial dimension $q-1$. Thus the coefficient of $x^nt^j$ in the size-normalized series gives dimension $n+j-1$. For $m\ge1$, increasing $(m,j)$ by $(10,1)$ raises that dimension by eleven. Multiplying the coefficient series by $R/Q$, whose coefficients are nonnegative and whose leading monomial is $2x^{10}$, proves the asserted two-copy suspension summand once the wedge theorem is established. The same leading term gives $b_{10q,q}=2^q$. The support argument in §5 handles all lengths between consecutive multiples of ten. The statements about attachments later in the abstract lie outside this audit.

**Signed count, lines 5–55, 60–76.** The sign of the empty face in reduced Euler characteristic is negative. After multiplication by $(-1)^{n-1}$, a matching contributes $(-1)^{n+q}$. For disjoint incoming and outgoing masks, one may use no vertical edge or exactly one of the available vertical pairs. The two possible pairs meet. The resulting signed factor is one minus the number available. A horizontal edge is charged once. In compressing the eight coordinates, one must sum over the input orbit for a single output representative. This gives exactly the six rows printed in the manuscript. I recomputed both the cofactor $L$ and the determinant
$$
D_0=1-2x-2x^3+4x^4+2x^5+x^6.
$$
An independent recursion removing an unmatched vertex or both ends of a matched edge gives the same signed counts through length twenty. The first negative term is $-320$ at seventeen. In particular, the positive value $271$ at ten does not decide the conjecture.

**Witness, lines 3–30.** A pair of intersecting grid edges uses three vertices, and a different pair in an induced matching of the line graph cannot share any of them. This gives the stated dimension bound. For the eight-cycle, the eight side triangles have two edges of one parity and one of the other. With the two cyclic orders in the proof their incidences are those of the belt of eight triangular faces of a square antiprism. The four caps triangulate the two squares. Equivalently, direct enumeration gives eight vertices, eighteen edges and twelve triangles with circular vertex links. The resulting connected closed surface has Euler characteristic two. Every listed triangle is a matching. Possible tetrahedra in the ambient complex play no role.

**Witness, lines 32–88.** The three cycles and two paths partition the thirty grid vertices. Numbering cycle edges from the specified first edge gives the marks in the figure. The join has dimension $3(2+1)+2(0+1)-1=10$. The eleven marked edges leave exactly the eight listed vertices uncovered. Those vertices are independent, so the mark is maximal even in the full grid. The reflected private edges at column four separate the two spheres. Their signed top chains have 6,912 facets each. The program `ten.py` checks every incidence over the integers and obtains the identity pairing after independently orienting the cycles. This proves two primitive independent classes. The next step supplies their geometric splitting.

**Witness, lines 90–117.** A large tile has no free vertex on the right and only the middle vertex on the left. The alternating free rows in a run of singles are always outside the middle. Thus all seams preserve maximality, including consecutive mixed seams. At the first different letter, either the earlier sign has a private edge or the earlier large tile uses a marked horizontal edge crossing the first single's right cut. The latter edge cannot belong to any factor of the other join. A proper prefix cannot have the same total length. It follows that no earlier deletion removes any face of a later sphere. Removing the open marked facet retracts the sphere punctured at one interior point onto the remainder by a radial retraction fixing the boundary. The attaching sphere is therefore null in the current deletion. The one-skeleton is connected because two distinct incident graph edges use only three vertices and a four-edge matching supplies an edge avoiding all three. All deleted facets have dimension at least two. Reverse attachment consequently splits a wedge, one sphere per word. The number of signed words is $2^j\binom{n-9j}{j}$, and their join dimensions are $n+j-1$.

## 2. Labelled algebra

**Chains, lines 3–72.** The first dummy mask 7 rules out precisely the unwanted initial horizontals. The previous occupied vertices constrain only the horizontal mask. The two vertical edges intersect. The orientation with the new vertical first, the old matching next and the increasing horizontal bits last gives both displayed differential signs. Each restriction is a subcomplex because the labels can only stay fixed or decrease along the differential.

**Chains, lines 74–97.** For a map of degree $a$, the horizontal parts of the commutator on a degree-$q$ element have signs $(-1)^{q+a}$ and $-(-1)^{a+q}$. On a cone, multiplication of the lifted map by $(-1)^a$ cancels the two base terms. The lifts preserve composition and the homotopy identities, also on every restriction. A shift by $r$ is compensated by $(-1)^{r|H|}$ on both the horizontal and corresponding vertical copy. Reflection changes only the ordering of the selected horizontal edges.

**Chains, lines 99–151.** The splittings exist integrally by splitting the surjections onto free boundary and homology groups in each horizontal copy. All basis elements of that copy have the same new label. Substituting the full $d\ell$ for $d_X\ell$ changes the basis by a unit triangular matrix in horizontal cardinality, with off-diagonal entries lowering labels. In the block decomposition, the section $(-h_K f,1)$ is a chain map since $d_K f+f d_Z=0$. The proposed homotopy has commutator $(k,z)\mapsto(k+h_K fz,0)$, exactly identity minus section times projection. In the quotient the replacement of an old degree-zero boundary has positive sign, because its lift has old degree one. Each further replacement raises old degree. Old degree two has no surviving representatives. This proves
$$
\delta=(-1)^q\pi\partial i+\pi\partial h\partial i
$$
with the second term available only from old degree zero. For an old degree-one noncycle $u$ its projection really is the class of $u-hd_Xu$. This distinction is essential at the exceptional entries of the next section. The cone lift applies to the resulting labelled equivalence.

**Chains, lines 153–172.** In the pair lemma, $dy=-dz$ and injectivity first yield $a$ in the smaller restriction. Surjectivity gives a representative $b$ there for $[z+a]$. Then $d(u-w)=y-a+b$ and $d(y-a+b)=0$. The two basis changes are triangular at their respective labels. The common retained complex contains all corrections, so several surplus pairs can be treated together. Automatic cancellation of such unequal-label pairs would lose information at the next column. The manuscript retains them.

## 3. All transition families, including the boundary indices

**States, lines 3–45.** Writing $k=3m+\lambda$, the three values of $p$ are $2m,2m+1,2m+1$, and the three values of $s_k$ are $2m,2m+1,2m+2$. In particular the exceptional residue one has $p\ge1$. This checks the empty ranges and the lower index $l$.

### Family A

**Lines 47–93.** The coefficients of the $\beta_i$ with $i\ge1$ in the relations are distinct unit pivots. Eliminate them, use the $a_i$ to fill all vertices, and retain $g_i-a_i$ and the extra $\beta_0-a_0$ in residue two. There is no top kernel. The identity $a_i-a_{i-1}=\alpha_i$ gives $[\beta_i-a_i]=w_{i-1}$. At masks 3 and 6 the two filling bases give acyclic complexes. At 5 the allowed vertices are filled except for $v_0$ in residue zero. At 0, 1 and 4 there are the vertices beginning at $l$, and at 2 all vertices. These eight checks verify the horizontal reduction hypotheses.

**Lines 95–132.** For a negative pair representative on bits $u<v$, its two-deletion contribution is filling at $u$ minus filling at $v$. The ordered fillings are $g_i,\beta_i,a_i$ at 1, 2, 4. For masks 3, 5, 6 this gives
$$
w_i-w_{i-1},\qquad w_i,\qquad w_{i-1}.
$$
For residue one at index zero only mask 5 occurs. In residue zero the unfilled $v_0$ gives first-order terms $-z,0,+z$ in this order. The second terms are $w_0,w_0,0$, using the full-complex projection along $a_0$. The claimed lift of $z$ has zero boundary. On a negative triple, the three negative pair representatives give coefficients $+,-,+$ at 6, 5, 3. All singleton targets of a possible second term have zero old degree-one homology.

**Lines 134–157.** The next first vertex is $z,w_0,w_{-1}$ in the respective residues. The old index advances by $1,0,1$, so the ranges agree with all three next models. Only mask zero is eligible for either vertical. In particular the exceptional label 2 meets both verticals. Keeping the copies over $w_p$ completes each of the two filling bases. Subtracting retained same-mask fillings from all surplus copies has no effect on any higher differential. Exactly $s_k$ copies remain at each of 3 and 6. This includes $k=0$, when neither surplus occurs.

### Family B

**Lines 159–210.** Elimination by the relations removes $\beta_i$ for positive indices and both end generators. The filling basis consists of the $a_i$ beginning at $l$. In residue one, $g_0=\gamma_1$ is a cycle of mask 5 and $a_0=0$. The inclusion at 3 has images $w_{i-1}$ and $w_p$. At 6 the images are consecutive differences and $-w_l$. This is a unimodular basis by successive propagation along the index interval, including the leftmost $-1$ when present. The exceptional $\gamma_1$ is absent at 6, present at 5. Thus at 5 one obtains $w_0,\ldots,w_p$, missing exactly $w_{-1}$ when it exists. Masks 1 and 4 are acyclic. At 2 only the residue-zero vertex $v_0$ can survive, and at 0 one has the original vertices. This independently verifies the needed restrictions.

**Lines 212–259.** The negative representatives defining the $e_j$ cancel the old degree-one sign. On $u_i$ the first deletion yields masks $6,5,3$ with signs $+,-,+$. The ordered second terms at 1, 2, 4 before the sign change are
$$
\beta_i-g_i,\qquad g_i-a_i,\qquad a_i-\beta_i.
$$
This gives precisely $e_1(w_i-w_{i-1})-e_2(w_i)+e_4(w_{i-1})$. In residue zero use $L_6$ at horizontal mask 1 to fill $v_0$. Then $\delta z=[a_0-L_6]=0$. In the displayed lift, the two residual full-mask terms have difference $a_0-L_6=dr_L$, so the final minus sign is necessary. In the triple at index zero the first term is $-z$ and the three unprojected second terms are $-g_0,g_0-a_0,a_0$. Their projections are $-w_0,w_0,0$ before negation. This verifies the claimed exceptional differential even at $k=0$.

**Lines 261–315.** The shifts of the old index are again $1,0,1$. In the first case $\gamma'_1=-z$ gives exactly the relation at index one. In the last case there is no $e_2(w_{-1})$, as required. Taking consecutive differences after retaining the first vector is unimodular. The first mask-6 pair and last mask-3 pair provide the end relations. I checked both surplus identities by expansion. The first telescopes to $d(r_L+\sum_{i=l+1}^j r_i)$, with no exceptional mask-5 term when $l=1$. The second equals $dr_{j+1}$ for $j<p$. In each, $du=E-y$ and $dU=E-F$ imply $d(U-u)=y-F$. The corrected lower generator respects its mask. The surplus consists of $s_k$ pairs of each orientation, exactly the copies of the two reflected path seeds.

### Path and intermediate states

**States, lines 317–362.** The seed has a single surviving proper restriction at 3, hence one horizontal generator at 4 and its full-label vertical. In a nonempty word each proper restriction is a forest, so there is no old degree-one target for a second deletion. Each old position gives an edge between the two runs that contain it, distinguished by the missing colours. Consecutive positions share exactly one run, and positions at distance at least two share none. For one position the two runs have different labels. This proves the incidence graph is a path also in this smallest case. For longer words, periodically extending the old colours gives the new word $q_2,q_3,\ldots,q_{k+2}$, since $q_{k+2}=q_{k-1}$. The number of middle-coloured vertices for $k=3m,3m+1,3m+2$ is $m,m+1,m+1$. Consequently there is at least one vertical. Keeping one leaves $k-\lceil k/3\rceil=\lfloor2k/3\rfloor$ surplus copies at 7. Changing path orientations or the vertex chosen for the retained vertical uses integral changes respecting the labels.

**States, lines 364–400.** In the input $J_3$, only the horizontal bit 4 is available. The mask-3 cone supplies the relation $e_4-e_3$, and subtracting $e_4$ from the mask-6 generator respects labels. In $D$, precisely 0, 1, 2 have degree-zero restriction homology. Their complements yield 7, 6, 5, and deletion on the triple gives the difference at 6 and 5. Neither pair is eligible for a vertical. In $E$, the degree-zero classes are at 7, 5, 6 and both proper inclusions are isomorphisms. This gives the two horizontal arrows, the mask-6 cone and a surplus mask-3 generator after subtracting $e_1$.

**States, lines 402–425.** The sole ordinary class of $G$ is $w=[e_1-e_2]=[e_6-e_2]$. Restrictions 3 and 6 map isomorphically to it. Masks 0 and 4 give degree-zero classes. At the other proper masks the complexes are acyclic. On $y$ the second term is $[e_1-e_6]=0$. For $u$, the first term is $+y$ and the terms at 1 and 4 before the representative sign change project to $-w,+w$. Thus $\delta u=y+a-c$. Adding the cone over $c$ gives exactly $y+a-V$, all at labels contained in 3. The retained complex has both end relations of $B_0[1]$. This also independently checks that the two-deletion term survives in this transition. Reflection preserves all the arguments by the reordering sign of §3.

## 4. Counting every dimension

**Series, lines 3–54.** Each coefficient at fixed length uses a finite sum of finite complexes, so the initial Laurent series in $t$ is well-defined. The three residues give $s=(x+x^2)/L$, $b=s+1/(1-x)$, $c=xs$. In particular $C=xtcF$. The terms from the two orientations in the first two families each contribute the factor two. Eliminating the intermediate states first gives
$$
 U=1+xU+x^2\Phi_E,\quad
 \Phi_E=1+xU+x+x^2b+x^2(1+2xs)C.
$$
This checks every power of the grading variable, including the shift by two in the input $D$.

**Series, lines 55–84.** Write $N=x+x^2$, $B=N+1-x^3$, $D=1-x-x^3$. Substituting $b=B/L$ into the two equations after elimination gives the following integer polynomial expressions.
$$
\begin{aligned}
P &= L^2(L+xB)D +2x^2LN\bigl(L(1+x^2+x^3)+x^4B\bigr),\\
Q &= L^3D,\\
R &= 2x^8N^2(L+2xN).
\end{aligned}
$$
Expansion gives all printed coefficients, and $PD_0=L(Q+R)$. The constant term of $Q-tR$ in $x$ is one, so its inverse has polynomial coefficients in $t$. Setting $t=0$ is now justified. In the equation for $F(x,0)$ the summand $1+xb$ is strictly positive in every coefficient and all remaining terms are nonnegative. Since $R/Q$ has nonnegative coefficients starting with $2x^{10}$, the exact support at excess $j\ge0$ is $n\ge10j$. This rules out holes and all unwanted lower and upper dimensions.

**Series, lines 86–140.** Put $U=1+x$ here, following the local notation. The factorizations of $K,E$ reduce to
$$
 R=2x^{10}U^2(L+2x^2U),\qquad
 P=L(1+x^2)(LD+2x^3UL+2x^6U).
$$
After choosing $i$ second terms of $K^j$ and replacing $D=L-x^4$, the power of $L$ downstairs is $2j+q+i+j+c+k$, exactly the printed $m$. The residual degree is $r-2i-4k-u-3v$. The convention for $H(0,k)$ handles $j=c=0$ and the empty sums. This reproduces both finite formulas. The first-order terms $K=1+5x+O(x^2)$ and $E=1+x+O(x^2)$ give the stated degrees and leading coefficients, including the difference with factor $E-1$.

## 5. The unstable realization argument

### The cellular lifting lemma

**Geometry, lines 3–39.** This is the critical extra step beyond integral homology. The source is restricted to a three-degree interval and its bottom group must vanish *at each label carrying a top generator*. The target may have lower cells and cells above the interval. I tested the proof against the possibility of a nonzero homotopy class with zero cellular degrees, the obstruction exemplified by a Hopf attaching map. The label-specific hypothesis eliminates that obstruction precisely at the extension where it could occur.

**Lines 42–52.** Starting from a wedge of $d$-spheres at their own labels permits any prescribed integral degree vector. At a top-cell label $s$, the $(d+1)$-skeleton is $(d-1)$-connected, and adding the top cells cannot change $H_d$. Its vanishing gives $\pi_d=0$ by Hurewicz, also for $d=2$. Now $\pi_{d+1}\cong H_{d+1}$ in that skeleton. The prescribed column is a cycle since the differential squares to zero. With no incoming top boundary in the skeleton, realizing its homology class realizes exactly the prescribed column. These maps are chosen within the permitted sublevel.

**Lines 54–62.** For the target $Y(s)$, a homology isomorphism from the source implies vanishing in positive degrees below $d$. Its $d$-skeleton has the same homology in those degrees and the same fundamental group, including when $d=2$ and when the complex has multiple vertices. The skeleton is connected since all paths needed between vertices can be taken in the one-skeleton. Inductive absolute Hurewicz therefore makes it $(d-1)$-connected. Each specified bottom cycle is represented by a based sphere there. The injection of top homology into cellular chains gives literal equality of the bottom columns.

**Lines 63–80.** For $i=d+1,d+2$, set $A=Y(s)^{(i-1)}$ and $B=Y(s)^{(i)}$. At the first extension the preceding argument gives $(i-2)$-connectivity of $A$. At the second extension the additional necessary vanishing is exactly
$$
 H_d(A)=H_d(Y(s))=H_d(C(s))=0.
$$
Here the first equality holds because $A$ now contains every $(d+1)$-cell. Relative cellular approximation makes $(B,A)$ $(i-1)$-connected. The first possible relative group is at $i\ge3$, and $A$ is simply connected, so no quotient by a nontrivial fundamental group action intervenes. Both Hurewicz maps in the displayed square are isomorphisms. The boundary convention agrees with the oriented boundary of the relative fundamental disk. In the lowest allowed case the two relative degrees are 3 and 4. There is no appeal to a stable approximation.

**Lines 81–97.** The element $f(e)$ belongs to the relative cellular group $H_i(B,A)$. The image of its connecting boundary in $C_{i-1}(A)$ is $df(e)$. The image of the fundamental class of the composed attaching sphere is $f(de)$, by cellular naturality of the map already constructed. Equality of these chains gives equality of classes by injectivity of $H_{i-1}(A)\to C_{i-1}(A)$. Absolute Hurewicz on $A$ now gives *based* homotopy of the two boundary maps. A collar realizes this homotopy with its image entirely in $A$, preserving the relative column and imposing pointwise agreement on the boundary of the new disk. This settles both the attaching map and the exact chain map. Each extension is made once at the cell's own label. Incomparable larger labels require no separate choices. Homological Whitehead applies separately on every simply connected sublevel.

### The geometric column and the width bound

**Geometry, lines 99–120.** For active vertex set $P$, the compatible subcomplex is the principal sublevel at $P\setminus e$. For $U\supseteq e$ its intersection with the old $U$-sublevel is the one at $U\setminus e$. A based labelled map gives one map of these cone constructions on the entire complex. At each allowed level both spaces in the inclusion are simply connected and the source is nonempty. The cone is simply connected by van Kampen, and the cofiber sequences give homology equivalences under level equivalences. Passing to reduced cones collapses a contractible basepoint arc. The hypotheses of homological Whitehead persist. At a forbidden level nothing is added. Forgetting a bit allows it in the old level, and adding an unused bit duplicates the old level. Reduced cones and these two relabellings commute with based wedges.

**Lines 122–146.** Inserting the horizontal cones in order 4, 2, 1 writes their coordinates in increasing order. Moving them past an old degree-$q$ cell contributes $(-1)^{q|H|}$, giving exactly the old-first horizontal differential. The vertical coordinate stays first. The base vertex of the actual grid is disjoint from every subsequently added edge. At an insertion, gluing the ordinary cone on the compatible matching complex to the old grid complex gives the actual enlarged complex. Collapsing the single interval from the old base vertex to the new apex produces the reduced cone. At allowed levels the interval is a contractible CW subcomplex. At every other level its only old point is the distinguished vertex. Thus this single quotient is a level equivalence on all levels simultaneously. At later insertions one applies the reduced operation to the previous zigzag and adds the next ordinary-to-reduced comparison. This avoids any need to identify the quotients with literal partial grids at intermediate stages.

**Lines 148–196.** For individual unshifted states, the only ones with degree-two cells are $A_k$ when $p>0$, $B_k,D,G$. All those cells have label 7 and the full degree-zero homology is zero. Thus each state can be realized after a shift of at least two. I separately recomputed the width bounds on the *entire output of one transition*. Before the common shift they are as follows.

| Input | Cell interval | Full degrees that can carry homology |
|---|---|---|
| $J_7$ | $[0,1]$ | 1 |
| $A_k$ | $[1,3]$ | 2 |
| $J_3$ | $[0,2]$ | 1 |
| $D$ | $[2,3]$ | 2 |
| $E$ | $[0,2]$ | 1 |
| $G$ | $[1,3]$ | 2 |
| $B_k$ | $[1,3]$ | 2 |
| $C_k$ | $[1,2]$ | 2 when the surplus is positive |

In each width-two row the upper cells have full label. Thus the displayed homology degree check suffices at every required label. The chain equivalence supplies a labelled map from the reduced wedge of models to the raw column, since each quotient has a labelled inverse up to homotopy. This is the necessary direction for the realization lemma. The source's width remains controlled even when the target has a long cellular complex. The operation commutes with wedges, so induction only uses this finite list of checks on one input at a time. No global width bound on the accumulated model is needed.

### Starting at four columns and finishing in all dimensions

**Geometry, lines 198–244.** The general connectivity argument decreases a chosen matching size by at most two when deleting the two endpoints of the new edge. The exact identity $c(q-2)=c(q)-1$ for $q\ge3$ justifies the induction. For $c=0$ the link is nonempty, for $c=1$ it is path connected, and in higher ranges the homology sequence and simple connectivity suffice. I enumerated the twelve edges of the three-column grid. The initial four are disjoint. In the order given, the eight link lists have sizes $2,4,3,5,4,5,7,8$, with exactly the listed members. Each has connected disjointness graph. Cone attachment from the initial simplex proves simple connectivity of $M_3$.

**Lines 245–260.** Every fourth-column sublevel contains the whole preceding grid. A compatible graph at an allowed insertion removes at most one vertex from those first three columns, even after other insertions. At least three of the initial four independent edges survive, giving connected link by the $q=3$ bound. Van Kampen gives simple connectivity of all eight targets individually. The fixed first-column vertical is present and has label zero in each.

**Lines 262–278.** Iteration for two, three and four columns yields the printed states. On shifting size down by one, $A_3$ contributes $(3,8,2)$ cells in degrees $2,3,4$. The two copies of $D$ including reflection contribute $(2,4,2)$, and the six isolated generators add six cells in degree three. More precisely the five bottom cells have label zero. In degree three the counts at labels $1,3,4,5,6$ are $1,7,1,2,7$, and all four top cells have label 7. Full $H_2=0$, and full $H_3$ has rank $3+6=9$. The projection from shifted augmented chains onto chains relative to the base vertex has kernel the two-term unit pair from that vertex to the empty face, both at label zero. Consequently every restriction of the composite has the requisite homology isomorphism. The realization lemma applies with $d=2$. It supplies a single level equivalence out of the entire wedge in the original dimensions.

**Lines 280–306.** Subsequent shifts are all nonnegative. The column functor preserves the whole zigzag and the fixed base vertex stays available. Upon forgetting labels each summand is simply connected and either acyclic or has free homology in one degree. For the latter, successive Hurewicz isomorphisms realize a homology basis by spheres. Homological Whitehead gives the wedge equivalence, also treating an acyclic summand by the map from a point. The same argument at length three uses its already proved simple connectivity. At two columns the three perfect matchings give all triangles. A two-edge matching leaves two vertices, so any edge of a triangle has a unique completion. One can collapse the triangles successively. The connected residual graph has first Betti number two. At one column the two points give $S^0$. Thus all low lengths and all subsequent dimensions are covered.

## 6. Independent finite checks and a second proof at ten

Run the following in this directory using Python 3.9 or later. The checks use the standard library with assertions enabled.

```
python3 -B ten.py
python3 -B grid.py
python3 -B arithmetic.py
```

* **ten.py** reconstructs the three-column link table, both oriented joins and their two marking cochains. It also gives independent deletion choices through length ten. These were found by a separate search with binary ranks as a heuristic. The verifier uses only actual edge sets, their intersections and integer counts. The small table of overrides merely selects a member of the current edge set. Every choice is checked. For ten columns, 229 distinct branching subproblems, of which 20 use an override, yield $273z^{10}+2z^{11}$. For lengths one through nine the polynomials are single monomials with coefficients $1,2,5,9,16,31,55,94,163$.
* **grid.py** inserts actual edges in two opposite within-column orders. It retains the occupied live vertices, checks the integral differential and its square, and quotients by unit pairs with equal labels. It then independently forgets labels in each principal restriction, checking that every final differential is zero after unit cancellation. All $2\cdot17\cdot8=272$ tests agreed with the restriction ranks predicted by the state models. In particular the full ranks are $(273,2)$ at ten and $(6352,6672)$ at seventeen. Equality of these finite rank lists gives a diagnostic for the algebra. The diagram equivalences and the infinite families use the proofs above.
* **arithmetic.py** checks the exact polynomial identities and both transfer matrix determinants, computes signed counts independently by vertex recursion through twenty, checks the introductory table, compares the formal series to the predicted state sums through one hundred and checks both finite binomial formulas through fifty-five. It also recovers 47,177,097 matchings at ten and 16,841,658,983,944 at seventeen, including the empty matching.

Here is why the short deletion certificate gives the full homotopy type at ten independently of the general transition argument. This uses the elementary cellular deletion idea also described in the manuscript's verification section, with independently found choices. For a live set $S$ of graph edges use a CW model with a distinguished vertex and record each additional cell of dimension $k-1$ by $z^k$. Set $U(\varnothing)=1$ formally. An edge incident to no other member makes the matching complex a cone, with polynomial zero. Otherwise choose $y\in S$. Let $A=S\setminus\{y\}$, and let $B$ consist of the edges in $S$ disjoint from $y$. Then one may take
$$
 U(S)=U(A)+zU(B).
$$
Indeed the union is the cone on the link attached to the deletion. Transfer the actual link map to the two CW models by homotopy equivalences and take a cellular representative. Its mapping cone gives the homotopy pushout. A nonempty link has a distinguished vertex. The interval from its image to the cone apex is a contractible CW subcomplex and collapsing it leaves one higher cell per additional link cell. Its image may lie in any component of the deletion. An empty link contributes an isolated vertex. The deletion is nonempty whenever this branching rule is used.

The resulting ten-column model has a nine-skeleton consisting of a wedge of 273 nine-spheres and only two ten-cells above it. The two independently checked cycles force rank at least two in degree ten. The cellular boundary out of $\mathbb Z^2$ must vanish. The nine-skeleton is eight-connected, so Hurewicz detects the two attaching maps by their degree vectors, both zero. This yields the claimed full ten-column wedge.

## 7. Editorial suggestions and limits

1. At the exceptional computation in the B family, one could remind the reader immediately before the two-deletion formula that projection of a noncycle means subtracting its chosen filling of the boundary. The proof currently states this rule earlier in the chains section and applies it correctly.
2. In the four-column argument, the five-entry degree-three label count above would make the shift and the use of the full label for the vanishing check particularly easy to verify. The existing total cell count and proof suffice.

I did not independently verify bibliographic priority, historical dates, external references, repository records, claimed outputs of other programs or any Lean development. I did not audit the attachment theorems in §§7–11. They supply no premise to the proof completed in §6. The general topological argument here is a mathematical check, without a machine formalization. Within the stated scope I have no outstanding mathematical objection.
