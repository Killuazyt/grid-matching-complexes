# Independent referee report B

> Internal AI review of the [frozen source](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper) · 31 December 2026 UTC · [Scope and follow-up](../README.md)

**Manuscript**  *Matching complexes of three-row grids*

**Version reviewed**  Frozen LaTeX sources identified to the referee as `ade4516`, dated 31 December 2026

**Recommendation**  Minor mathematical clarifications. Verify the literature and reproducibility claims separately before publication.

## Verdict and scope

I found no mathematical counterexample or unresolved gap in the signed disproof, the labelled integral chain classification, the actual homotopy equivalence, or the stated attachment theorem. In particular, the step from chains to spaces survives the test that a cellular differential alone would fail. At each transition the *source* of the realizing map is a short complex. Its bottom homology vanishes at every label used for its top cells. This forces injectivity of the absolute Hurewicz map needed to compare the two attaching maps. Performing that construction separately on each summand is essential.

The threshold is ten columns. The signed test first detects failure at seventeen. These statements concern the length parameter only. I make no finding about priority.

I read the specified manuscript sources in their entirety and checked the supplied text of Chauhan, Sharma and Shukla (CSS). I did not inspect the authors' programs, previous reviews, other project files, or the internet. The accompanying Python files are fresh tests. They use the standard library and do not import the authors' work. They check arithmetic, finite integral complexes and selected examples. They cannot check a homotopy equivalence or replace a proof for all lengths.

### Points to address in revision

1. **Qualify one historical statement.** At `introduction.tex` 109–111, give the ranges in CSS. Their top-dimensional vanishing is for $n\ge2$ and their simple connectivity result is for $n\ge3$. With no qualification the vanishing might be read as including $n=1$, where the grid has two incident edges and $\widetilde H_0(M_1)=\mathbb Z$ in top degree. This is a wording issue only.
2. **Make the attaching-map comparison fully explicit.** At `geometry.tex` 79–85, insert the injection $H_{i-1}(Y_s^{i-1})\hookrightarrow C_{i-1}^{\rm cell}(Y_s^{i-1})$. Both boundary classes have image $f(de)$ by cellular naturality. State that the right Hurewicz map provides a *based* boundary homotopy and the collar maps into $Y_s^{i-1}$. The underlying reasoning is valid as written. This addition would isolate the obstruction calculation for readers.
3. **Record the pointed conventions.** At `geometry.tex` 211–218 and `continuations.tex` 52–63, 88–100, specify a vertex as basepoint of each nonempty matching complex, including a disconnected $\mathcal M(H)$. Collapse its pole-to-pole interval in the unreduced suspension. Use pointed homotopy inverses for the underlying based CW equivalences. These choices exist and the edgeless case is already handled separately. No simultaneous inverse over the entire label diagram is needed.
4. **Prevent an overreading of functoriality.** At `geometry.tex` 100–107 and 195–209 it would help to write the actual comparison arrow for one new edge and to distinguish a labelled map from a family of separately chosen sublevel maps. At `continuations.tex` 96–111 the lifts exist for each fixed attachment. The argument gives no system of lifts compatible with all inclusions of graphs. The limitation at `verification.tex` 76–79 is appropriate.
5. **Keep computational evidence separate from the proof.** At `verification.tex` 35–40, make explicit that the residual block after 21 pivots is zero. A count of pivots by itself would not settle the rank or torsion. Line 40 appears intended to assert this. Pin the numerical runs to a source revision when possible. I did not verify the authors' code or the Lean artifact.

None of points 2–5 requires an additional mathematical hypothesis. The detailed audit follows in source order, with extra attention to the geometry.

## 1. Front matter and statement

### `main.tex` 1–93

- **1–45.** Formatting, theorem environments, metadata and cross-references carry no independent proof obligations.
- **46–64.** The tilde for homology and chains, the masks, the shift in interpretation from simplicial to cellular degree, and the distinct symbols for the two column operations are consistent when read with their definitions in the included files. The repository and date are provenance statements.
- **65–93.** The eight files appear in the proof order audited below. The front matter describes the draft as AI-assisted and does not claim external human review. No theorem depends on the bibliography formatting.

### `introduction.tex` 1–129

- **1–16.** The abstract correctly distinguishes the first failure from the later sign obstruction. Its statement about all intermediate dimensions needs the strict positivity in `series.tex` 71–77, which holds.
- **17–29.** CSS text lines 32–38 define the same Cartesian grid with $n$ vertices along the strip. Lines 2136–2147 give the integral table and exactly the single-dimension conjecture. The path convention, open boundary and inclusion of the empty face agree.
- **30–55.** The multiplicity of $S^{n+j-1}$ is the coefficient of $x^nt^j$ in $P/(Q-tR)$, with no extra sign or factor of $t$. The three degree conventions are size $q$, simplicial dimension $q-1$, and dimension $q+2$ in the auxiliary CW model. This accounts for three suspensions.
- **56–72.** Since $R/Q$ begins with $2x^{10}$ and has nonnegative coefficients, convolution gives $b_{m+10,j+1}\ge2b_{m,j}$. The target degree is $m+10+j+1-1=m+j+10$, exactly eleven higher than $m+j-1$. This is a wedge summand up to homotopy, without any claim that the standard grid inclusion is a section. At $n=10q$, the lowest monomial in the $q$th power gives $2^q$. At ten the ranks are 273 and 2.
- **73–89.** Every entry of all four tabulated rows agrees with independent expansion. In particular $21394-68696+4=-47298$ at twenty.
- **90–108.** The Jonsson, Braun–Hough, Matsushita and retracted-paper descriptions are context. CSS text lines 54–55, 2131–2133 and 2200–2201 confirm that a gap and withdrawal were reported. The exact former dimension, problem numbers, corrigendum and editorial status require the primary records listed below. No proof here invokes the withdrawn argument.
- **109–117.** CSS text lines 59–65 give the hypotheses noted above. CSS lines 2136–2141 confirm the integral ranks $1,2,5,9,16,31,55,94,163$. The categorical product and perfect-matching subcomplex are distinct questions.
- **118–129.** The outline accurately describes the proof dependencies. The sign computation can stand alone. The homotopy claim depends on the labelled reductions in addition to the series.

## 2. Signed obstruction

### `signed.tex` 1–66

- **1–15.** The empty matching contributes $-1$ to the reduced Euler characteristic and $+1$ to the matching polynomial. Thus the normalization is $(-1)^nZ_{G_n}(-1)$. A wedge of $r$ spheres in the conjectured degree gives $r$, including a possible contractible case with zero spheres.
- **16–31.** The incoming and outgoing masks must be disjoint. The vertical choices are none, the top pair if free, or the bottom pair if free. The two pairs cannot occur together. Each horizontal edge is charged exactly once in its first column. Closing at the empty outgoing mask implements an open boundary.
- **32–46.** Reflection fixes the starting vector. For a fixed target mask, summing over source masks in each orbit gives the displayed six entries of the corresponding row. The target orbit size must not be included. I regenerated all rows from the eight-mask rule and checked both target representatives of every two-element orbit.
- **47–53.** Repeated multiplication gives the listed values through sixteen and the full vector $(1369,-5739,-5151,1932,1371,1605)$. The next first entry is $-320$. Independent vertex deletion gives the same value without reflection compression.
- **54–63.** Direct permutation expansion of the principal minor and determinant gives $(1-x)(1-x^3)$ and $1-2x-2x^3+4x^4+2x^5+x^6$. The historical references are dispensable for the calculation.
- **64–66.** The assertion about seven missed examples uses the later classification. The sign argument itself already excludes the conjecture at seventeen. The alternative Euler counts at ten coincide.

## 3. Filtered chain mechanics

### `chains.tex` 1–171

- **1–24.** An augmented oriented face of size $q$ belongs to degree $q$. Inclusion of the empty generator ensures that $H_q$ computes reduced degree $q-1$. The integer masks introduced at line 6 denote bit patterns. The label condition gives a subcomplex for every lower ideal, in particular every principal ideal. A homotopy preserving that containment restricts along with the maps. A degree shift leaving the matrices unchanged is legitimate. For shift $r$, changing signs by $(-1)^{rq}$ on old degree $q$ identifies the usual signed shift.
- **25–53.** The old matching and the incoming row choices conflict precisely at $S\cap H$. The added vertical conflicts precisely at $H\cap V$. Horizontals in distinct rows are disjoint. In the diagram the old occupied rows have mask 3, the new horizontal mask is 4 and the new vertical mask is 3. This is an allowed matching.
- **54–73.** Moving a horizontal deletion past $q$ old edges gives $(-1)^q$. For a new vertical placed first, deleting that edge gives the original generator and deleting any other edge acquires a minus sign. Hence both formulas square to zero. When starting at $J_7$, only the empty horizontal set is allowed, after which the old mask disappears. The empty matching in every genuine column therefore has mask 0.
- **74–92.** For a homogeneous map of degree $a$, the two horizontal deletion terms in $d\widehat f-(-1)^a\widehat f d$ cancel. On a vertical generator the surviving expression is $(-1)^{a-1}\mathsf v_V(df-(-1)^afd)$, the lift of the commutator. This proves preservation of inverse homotopies as well as chain maps. Multiplication respects degrees of composition. A shift $r$ is compensated on horizontal copies by $(-1)^{r|H|}$, extended unchanged to the corresponding vertical copies. Reflection permutes distinct horizontal vertices of a simplex. Its permutation sign suffices.
- **93–106.** The citations supply context. Only the explicitly modelled, unshifted states require the two-term reduction. Their restrictions have free homology in old degrees zero and one, verified below. A claim that the truncated formula works for arbitrary complexes would require more hypotheses. The manuscript imposes the relevant restriction.
- **107–116.** Over $\mathbb Z$, split the sequence from cycles onto free homology and the sequence from chains onto the free boundary subgroup in the preceding degree. This provides representatives, boundaries and lifts in every horizontal copy. Choices need not be compatible across copies because the new label is constant inside one copy. The class of $u-hd_Xu$ is the claimed projection for a degree-one chain.
- **117–141.** Replacing $d_X\ell$ by $d\ell$ is triangular with identity diagonal ordered by horizontal cardinality. The new terms have labels contained in the old label, and the inverse is a finite triangular substitution with the same property. In the splitting $K\oplus Z$, the differential of $(-h_Kfz,z)$ is $(-h_Kfd_Zz,d_Zz)$, since $d_Kf=-fd_Z$. The displayed homotopy has commutator $(k+h_Kfz,0)$, the difference between identity and section after projection. The quotient therefore has a label-preserving chain inverse, which is the direction needed later.
- **142–151.** On a degree-zero old boundary the lift has degree one, so the replacement sign is positive. On a degree-one old boundary replacement raises the old degree to two, where there is no representative. Every further replacement lowers horizontal size, so this process terminates. The first-order term retains $(-1)^q$ and the only nonzero second-order term has the displayed plus sign. The vertical extension uses the same map and homotopy calculation as above.
- **152–171.** A pair with different labels can be essential on smaller sublevels. The class of $dy$ in $K(S)$ vanishes by injectivity, so $da=dy$ there. Then $z+a$ is a cycle, and surjectivity gives a cycle $b$ supported in $S$ with $dw=z+a-b$ in the full complex. Now $d(u-w)=y-a+b$. The basis changes and their inverses preserve the allowed labels. All simultaneous applications below use corrections inside the same retained $K$.

## 4. Audit of all state families

### `states.tex` 1–45

- **1–31.** The eight transitions close under reflection, including the terms that are acyclic only at the full mask. The homology stated here follows from the restrictions and basis calculations below. Acyclicity at the full mask is never used to delete a state before future columns are processed.
- **32–45.** For $k=3m,3m+1,3m+2$ the ordered pairs $(p,s_k)$ are $(2m,2m),(2m+1,2m+1),(2m+1,2m+2)$. Thus the cardinality of $I$, the formula for $b_k$, and the empty and exceptional ranges at $k=0,1$ all agree.

### `states.tex` 46–158, family A

- **46–68.** A vertex of mask 2 occurs only at $v_0$ in residue one. Every incoming generator there has a label containing 2. In particular $\beta_0$ is absent in that residue. Each top relation has differential $(v_i-v_{i-1})-v_i+v_{i-1}=0$. The state at zero is exactly the two vertical choices over the empty matching.
- **69–89.** In the full complex every $d r_i$ has a distinct coefficient $-1$ on $\beta_i$. Eliminate these generators and then use $a_i\mapsto v_i$, a triangular unit transformation. What remains consists of $g_i-a_i$ and, precisely in residue two, $\beta_0-a_0$. There is no hidden index in this basis. In the quotient $\beta_i=\alpha_i+\gamma_i$ and $a_i-a_{i-1}=\alpha_i$, giving the stated relation with $w_{i-1}$.
- **90–94.** At old masks 3 and 6 the respective fillings $a_i,g_i$ exhaust all vertices. At 5 only the $\beta_i$ are available. The unfilled $v_0$ occurs precisely in residue zero. Masks 0, 1 and 4 omit $v_0$ in residue one. Mask 2 has all vertices. None of these proper restrictions includes a top cell.
- **95–114.** Taking complementary masks gives the entire horizontal table. The extra $z$ really is in *new* label 2. Writing $w_{-1}=z$ in residue zero is temporary and does not add a generator to $M$.
- **115–132.** For the negative two-bit representative at $u<v$, the second-order contribution is the filling at $u$ minus that at $v$. The three differences are $g_i-\beta_i, g_i-a_i,\beta_i-a_i$. Projecting gives the displayed row. For $i=0$ in residue zero, the missing $\beta_0$ contributes zero filling. Then $g_0$ projects to $w_0$, $-a_0$ projects to zero, and the first deletions give $-z, +z$ for the outer two entries. In residue one only $b'_0$ occurs at zero. On the triple the simultaneous negative sign of source and target leaves the alternating boundary unchanged. Its potential second-order targets have no old degree-one homology.
- **133–147.** The successive vertex lists have lengths $p+2,p+1,p+2$, respectively. With the new index rules these exactly reproduce the vertex masks and ranges of all nonterminal generators of $A_{k+1}$.
- **148–158.** Each vertical can cone off the mask-zero copy of $M$, and neither can use $z$. After keeping the two generators over $w_p$, the retained generators of either vertical mask separately fill the entire new vertex group over $\mathbb Z$. The surplus generators may be cleared within their own masks. No higher differential mentions them, leaving $b_k-1=s_k$ of each. In particular there are no surplus terms at $k=0$.

### `states.tex` 159–295, family B

- **159–183.** Here $v_0=0$ in residue one means an absent vertex. The resulting $\gamma_1$ is a genuine zero-boundary generator of mask 5. The two endpoint relations are cycles because $d\alpha_l=v_l$ and $d\gamma_{p+1}=v_p$. The interior relations are cycles even in the exceptional case.
- **184–191.** Eliminate $\beta_i$ for $i\ge1$, $L_6$, and $R_3$ with their distinct unit coefficients. The $a_i$ for $i\ge l$ fill exactly the vertices. The remaining basis and the formula for $\beta_i-a_i$ are correct. At $l=1$, $w_0$ is represented by the cycle $\gamma_1$.
- **192–205.** At 3 the images are the consecutive basis elements $w_{i-1}$ and $w_p$. At 6 the differences $w_{i-1}-w_i$, together with $-w_l$, give an integral basis since one can recover every vertex of a path from any one of them by summing signed adjacent differences. For $l=1$, $\gamma_1$ is absent at 6, but the difference for $i=1$ still recovers $w_0$. At 5 the cycle $\gamma_1$ is present when needed and the image omits exactly $w_{-1}$ when that vector exists.
- **206–211.** The one-bit restrictions at 1 and 4 admit complete fillings. At 2 the only possible leftover is $v_0$ in residue zero. These give the horizontal table without any unspecified torsion group.
- **212–230.** New masks 1 and 4 use the isomorphisms from old masks 6 and 3. New mask 2 uses the injection from old mask 5. The negative convention for the old degree-one representatives compensates for the horizontal sign. Thus $\delta e_j(w)=w$ in each permitted case.
- **231–238.** New mask 1 corresponds to old mask 6, where $L_6$ can fill $v_0$ in residue zero. The difference from the chosen old mask 3 filling at new mask 4 is $a_0-L_6$, zero in the full homology because $a_0=\alpha_0$. This choice is needed to obtain the given display for $z$.
- **239–254.** The triple first gives signs $+,-,+$ at masks $6,5,3$. The second deletions yield $(\beta_i-g_i,g_i-a_i,a_i-\beta_i)$ in the order $(1,2,4)$. Changing to the negative representatives gives precisely the proposed $\delta u_i$. For the exceptional $u_0$, the unfilled middle term yields $-z$, while $-g_0$ projects to $-g_0+L_6$, hence to $-w_0$. The other projected classes are $w_0,0$. Consequently $\delta u_0=e_1(w_0)-e_2(w_0)-z$. This also checks the signs directly against $\delta^2=0$.
- **255–279.** The change from a full basis to the first vector followed by consecutive differences has determinant one. In residue zero the new first index is 1 and $\gamma'_1=-z$, so $u_0$ supplies the first relation. In residue one the first index is 0 and all the new $\beta'_j$ occur. In residue two the omitted image direction is $w_{-1}$, accounting for the absent new $\beta'_0$. The row-by-row indexing agrees with the stated relations.
- **280–290.** Mask 6 can use only masks 0 and 1, mask 3 only 0 and 4. Their two cone differentials are $w$ and $e_j(w)-\mathsf v_Vw$. Keeping the first pair for 6 and the last for 3 gives the two required end relations. Every other lower differential belongs to the retained complex and every other upper differential, after negation, has its lower partner with coefficient one plus terms in that same complex. The two inclusion isomorphisms give both hypotheses of the pair lemma at $m=2$.
- **291–295.** Each separated pair has top mask 7 and bottom mask 3 or 6. These are the stated $C_0[2]$ or its reflection. Forgetting labels would permit cancelling them, but doing so here would destroy the later returns.

### `states.tex` 296–342, family C

- **296–310.** A path has free degree-zero homology of rank one, killed integrally by the last generator. The added edge to a chosen vertex can be moved to any other by adding the path between them, which is permitted at mask 7. For $C_0$, only the restriction at 3 has nonzero homology. Its complementary mask 4 receives precisely one vertical, of mask 7. This is $C_1[1]$.
- **311–325.** Every proper restriction is a forest of induced runs with a component basis for degree-zero homology. No degree-one homology is available for the correction term. A horizontal triple cannot occur because no old vertex has mask zero.
- **326–335.** Each old vertex defines an edge between the two runs whose excluded colors differ from its own. A run has length one or two. A two-vertex run connects exactly the two consecutive corresponding new edges. Nonconsecutive old vertices cannot share a run, and two adjacent ones share precisely one. Thus there is a single path and no extra isolated vertex or cycle. Extending the old period, the new word is $q_2,q_3,\ldots,q_{k+2}$ for $k\ge2$, with $q_{k+2}=q_{k-1}$. At $k=1$ the two colors have the prescribed order after orienting the path.
- **336–342.** Only colors 1 and 4 receive verticals, each with full mask. There are $k+1-\lceil k/3\rceil$ such vertices, always at least one. Path differences and one retained vertical clear the others, giving $k-\lceil k/3\rceil=\lfloor2k/3\rfloor$ isolated generators. No two-bit horizontal generator can be coned by a vertical.

### `states.tex` 343–404, intermediate states

- **343–359.** The full complexes have respectively zero homology for $D$, one degree-zero class for $E$, and one degree-one class for $G$. The top differentials in $D,G$ are injective.
- **360–364.** With input $J_3$ the only nonempty horizontal mask is 4. The mask 3 vertical creates both its endpoint and the relation $e_4-e_3$. The mask 6 vertical over the point can be cleared by $e_4$, whose label is contained in 6.
- **365–372.** Only old masks $0,1,2$ give nonzero homology in the restrictions of $D$. Complementation produces the top at 7 with boundary the mask 6 generator minus the mask 5 generator. Both masks meet both verticals, giving exactly $E[2]$.
- **373–380.** The two inclusions from 5 and 6 into 7 for $E$ have degree one on the component group. New horizontal generators are the point and masks 1 and 2. Vertical 6 produces $G$ and the extra vertical of mask 3 can be cleared by the mask 1 generator.
- **381–393.** The copies of the degree-one class are at old masks $3,6,7$, the isolated points at 0 and 4. Deleting bit 4 from the triple has positive sign. The retained generators give the two endpoints, corresponding two relations and two horizontal generators of $B_0[1]$. The pair lemma needs no second-order simplification here. The differential of $y$ must land in the retained lower group.
- **394–401.** Using the specified fillings, $\delta y$ projects to $[e_1-e_6]=0$. In $\delta u$, the middle singleton has no old degree-one homology. The other two contributions are $a$ and $-c$. The change $u'=u+\mathsf v_3c$ then gives $du'=y+a-\mathsf v_3w$. This new lower basis vector is supported entirely in mask 3.
- **402–404.** Each transition has finite output for each input index. Induction on the number of columns gives finite direct sums of these states and hence integral freeness.

## 5. Rank series

### `series.tex` 1–84

- **1–19.** Formal series in $x$ with Laurent-polynomial coefficients in $t$ accommodate all shifts. The term at $n=0$ is exactly the unshifted $J_7$ contribution. No assertion about a negative-dimensional topological sphere is needed.
- **20–32.** The factor $(x/t)^m$ removes the baseline size, so $\Phi_{J_7}=F$. First differences of $s_k$ repeat $1,1,0$ starting at $k=1$. Also $c_0=0$ and $c_k=s_{k-1}$ for $k\ge1$, giving the three generating functions.
- **33–44.** The translation by one in the continuing families offsets one power of $t^{-1}$, while translated branches at shift two acquire $xt$. Reflection supplies the factor two in the first two recurrences. Iteration is valid coefficient by coefficient because the remainder is divisible by an arbitrary power of $x$.
- **45–61.** Eliminating $D,E,G$ gives $U=1+xU+x^2+x^3U+x^3\Phi_G/t$. Inserting $\Phi_G=t+x\Phi_{B_0}+xtC$ gives exactly the displayed relation for $U$, with no extra factor of $t$ on $C$. The first line for $F$ follows at once from $\Phi_{A_0}$.
- **62–70.** Substitute $C=xtcF$. The coefficient moved to the left is $2t x^7sc(1+2xs)$ before clearing $L^3$. I verified both polynomial identities by exact integer expansion.
- **71–78.** The solution is unique in the indicated formal ring because $Q(0)=1$ and $R(0)=0$. It has no negative $t$-powers. Only after this observation is specialization at zero used. The coefficients of $1+xb$ are strictly positive in every degree, and the remaining term is nonnegative at $t=0$. Since $R/Q$ is nonnegative with initial monomial $2x^{10}$, every asserted degree occurs and no others occur.
- **79–84.** The displayed signed specialization is an exact polynomial identity. The two terms in degree ten agree with an independent integral calculation described below. No inference about attaching maps follows from this calculation alone.

## 6. From labelled chains to spaces

### `geometry.tex` 1–40, precise scope of the realization lemma

- **1–9.** The warning using $\mathbb{CP}^2$ is substantive. It and $S^2\vee S^4$ have equal cellular boundary matrices and different cup squares. With the single full label their common chain complex has nonzero bottom homology at the top label, so the lemma excludes this example.
- **10–22.** For a cell of label $s$, its attaching image must be in the lower-dimensional skeleton of the principal subcomplex at $s$. With a single zero-cell and no one-cells every principal subcomplex is simply connected, including a subcomplex consisting of the point alone. A map preserving each principal subcomplex is a single map on the whole CW complex. This is stronger data than unrelated equivalences of all those subcomplexes.
- **23–40.** The condition is on labels that actually support source cells of dimension $d+2$. No vanishing at every smaller label is implicit. The target can have cells in more dimensions. The source is required to have the given cells and based attaching maps. Both features are used.

A useful test for a possible weakening is to take two ordered labels $s<t$. Give a 2-cell and a 4-cell label $s$ with zero cellular differential, then add a 3-cell at $t$ killing the 2-cell by degree one. At $s$ one may attach the 4-cell trivially or by the Hopf map into the 2-sphere. Both choices give the same labelled chains and zero bottom homology globally, but the subspaces at $s$ have different cup products. Thus global vanishing alone would be insufficient. In the manuscript all top labels in the width-two outputs are the full mask, as required.

### `geometry.tex` 41–91, construction and obstruction check

- **41–46.** A vector of degrees into a wedge of $d$-spheres is realized by pinch maps and sphere maps of the specified degrees, all based. Every attaching choice can be made inside the permitted subwedge. At a top label, adding cells above dimension $d+1$ cannot affect $H_d$. The $(d+1)$-skeleton there is $(d-1)$-connected by cellular approximation, so the prescribed vanishing forces $\pi_d=0$ by absolute Hurewicz.
- **47–52.** The proposed column of the next differential is a cycle by $d_C^2=0$. It lies in degree $d+1$ of that same skeleton. As the skeleton is $d$-connected, Hurewicz realizes its class by a based $(d+1)$-sphere. There are no cellular boundaries in that top degree. Its degree vector is consequently the *exact* prescribed chain. There is no hidden freedom to alter a label by choosing a representative in a larger space.
- **53–60.** For any label, the homology isomorphism from the short complex implies vanishing of the target's positive homology below $d$. Passing to the $d$-skeleton preserves these groups, including $H_{d-1}$. Simple connectivity and successive Hurewicz isomorphisms give $(d-1)$-connectivity of that skeleton. Thus the specified image of each bottom generator, a cellular cycle, is realized there. Equality of homology classes is equality of top cycles. Cells of the target of dimension below $d$ pose no further obstruction.
- **61–66.** Put $B=Y_s^i$ and $A=Y_s^{i-1}$. At $i=d+1$ the previous argument gives $A$ the required $(i-2)$-connectivity. At $i=d+2$ use the additional vanishing $H_d(Y(s))=0$ and the unchanged group in the $(d+1)$-skeleton to obtain $d$-connectivity. Every relative disk of dimension less than $i$ compresses into $A$ by cellular approximation. Hence the pair is $(i-1)$-connected.
- **67–78.** The relative Hurewicz map $\pi_i(B,A)\to H_i(B,A)$ is an isomorphism because the pair has the stated connectivity and $A$ is simply connected. In particular there is no quotient ambiguity from a fundamental group action. At the endpoint $d=2$ the first relative group is in degree **3**, and the corresponding absolute group is $\pi_2(A)$ for simply connected $A$. The second relative group is in degree 4 with $A$ 2-connected. The boundary square commutes by orienting the boundary sphere as the boundary of the relative disk. It uses compatible choices of cellular orientations.
- **79–85.** Let $g$ be the map constructed on the lower skeleton and $\alpha_e$ the attaching map of the source cell. Choose $u\in\pi_i(B,A)$ with relative Hurewicz image $f(e)$. The natural map
  $$
     j:H_{i-1}(A)\longrightarrow H_{i-1}(A,A^{(i-2)})
        = C^{\rm cell}_{i-1}(A)
  $$
  is injective since $H_{i-1}(A^{(i-2)})=0$. By the definition of cellular boundary, $j\partial f(e)=d_Y f(e)$. By naturality for the map already built, $j(g\alpha_e)_*[S^{i-1}]=f(d_Ce)$. The chain-map identity identifies these elements. Injectivity of $j$, commutativity of the boundary square and injectivity of absolute Hurewicz identify $\partial u$ with $[g\alpha_e]$ as based homotopy classes. A based homotopy between the two boundary maps in $A$ supplies a collar on the disk, relative to the distinguished basepoint. This keeps its relative homology class fixed while making the boundary agree literally. It gives a cellular extension landing in $B$ and realizing the prescribed column. This is the central step of the entire proof.
- **86–91.** Each cell has a unique assigned label. Its existing boundary lies in the sublevel for that label and the extension is made once there. All larger labels use the identical extension. This avoids any compatibility problem on overlaps. The resulting restrictions induce the prescribed integral homology isomorphisms and both spaces are simply connected CW complexes. Homological Whitehead therefore applies to each restriction. The construction supplies one labelled map, without requiring a labelled homotopy inverse.

### `geometry.tex` 92–118, adding and forgetting vertices

- **92–99.** For active set $I$, the compatible cells for an edge with endpoints $e\subseteq I$ form $Y(I\setminus e)$, including the basepoint. The reduced cone contributes one cell of dimension $q+1$ per compatible nonbasepoint $q$-cell and no independent apex cell. Its base and all lower cone faces have the permitted labels. Erasing a bit preserves containment, and an initially unused bit changes no attaching maps.
- **100–107.** At $U\not\supseteq e$ no new nonbasepoint cell is permitted. At $U\supseteq e$ one obtains the reduced cone of the inclusion $Y(U\setminus e)\to Y(U)$. A single labelled based map gives a strictly commuting square of these inclusions and hence a cone map. The cofiber exact sequences give a homology isomorphism when the original restrictions were equivalences. All spaces have a point as their one-skeleton, so Whitehead upgrades this to a homotopy equivalence. Forgetting bit $b$ selects the former sublevel $U\cup\{b\}$. Introducing a fresh bit selects the old sublevel obtained by deleting that bit. The compatible subcomplex of a finite based wedge is the wedge of the compatible subcomplexes, and the reduced cone preserves that wedge. These facts justify iteration on a zigzag of maps in either direction.
- **108–118.** Orient a cone coordinate so that the face on its base occurs with positive sign. Then a new differential is $z-e\,dz$. With horizontal additions in order $4,2,1$, the cone coordinates occur at the front in increasing row order. Passing them across a $q$-cell contributes $(-1)^{q|H|}$, giving exactly the horizontal signs in the algebra. The vertical coordinate remains first. The two verticals intersect and yield no double-vertical term. The previous shift isomorphism handles every common translation used later.

### `geometry.tex` 119–161, comparison with the actual matching complex

- **119–133.** The simplicial join with a two-point complex has a useful coarser CW structure. Take both suspension poles as zero-cells and use the product of the interior of each nonempty simplex with the open interval for its other open cells. The closed simplex times the interval with its ends collapsed to poles is a ball, with boundary consisting of the poles and corresponding proper faces. A one-vertex simplex gives an interval. The nonbasepoint pole accounts for the empty face. This works also for $K=\{\varnothing\}$, when the simplicial join is just two points. Two reduced suspensions give dimension $k+2$ for a face of size $k$. Subcomplexes inherit this structure.
- **134–143.** Occupied endpoints of faces are monotone under inclusion. After a new matching vertex is added, the permitted enlargement of the abstract simplicial complex is $K'=K\cup(e*D)$, where $D$ contains the empty face. Distributivity of the simplicial join over that union gives the displayed pushout before the outer suspensions.
- **144–153.** Write $p$ for the basepoint pole. Inside the ordinary cone $|e*(S^0*D)|$, quotienting the whole arc $[e,p]$ identifies its apex with the basepoint and collapses the basepoint ray. This is exactly the reduced cone in the pushout. The resulting map has direction
  $$
    \mathcal S(K')\longrightarrow
    \mathcal S(K)\cup_{\mathcal S(D)} C_*\mathcal S(D).
  $$
  At every level permitting the new edge, the arc is a contractible **subcomplex in the finer simplicial triangulation**. Its inclusion there is a cofibration, so collapsing it is a homotopy equivalence. At a level excluding the edge its only intersection with the old sublevel is the basepoint, and restriction is unchanged. One need not pretend that the half-arc is a cell of the coarser structure. For cellularity in that structure the face $\{e\}\cup\sigma$ maps into the cone on the closed suspended $\sigma$, of dimension at most $|\sigma|+1$ before the outer suspensions. For empty $\sigma$ this gives the other pole's cone interval. Smashing with the two sphere coordinates preserves the reduced pushout and commutes with the reduced cone. This argument covers the case in which $D$ has only the empty face.
- **154–161.** The fictitious mask blocks the initial horizontals. Coning on the basepoint alone adds no cell. Forgetting the fictitious vertices changes the label of the initial sphere to zero, exactly the model for the genuine empty matching. After that step the preceding comparison works edge by edge, with one map on the ambient space at each step. Functoriality propagates the zigzag. It does not rely on a natural choice of inverses to the collapses.

### `geometry.tex` 162–219, applying the lemma without assuming global shortness

- **162–168.** The only unshifted states that can have degree-two cells are $A_k,B_k,D,G$. All such cells have mask 7, and the full degree-zero homology of each of these states vanishes. Every other state has width at most one. Adding at least two degrees therefore permits the indicated based realizations.
- **169–194.** It is necessary to check the *whole output for one input*, since another summand could otherwise reintroduce bottom homology at the label of a top cell. My recalculation follows. Ranges precede the common shift.

| Input | Output range | Full homology relevant to the test |
|---|---|---|
| $J_7$ | $[0,1]$ | Width one |
| $A_k$ | $[1,3]$ | All nonzero homology is in degree two |
| $J_3$ | $[0,2]$ | Only the added $J_6[1]$ contributes |
| $D$ | $[2,3]$ | Width one |
| $E$ | $[0,2]$ | Both contributions are in degree one |
| $G$ | $[1,3]$ | $B_0[1]$ has homology in degree two and $C_0[2]$ is acyclic |
| $B_k$ | $[1,3]$ | Only $B_{k+1}[1]$ contributes, in degree two |
| $C_k$ | $[1,2]$ | Width one |

  Every width-two row has full-mask top cells, including the shifted acyclic pairs. Reflection fixes that mask. Thus the full homology calculation in these rows is exactly the required sublevel calculation.
- **195–204.** Set $W$ equal to the wedge of the output models and $Y$ equal to the geometric operation on the old model. The source has the requisite short range, after the common shift. The labelled chain contraction in the algebra has an actual reverse chain map via the section of the quotient and the inverse basis changes. This gives $C_*(W)\to C_*(Y)$ in the required direction with isomorphisms on every sublevel. The possibly greater width of $Y$ causes no problem in the realization lemma.
- **205–210.** Inductively apply the column operation to the previous zigzag. On its wedge end perform the just-proved labelled equivalence for each summand separately. Their finite wedge is a level equivalence. This uses neither a simultaneous contraction of all future cells nor a width restriction on the total answer after many steps.
- **211–219.** A simply connected acyclic CW complex maps by a homology equivalence to a point. For a simply connected complex with one free reduced homology group, successive Hurewicz isomorphisms below that degree and then in that degree yield a based wedge of spheres mapping by a homology equivalence into it. Whitehead applies. For nonempty $M_n$, collapsing the interval over a chosen vertex identifies the two poles and produces the reduced suspension. This interval is a contractible subcomplex of the simplicial join. The comparison thus gives a sphere decomposition after three suspensions. Actual desuspension remains a separate step.

### `geometry.tex` 220–285, simple connectivity and unstable sphere maps

- **220–230.** A specified matching of size one or two guarantees nonemptiness, which is all the bound asks in those cases. The initial simplex on the specified matching is contractible. The induction concerns all finite graphs carrying that many specified disjoint edges.
- **231–239.** A newly introduced edge excludes at most two edges of the initial matching. The link is precisely the previous matching complex on the graph with those endpoints removed. Since $c(q-2)=c(q)-1$, the induction gives the required link connectivity. For $c(q)=0$ a nonempty attaching set suffices. For $c(q)=1$ the link is path connected and van Kampen applies. For greater connectivity van Kampen still gives simple connectivity, and the reduced Mayer–Vietoris sequence gives vanishing up to $c(q)$. Repeated Hurewicz then finishes. Taking alternate edges on a spanning snake gives $\lfloor3n/2\rfloor$ disjoint edges, with $c(6)=1$ at $n=4$.
- **240–259.** I recomputed the eight link lists from scratch, reading the left column first. The four starting edges are disjoint. Each list contains exactly the earlier edges disjoint from the next one. Each disjointness graph is connected. For instance, in the list for 58, vertex 47 connects to 12, 23 and 36, and 14 connects to 23. Thus attaching each successive cone preserves simple connectivity. The twelve edges exhaust the grid.
- **260–267.** Combining the direct fundamental group argument with vanishing below $n-1$ gives $(n-2)$-connectivity for $n\ge3$. When $n=3$ this already follows from simple connectivity. The largest simplex has at most $\lfloor3n/2\rfloor$ vertices. Hence $i\le\lfloor3n/2\rfloor-1\le2n-3$. The last bound can be sharp for the simplicial dimension at three and four columns.
- **268–277.** For a $b$-connected based CW space with $b\ge1$, Freudenthal gives surjectivity through degree $2b+1$, inclusive. Here $b=n-2$. At the next stages the connectivity increases by one, so the admissible upper bound increases by two while a required sphere degree increases by one. The classes of the maps of the individual wedge spheres into $\Sigma^3 M_n$ therefore lift three times. These can be taken as based maps. Homology suspension is a natural isomorphism on reduced groups and carries their Hurewicz images to the given basis, up to consistent orientation signs. Taking the wedge of the lifted maps gives an integral homology equivalence of simply connected CW complexes and thus the claimed homotopy equivalence. No desuspension of a chosen inverse is required.
- **278–285.** For $n=1$ the two grid edges meet, so the realization is exactly $S^0$. For $n=2$ a perfect matching uses either all three cross-column edges or exactly one of the two outer cross-column edges and the two remaining verticals. This gives three triangles, and no two share an edge since completion of a two-edge matching would be unique. A free edge of each may be collapsed. The resulting graph is connected by $c(3)=0$ and has rank two. This handles the cases where the simply connected Whitehead argument is unavailable.

## 7. Attachment theorem

### `continuations.tex` 1–51, counting the correct pieces

- **1–24.** The theorem concerns a disjoint finite simple graph and arbitrary new edges across the specified interface. It neither permits vertex identifications nor edits inside the existing strip. If $H$ has no edges the interpretation as spheres is essential, because the realization of the empty-face complex has no vertex to choose as a basepoint.
- **25–37.** Each transition of shift $u$ in one step has positive multiplicity and weight $xt^{u-1}$. Among the listed transitions only the path-family rule or its reflected copy returns to $J_7$. Replacing the continuation at that target by $y$ gives $C=xtcy$. The expression for $F$ now depends linearly on $y$. Its coefficient is
  $$
     \frac{2x^2s\,x^4(1+2xs)\,xtc}{1-x-x^3}
       = t\frac{R}{Q}.
  $$
  The paths ending in earlier states contribute only to the constant term. No homological cancellation can create a spurious first return in this expression.
- **38–51.** A path ending at its $j$th return has a unique factorization into $j$ first returns. The exponent of $t$ for each first return is one, so the total degree shift after $\ell$ steps is $\ell+j$. These multiplicities describe the chosen decomposition. No uniqueness theorem for filtered direct sums is being used. The displayed shortest path has ten steps and shifts $0,1,2,0,2,0,2,1,1,2$, totaling eleven. Its reflected suffix gives the other copy. This agrees with the leading coefficient of $R/Q$.

### `continuations.tex` 52–64, extension of the labelled wedge

- **52–56.** Restoring the original common shift turns $J_7[\ell+j]$ into a sphere with its single nonbasepoint cell of dimension $\ell+j+2$ and label 7. Introduce the vertices of $H$ as fresh bits. Each joining edge contains a grid endpoint present in label 7. The compatible sublevel on this sphere is therefore just the basepoint and its reduced cone adds nothing. This remains true for all joining edges, even if they share endpoints. It is permissible to install all of them before any internal edge of $H$ because this construction is applied to the whole graph in that order.
- **57–64.** Forgetting the grid leaves the sphere with empty label. Starting with an empty-label two-sphere and applying the same edge comparison to the internal edges of $H$ gives $\mathcal S\mathcal M(H)$. The higher sphere has $\ell+j$ extra suspensions. For $H$ with at least one edge, choose any vertex in $\mathcal M(H)$ and collapse the corresponding interval in its unreduced suspension. This identifies the summand with $\Sigma^3\Sigma^{\ell+j}\mathcal M(H)$ up to based equivalence. With no edge of $H$ the final sphere dimension is $\ell+j+2=(\ell+j-1)+3$, as stipulated. Because the operation preserves wedges and level equivalences, the rest of the complex survives as some wedge complement. It need not be described or assumed to be a suspension.

### `continuations.tex` 65–87, checking every dimension bound

- **65–74.** Disjoint matchings of sizes $m$ and $r$ give the lower bound. A matching using $s$ joining edges can have at most $\lfloor(3\ell-s)/2\rfloor$ internal strip edges and at most $r$ internal edges of $H$. Its total is at most $\lfloor(3\ell+s)/2\rfloor+r\le h+r$. This uses only the three grid vertices available to the joining edges.
- **75–78.** The previous connectivity estimate applies to a possibly nonbipartite graph by its direct proof. For $r\ge1$, $\mathcal M(H)$ is at least $\lfloor(r-1)/2\rfloor-1$ connected. A nonempty disconnected complex becomes connected after one suspension, and each further suspension increases this lower bound by one. The least shift $\ell+1$ thus gives $a$. For $r=0$, the smallest sphere dimension is $\ell$, giving $a=\ell-1$ exactly. The grid contribution gives $c$ in all cases.
- **79–84.** The dimension of the largest suspended summand is at most $\ell+r+\lfloor\ell/10\rfloor-1$, with the same formula at $r=0$. Since $2c+1\ge m+r-3$, the inequality $m\ge\ell+\lfloor\ell/10\rfloor+2$ suffices. It holds for every $\ell\ge10$ by $\lfloor\ell/2\rfloor-\lfloor\ell/10\rfloor\ge2$. Also $2a+1\ge2\ell+r-1$, so $h\le2\ell$ suffices for the other Freudenthal bound.
- **85–87.** For even $r$, $a+c+2=\ell+r+\lfloor(m-1)/2\rfloor$. For odd $r$, the last floor is replaced by $\lfloor m/2\rfloor$, so the same lower bound holds. Writing $\ell=4u+v$, $0\le v\le3$, gives the asserted identity
  $$
    \ell+\lfloor(m-1)/2\rfloor-m-2=\lceil\ell/4\rceil-3.
  $$
  As $h\le m+2$, the needed *strict* inequality follows from $\dim X\le h+r-1$. At the smallest case $(\ell,r)=(10,0)$ the bounds are $a=9,c=6,\dim A\le10,\dim X\le15$. They meet all three tests.

### `continuations.tex` 88–112, desuspending a wedge summand

- **88–95.** The adjoint of a map $\Sigma D\to\Sigma Z$ is a based map $D\to\Omega\Sigma Z$. Freudenthal implies that the unit $Z\to\Omega\Sigma Z$ is $(2b+1)$-connected, meaning the mapping-cylinder pair has zero relative homotopy in all degrees through $2b+1$. The reduced cylinder deformation retracts onto the loop space while preserving the basepoint. Cellwise compression of the adjoint relative to that point then gives a map to $Z$ when $\dim D\le2b+1$. This uses only surjectivity at the endpoint. The domain dimension rises by one at each suspension and the admissible bound rises by two.
- **96–99.** A pointed equivalence of $\Sigma^3X$ with a wedge containing $\Sigma^3A$ yields a section and retraction there. All the relevant spaces have CW basepoints and the underlying spaces are simply connected. The equivalences can be inverted in the pointed category. Apply the preceding lifting result with $(D,Z)=(A,X)$ and $(X,A)$ separately. The lifted composite $ps$ need not initially be homotopic to the identity just because its suspension is. Naturality gives $(ps)_*=1$, which suffices by Whitehead to make it a homotopy equivalence. Replacing $p$ by $(ps)^{-1}p$ then achieves the desired homotopy retraction.
- **100–103.** A homotopy retraction alone does not prove that the space is a wedge. Here the mapping cone $C_s$ is simply connected by van Kampen. In the reduced cofiber exact sequence, every $s_*$ is split injective, so $\widetilde H_i(C_s)=\widetilde H_i(X)/s_*\widetilde H_i(A)$ in each degree, including any torsion. Thus its reduced homology vanishes through $c$, and successive Hurewicz isomorphisms make it $c$-connected.
- **104–108.** Use finite CW models and a cellular representative of $s$. The wedge is a CW subcomplex of the product and the quotient is the smash product. The first possible tensor term in the reduced integral Künneth formula has degree $(a+1)+(c+1)=a+c+2$. A torsion product can occur only a degree higher or later. The pair consists of simply connected spaces, so relative $\pi_1$ vanishes and the fundamental group action in relative Hurewicz is trivial. Induction starting with relative degree two gives vanishing of every relative homotopy group below $a+c+2$.
- **109–112.** The strict dimension bound permits compression of $(p,q):X\to A\times C_s$ into the wedge, relative to the basepoint. For the resulting map into the wedge its components on reduced homology are $p_*$ and $q_*$. In each degree the exact sequence has a splitting $s_*$ for $p_*$, and $q_*$ identifies $\ker p_*$ with the quotient by $\operatorname{im}s_*$. Thus $(p_*,q_*)$ is an isomorphism onto the direct sum. Homological Whitehead supplies an actual homotopy equivalence $X\simeq A\vee C_s$. The compression step prevents the familiar product-versus-wedge error. For example, a sphere factor retracts from a product of spheres although the mixed cup product obstructs an analogous wedge decomposition. Such a product reaches the forbidden dimension.

### `continuations.tex` 113–123, complete graph example

- **113–119.** At $\ell=10$ there are two summands shifted by eleven. The degree-one torsion in $\mathcal M(K_7)$ therefore yields degree-twelve torsion. A homotopy wedge gives a direct summand over $\mathbb Z$.
- **120–123.** The exact external attribution to Bouc via Jonsson should be verified. I checked the needed group and the proposed generator by integral calculation below, independently of the reference.

## 8. Verification claims and independent checks

### `verification.tex` 1–86

- **1–17.** The all-length proof proceeds from structural transitions and formal identities. Its validity does not rest on extrapolating a finite run. Availability, exact invocation and Python compatibility of the authors' repository programs remain outside this review.
- **18–30.** Conditioning on a chosen vertex partitions matchings disjointly into the unmatched case and the choices of a matched neighbor. My implementation gives $16\,841\,658\,983\,944$ matchings at seventeen, including the empty one. Vertex deletion agrees coefficientwise with a separate unsigned column transfer for lengths zero through forty. I did not verify the Lean statements. The draft appropriately distinguishes the model and arithmetic from the topological proof.
- **31–46.** A differential from 23 generators of size eleven to 294 generators of size ten, followed by 21 unit cancellations and a zero remaining differential, would give ranks 273 in size ten and 2 in size eleven. I independently recovered the final integral groups through twelve directly from the graphs. I did not reproduce the intermediate Morse counts, the exact runs through 22 and 150, or the authors' particular reductions.
- **47–56.** The number of inputs is $3\cdot101+5=308$. A generator of mask $S$ contributes
  $$
    2^{|7\setminus S|}+2^{|4\setminus S|}+2^{|1\setminus S|}
  $$
  raw output generators according as there is no vertical, a mask 3 vertical, or a mask 6 vertical. Summing over the stated inputs gives 288,721. That count alone does not test the authors' quotient map. My separate lower-ideal tests are detailed below. Direct state iteration and the closed rational expression agree in every degree through length 150.
- **57–68.** Return multiplicities from state iteration agree with the powers of $R/Q$ through length 150. There are $\binom72=21$ matching vertices, $3\binom74=105$ matching edges and $15\binom76=105$ matching triangles for $K_7$. The calculation below confirms the unit-pivot count, torsion and generator.
- **69–79.** The scope and the warning about choices are accurate. The existence of lifts here gives no natural family of desuspended inclusions, no common relative decomposition over all attachment graphs, and no theorem about arbitrary strip widths.
- **80–86.** Provenance, the stated review status and the contents of the repository are author declarations. The note on priority is consistent with interpreting “first failure” as a statement about $n$.

### Reproducible tests provided with this report

From the directory containing this report, run ordinary Python with assertions enabled.

```sh
python3 -B audit.py
python3 -B filtered_tests.py
```

The captured outputs are `audit.txt` and `filtered_tests.txt`. No additional package is required.

**Direct computation on actual grids.** The first script starts with a single empty generator of size zero. It takes graph edges one at a time in an order obtained by visiting the vertices along successive columns. For each edge it cones over every eligible old generator. Only graph vertices incident with some future edge remain in the labels. Whenever a column $d y=\epsilon x+z$, $\epsilon=\pm1$, has the same active label on $x,y$, replace $x$ by $\epsilon d y$ and remove this contractible pair. In every other column the correction is the old coefficient of $x$ times $-\epsilon d y$. Drop $y$ from higher boundaries. This is projection to the quotient by the two-generator subcomplex, a contraction compatible with all future labels. The program checks the chain identity and containment before and after reduction at each edge. It uses neither the three families nor their transition formulas to compute these groups.

The final differential is zero over the integers for every length tested from one through twelve. A second edge order gives the same result for nine through twelve.

| Columns | Nonzero reduced integral ranks by dimension |
|---|---|
| 9 | $H_8$ of rank 163 |
| 10 | $H_9$ of rank 273 and $H_{10}$ of rank 2 |
| 11 | $H_{10}$ of rank 444 and $H_{11}$ of rank 12 |
| 12 | $H_{11}$ of rank 717 and $H_{12}$ of rank 44 |

I also computed four extensions at length ten. An edgeless one-vertex graph joined to all three last-column vertices has rank 294 in degree ten, exceeding the required two. A three-vertex path with four joining edges gives rank 24 in degree eleven, exceeding the required two. A triangle with all three joining edges meeting one external vertex gives rank four in degree eleven, exactly the required four. Separate external endpoints give rank 36 there. These checks concern a necessary homological consequence of the entire attachment theorem.

**Alternative test of labels.** The second script builds the given input states directly. It adds horizontal edges in order $1,4,2$, then verticals in order $6,3$, with integral equal-label cancellations. It separately constructs the proposed outputs. For each pair of lower ideals $I\subseteq J$ of the three-bit Boolean lattice, it computes integral homology of the subquotient on labels in $J\setminus I$, with maps into $I$ set to zero. This includes nonprincipal ideals and relative tests involving several incomparable labels. There are 20 ideals and 168 ordered nested pairs, including equal pairs. The 39 family instances at $0\le k\le12$ and the five special inputs yield 7,392 comparisons. Every comparison agrees and every final differential vanishes over the integers. These invariants could have refuted a filtered chain equivalence. Their agreement does not establish one.

**Integral calculation for the complete graph.** In the one-skeleton of $\mathcal M(K_7)$ choose a spanning tree with 20 edges. Projecting a cycle to its 85 chord coefficients is an isomorphism of integral lattices because a tree has no nonzero cycles and each chord closes uniquely along the tree. Express the 105 triangle boundaries and the cycle $(12-23)*(45-56)$ in those coordinates. At each unit coefficient eliminate the corresponding chord generator with its relation and apply the same correction to the tracked cycle. After 84 unit pivots the remaining relation coefficients have gcd three. The tracked cycle has coefficient $+1$ in the single remaining coordinate. This proves the stated group and generator by an explicit integer presentation, with no inference from field ranks.

## 9. External checks for a later literature audit

### `references.bib` 1–105

I used no web sources. The following items identify the claims to verify, in particular where the exact numbered statement matters.

| Lines | Source and point to check |
|---|---|
| 1–14 | Braun–Hough and Matsushita. Confirm the precise two-row family, the line-graph formulation and the homotopy result. |
| 15–23 | Goyal–Shukla–Singh. Inspect the 2021 journal paper, editorial status, corrigendum p. 27 and withdrawal separately. Check the claimed maximum dimension, the issue with inclusions, the length-nine discrepancy and the numbering and wording of Question 20 and Conjecture 21. |
| 24–30 | CSS. The local v1 text already confirms the date, conventions, Theorems 1.2 and 1.3, Table 1 and Conjecture 4.1 on p. 22. Check later revisions and related publications during the separate priority search. |
| 31–37 | Jonsson, 2005 grid manuscript. Verify Theorem 2.2, Lemma 2.3, Theorem 2.4 and Corollary 2.5, including divisibility and size hypotheses, the exact skeleton and the sense of vertex decomposability. |
| 38–44 | Hatcher. Verify the numbering in the linked edition for Lemma 4.6 on compression, Corollary 4.24 on Freudenthal including endpoint surjectivity, Theorems 4.32 and 4.37 on absolute and relative Hurewicz, Corollary 4.33 on homological Whitehead and §3.B for integral Künneth. The mathematical uses were checked above against the standard statements. |
| 45–50 | Oh. Confirm Theorem 1 supplies the cited weighted enumeration method. |
| 51–62 | Perfect matching and categorical product papers. Verify their graph operations, bibliographic versions and distinction from the open Cartesian strip with every matching. |
| 63–74 | Bar-Natan and Harker–Mischaikow–Spendlove. Check the cancellation lemma number and the scope of poset-compatible reductions. The manuscript gives its own proof over the integers. |
| 75–81 | Filakovský–Vokřínek. Verify that §§3.5 and 3.9 describe the related cellular diagrams. No realization result from this paper is logically invoked. |
| 82–87 | Haxell–Narins–Szabó. Check Theorem 1.2, especially the matching parameter, rounding and generality beyond bipartite graphs. The finite graph induction here independently proves the bound needed for the attachment argument. |
| 88–93 | Jonsson on the matching complex of the complete graph. Check Theorem 4.2, the normalization of its parameter $r=2$, and attribution to Bouc. The $K_7$ calculation above is an independent fallback. |
| 94–99 | Crainic. Verify the exact section and choice of perturbation signs. The sign here follows directly by basis substitution. |
| 100–105 | Bousquet-Mélou–Linusson–Nevo. Check that §2.2 is the intended matching-tree construction. |

**Bottom line.** The proposed all-length classification and the attachment theorem withstand this review. The strongest additional editorial improvement would be to include the skeleton injection and boundary-class argument in the realization lemma, followed by one sentence on pointed homotopy inverses. The logical dependence on short source ranges, on a single map respecting all labels, and on the second compression in the attachment theorem is genuine. All three ingredients are present.
