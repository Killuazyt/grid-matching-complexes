# Independent referee report A

> Internal AI review of the [frozen source](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper) · 31 December 2026 UTC · [Scope and follow-up](../README.md)

**Manuscript** — *Matching complexes of three-row grids*, frozen source supplied as commit `ade4516`, 19-page draft. All line ranges below refer to the supplied TeX, counted from 1. The survey of other publications is outside this offline report. I used the frozen manuscript and the supplied text of Chauhan, Sharma and Shukla (CSS), with no previous reviews, repository scripts or outside sources.

## Recommendation

**Minor revision on mathematical grounds.** I find the signed counterexample, the integral chain decomposition, the exact support and multiplicity formula, the homotopy classification and the stated one-ended attachment theorem correct. I found no invalid sign, failed residue class, unlicensed division over the integers, missing requirement on future labels, or unproved topological splitting in the argument. The finite checks below supplement a proof audit for arbitrary parameters. This is an independent AI-assisted mathematical assessment. It does not certify priority, formal verification, external theorem numbers or the public repository.

### Corrections and clarifications, in order of importance

1. **Minor, a real endpoint qualification.** `introduction.tex` 109–113. State the range for vanishing in top simplicial dimension. CSS Theorem 1.2 assumes $n\ge2$, and their simple-connectivity theorem assumes $n\ge3$. Omitting those ranges permits a false reading at $n=1$, where $M_1=S^0$ has nonzero reduced homology in its top dimension. Suggested wording is “For $n\ge2$, CSS prove vanishing through $n-2$ and in top simplicial dimension, and nonvanishing in degree $n-1$. They prove simple connectivity for $n\ge3$.” Nothing later depends on extending either result outside its range.
2. **Minor, reproducibility.** `verification.tex` 60–67. The exact last coordinate of the oriented cycle depends on the elimination order. In my two integral eliminations of the same oriented complex it was $1$ and $-2$ respectively, both $1\bmod 3$. Write “in this reduction” when claiming equality with a primitive vector, or give its nonzero residue modulo three. This leaves the generator and torsion claims intact.
3. **Expository, optional.** `states.tex` 230–237, 280–294. Spell out that at horizontal mask 2 one may project old $B_k(5)$ using $a_i$. Every expression sent to that slot is a cycle, so its image is independent of this choice. A short explicit formula for the surplus pairs appears below. The existing pair lemma is sufficient.
4. **Expository, optional.** `geometry.tex` 119–159 and `continuations.tex` 57–63. Say explicitly that the edge comparison works for any sequence of graph edges and with the empty-face sublevel consisting of the other pole and the basepoint before the two suspensions. The proof already gives this generality. In `continuations.tex` 88–98, 103–111 one sentence each on the mapping-cylinder pair and on the projections of the wedge factor would make the two different compression arguments easier to check.
5. **Verification still needed, separate from the mathematical argument.** The dates, attributions, other literature, external theorem numbering, public source files, command compatibility, Morse-tree counts and Lean coverage require their own checks. Details and the precise limits of my tests appear at the end.

## 1. Scope and conclusions of the introduction

- `main.tex` 1–65 supplies formatting and macros. Lines 66–93 establish the title, inputs, authorial notice and bibliography. There is no additional mathematical hypothesis there.
- `introduction.tex` 1–25. The simplicial dimension of a face of size $q$ is $q-1$. The empty matching is needed for the augmentation. The abstract's shift, threshold and method agree with the subsequent arguments. The grid has Cartesian edges, as in CSS, and its matching complex has one vertex for each edge.
- Lines 27–29 and 109–116. CSS text lines 32–38 specify the same Cartesian product. Lines 59–65 state its restricted-range results. Lines 2136–2147 contain the table and Conjecture 4.1, explicitly for $n\ge1$. Their reduced ranks for $n=1,\ldots,9$ are $1,2,5,9,16,31,55,94,163$. The CSS conjecture really does prescribe a single dimension, so either the sign at 17 or the extra rank at 10 suffices to disprove it. See qualification 1 above.
- Lines 31–55. I checked the exact $P,Q,R$ in the theorem against both the recurrence and the cleared identities below. The coefficient expression requires $Q(0)=1$, which holds. The rank convention matches the shift to augmented size.
- Lines 57–72. Once positivity is proved, convolution with the nonnegative series $R/Q=2x^{10}+\cdots$ gives $b_{m+10,j+1}\ge 2 b_{m,j}$. The dimension change from $m+j-1$ to $m+10+j+1-1$ is 11. This gives the asserted abstract wedge summand, without asserting a particular map of grids. At $m=1$ a based $S^0$ suspends to $S^{11}$, as needed. The coefficient at the first possible degree in $(P/Q)(R/Q)^q$ is $2^q$. Positivity and the wedge theorem then prove the exact range of the conjecture. Existence of extra homology alone suffices in the negative direction.
- Lines 74–88. I recomputed every table entry. The respective signed numbers are $5,55,163,271,432,1369,-320,-47298$. In the last case $21394-68696+4=-47298$.
- Lines 90–108 and 113–116. The statements on Jonsson, Braun–Hough, Matsushita, the retraction and corrigendum, the question and conjecture numbers, and the other two graph models are historical claims to check externally. CSS itself reports a gap in the previous proposed classification. A prediction of largest dimension $n-1+\lfloor n/9\rfloor$ does permit dimension 10 at $n=10$ and differs from the new formula already at 9.
- Lines 118–129 correctly separate the signed calculation, the homology proof, the topological lifting and the continuation theorem.

## 2. Signed calculation

**`signed.tex` 1–15.** Reduced Euler characteristic contributes $-1$ for the empty face, so $a_n=(-1)^n\sum_k(-1)^k m_k$. A wedge of $r$ spheres of dimension $n-1$ would give $a_n=r$, also for a pointed wedge of zero-spheres. The artificial $a_0=1$ is the empty transfer product.

**Lines 16–31.** A pair of masks is admissible precisely when disjoint. Once fixed, the vertical alternatives consist of no edge, the top pair if free and the bottom pair if free. They cannot both occur. This gives the factor $1-\mathbf1_{\rm top}-\mathbf1_{\rm bottom}$. The outgoing rows contribute $(-1)^{|T|}$ and the column contributes $-1$. Charging an incoming edge again would break the computation. The manuscript charges it only at its start. The empty initial and final masks enforce the open ends.

**Lines 33–53.** The compressed entry at orbit $O$ and input orbit $O'$ is $\sum_{S\in O'} A_{T,S}$ for a fixed $T\in O$. This uses values per mask. With bit masks the orbits are $\{0\},\{1,4\},\{2\},\{3,6\},\{5\},\{7\}$. I recovered all 36 entries including the two factors of 2. Direct multiplication gives the quoted sequence through 16 and the full vector $(1369,-5739,-5151,1932,1371,1605)$. Its next first entry is $-320$, and every predecessor is positive. This proof has no dependence on the transitions.

**Lines 55–66.** Expansion by permutations gives $\det(I-xB)=1-2x-2x^3+4x^4+2x^5+x^6$ and minor $L=(1-x)(1-x^3)$. The sign alone misses precisely $10,\ldots,16$ before the first negative term, conditional on the subsequently proved classification. The historical citations can be checked separately.

## 3. Integral reduction with the labels retained

**`chains.tex` 1–25.** Principal sublevels detect the required condition for each individual generator. A triangular map in this sense restricts to every sublevel, and so does a triangular homotopy. Thus a labelled chain equivalence is strictly stronger than an isomorphism on the unlabelled homology groups. Translation with unsigned matrices is a legitimate convention. Multiplication by $(-1)^{rq}$ on original degree $q$ gives the comparison with the usual signed shift by $r$.

**Lines 26–52.** The drawing satisfies the stated occupancy test. The last old column is occupied in rows 1 and 2, the new horizontal uses row 3, and the new vertical uses rows 1 and 2 of the new column. The sets $S,H,V$ have values $3,4,3$. No condition $S\cap V=\varnothing$ is needed since the two sets lie in different columns.

**Lines 54–72.** $X(H^c)$ is the correct set of old choices. Deleting a horizontal bit enlarges this old subcomplex, so deletion is defined on every term. The old differential commutes with unsigned horizontal deletion and anticommutes after the factor $(-1)^q$ is inserted. The vertical boundary squares to zero by $d(vy)=y-vdy$. Ordering edges as new vertical, old edges, new horizontals gives precisely these signs, and all lower terms have smaller or equal new label. In $TJ_7$ only $H=0$ survives, resetting the old fictitious label to 0. The two new verticals are then unrestricted, giving the first column. Induction identifies all higher columns.

**Lines 74–91.** For a homogeneous labelled map $f$ of degree $a$, the horizontal cross terms are $(-1)^{q+a}\partial f$ and $(-1)^{q+a}f\partial$, hence cancel in the graded commutator. On a vertical copy,
$$
[d,\widehat f]\,(vy)=(-1)^{a+1}v[df-(-1)^af d]\,(y),
$$
where the bracket on the left is graded. This is the desired lift in degree $a-1$, since $a+1$ and $a-1$ have the same parity. Lifting the maps and the witnessing homotopies therefore works strictly. The correction $(-1)^{r|H|}$ changes by $(-1)^r$ on deletion and can be used unchanged over a vertical copy. Reflection reverses the chosen horizontals and gives $(-1)^{\binom{|H|}{2}}$. The vertical choices exchange places without being reordered within a face.

**Lines 93–115.** No literature result on perturbation is needed for this special reduction. In each copy, the surjection onto its boundary group splits since this group is free over $\mathbb Z$. The cycle group also splits over the homology group once that group is known to be free. The states below establish freeness at every sublevel and the degree bound. The choices need no naturality in old masks. All cells in one horizontal copy have the same new label $H$. For a degree-one chain $u$, removing its lift part produces the cycle $u-hd_Xu$. Projection to homology is its class. The assertions concern unshifted states. Other shifts are handled by the preceding lemma.

**Lines 117–150.** Replacing each old boundary by $d\ell=d_X\ell+(-1)^{|\ell|_X}\partial\ell$ is a unitriangular change relative to horizontal cardinality. More precisely every extra term lies in a strictly smaller subset mask. The finite inverse is also label preserving. The pair subcomplex is contractible by $h_K(d\ell)=\ell$. For the displayed upper triangular differential, $d_K f+f d_Z=0$. This implies that $z\mapsto(-h_K fz,z)$ is a chain section, and $dH+Hd$ at $(k,z)$ equals $(k+h_Kfz,0)$, just as required. In the quotient the replacement for a boundary of old degree zero has sign $+$ because its lift has old degree one. A representative $i$ of old degree zero first gives $\partial i$, then the boundary part contributes $+\pi\partial h\partial i$. For old degree one the first term is $-\pi\partial i$, and every replacement term has degree at least two, where no representative survives. The same argument kills all longer corrections. Applying the vertical cone construction to this equivalence is valid because the new labels are respected, including by the homotopy.

**Lines 152–171.** The two-term splitting lemma is integral. $dy$ lies in $K(S)$ and is zero in the homology of $K$ since $dy=-dz$. Injectivity provides $a\in K(S)$ with $da=dy$. Now $z+a$ is a cycle, and surjectivity provides the homologous $b$ supported at $S$. For $dw=z+a-b$, one has $d(u-w)=y-a+b$. The transformations and their inverses are triangular with the same label bounds. The simultaneous version is valid when every correction lies in the shared subcomplex. Contracting the separated pair after forgetting labels would lose future information. The manuscript retains it.

## 4. Full transition audit

**`states.tex` 1–45.** The following table checks all endpoint changes at once. Here $k=3r+\lambda$, $p'=p(k+1)$, and $\Delta$ gives the position $j=i+\Delta$ of $w_i$ in the new vertices. Empty ranges have their literal empty meaning.

| $\lambda$ | $p$ | $l$ | $I$ | $s_k$ | $b_k$ | $c_k$ | $p'$ | $\Delta$ |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| 0 | $2r$ | 0 | $1,\ldots,2r$ | $2r$ | $2r+1$ | $2r$ | $p+1$ | 1 |
| 1 | $2r+1$ | 1 | $1,\ldots,2r+1$ | $2r+1$ | $2r+2$ | $2r$ | $p$ | 0 |
| 2 | $2r+1$ | 0 | $0,\ldots,2r+1$ | $2r+2$ | $2r+3$ | $2r+1$ | $p+1$ | 1 |

No index 0 is used for a $\beta$ outside residue 2. Index 0 in residue 1 is a special vertex for $A$, and means the zero chain for $B$. At $k=0$, $I$ is empty and both end fillings still exist. The wording “Reflections give all other required transitions” is justified since the only extra nonpath choices are the reflections of the listed states and $J_7$ is reflection invariant.

### Family A

**Lines 47–67.** All displayed differentials lower labels. In residue 1 only $\alpha_1,\gamma_1$ among the interior generators can touch the special vertex $v_0$, and both labels contain bit 2. For each $i$, $(v_i-v_{i-1})-v_i+v_{i-1}=0$. Each $d r_i$ contains its own $-\beta_i$, so there is no degree-two kernel and no torsion introduced on elimination. At $k=0$ the complex has exactly $v_0,\mu,\nu$, as does $TJ_7$.

**Lines 69–93.** The indicated $a_i$ form an integral basis of the mask-3 generators, since $\mu=a_p$ and $\alpha_i=a_i-a_{i-1}$. They map to $v_i$, as do the mask-6 basis $g_i$. After the eliminations, subtracting $a_i$ from the second filling gives the $w_i$. The extra $\beta_0$ remains only in residue 2. The identity
$$
\beta_i-a_i\equiv\gamma_i-a_{i-1}=g_{i-1}-a_{i-1}\pmod{\operatorname{im}d_2}
$$
proves the indexing for $i\ge1$. Thus the sole full homology group is $\mathbb Z^{b_k}$ in degree one. At 3 and 6 the respective fillings give acyclic sublevels. At 5 the allowed $\beta_i$ miss just $v_0$ in residue 0. The other proper masks have only vertices, all of them at 2 and only $v_l,\ldots,v_p$ at 0, 1 and 4. This lists all eight sublevels.

**Lines 95–131.** Complementing these masks gives the displayed horizontal table, including the residual $z$ precisely at mask 2 in residue 0. Write $f_1=g_i,\ f_2=\beta_i,\ f_4=a_i$ for singleton fillings and use zero in the residual case. The choice of a negative vertex representative at a pair $u<v$ gives first deletion $-(v_i,v)+(v_i,u)$. Hence the second correction before the final projection is $f_u-f_v$. The resulting classes at masks $3,5,6$ are $w_i-w_{i-1},w_i,w_{i-1}$, respectively. In residue 0 at $i=0$, the mask-3 first deletion contributes $-z$ and the second gives $w_0$ by the full $a_0$ projection. Mask 6 gives $+z$ and the projection of $-a_0$, namely zero. In residue 1 only mask 5 occurs at index zero and gives $w_0$. In residue 2 the ordinary formula includes the genuine $w_{-1}$. The triple and the pairs have the same negative choice of representatives, so $+6-5+3$ gives $g'_i-b'_i+a'_i$. There is no surviving degree-one homology in the proper old masks to receive a second-order triple correction.

**Lines 133–156.** Reindex using the table above, prefixing $z$ in residue 0 and $w_{-1}$ in residue 2. The first prefix has mask 2, as required in new residue 1. The $a',g',r'$ indices fill $1,\ldots,p'$, and the $b'$ indices fill exactly the new $I$. The sole vertical bases are the $w_i$ in $M$, since bit 2 blocks $z$ and any two-bit mask meets both verticals. Retaining both verticals at $w_p$ supplies the two end generators. The surplus verticals can be cleared using the two filling bases separately. No differential has those surplus generators as targets. Thus exactly $b_k-1=s_k$ independent degree-two classes of each designated mask split off, including none at $k=0$.

### Family B

**Lines 159–190.** When $l=1$, $\alpha_1$ maps to $v_1$ and $\gamma_1$ is a cycle with mask 5. This validates both the first interior relation and the left end relation. When $l=0$, $\alpha_0$ fills $v_0$. All $\beta_i$ for $i\ge1$, $L_6$ and $R_3$ have unique unit pivots in the degree-two boundaries. The remaining $a_l,\ldots,a_p$ are a filling basis. The $g_i$ and possibly $\beta_0$ give the same $w_i,w_{-1}$ as above, now with $a_0=0$ in residue 1. These arguments cover $p=0$ as well, when only the two end relations occur. They prove the full homology and the $\beta$-identity integrally.

**Lines 192–210.** At 3, after the $a_i$ fillings the basis images are $w_{i-1}$ for $i\in I$ and $w_p$. At 6, after $g_i$ for $i\ge l$, they are $w_{i-1}-w_i$ for $i\in I$ and $-w_l$. Consecutive differences on the complete index interval, together with one vertex, form a unimodular basis by telescoping in both directions. When $l=1$ there is no stray $\gamma_1$ at mask 6. At 5 the cycles $g_i-a_i$ for $0\le i\le p$ include this $\gamma_1$ when necessary, and form a basis mapping to the stated $M'$. The two one-bit acyclic restrictions use $a_i$ at 1 and $g_i$ for $i\ge l$ at 4. Mask 2 has only the possible residual $v_0$ in residue 0. Mask 0 has precisely the vertices. In particular the two homology isomorphisms used to split surplus pairs really are integral at every residue.

**Lines 212–237.** Taking complementary masks gives $e_1(M)$ from old 6, $e_2(M')$ from old 5 and $e_4(M)$ from old 3. Each negative representative cancels the old degree-one deletion sign, yielding $\delta e_j(w)=w$. The extra $z$ is at horizontal 5 in residue 0 only. Its first deletion is $+4-1$, with no residual in either slot. The correction $a_0-L_6$ is a boundary in the full complex. It is essential here that the mask-1 filling of $v_0$ is $L_6$. The ordinary $g_0$ would give a different formula for $\delta z$, so a silent change of that filling would invalidate the displayed reassembly.

**Lines 239–254.** For a positive triple the first signs at $6,5,3$ are $+,-,+$. Applying $h$ gives $+a_i,-\beta_i,+g_i$. Deleting once more gives $+\beta_i-g_i,\ g_i-a_i,\ a_i-\beta_i$ at $1,2,4$. For $i\in I$ these are cycles, so the negative $e_j$ conventions yield exactly
$$
 e_1(w_i-w_{i-1})-e_2(w_i)+e_4(w_{i-1}).
$$
For residue 0 at $i=0$, the unfilled slot produces $-z$. The remaining three chains are $-g_0,g_0-a_0,a_0$. Their projections before the $e_j$ signs use $-g_0+L_6$, $g_0-a_0$, and $0$. This gives $e_1(w_0)-e_2(w_0)-z$. The old restriction for the middle slot is $B_k(5)$, and the term there is already a cycle. No projection ambiguity affects the computation.

**Lines 256–278.** The three new vertex index ranges are $1,\ldots,p+1$, $0,\ldots,p$ and $0,\ldots,p+1$. In the first row $\gamma'_1=-z$ has mask 5 and no boundary. In the last row $w_{-1}$ has no $e_2$, matching the missing $\beta'_0$. Passing from the $e_1$ basis to the first vector and consecutive differences is unimodular. The ordinary triple gives the interior relation at $j=i+\Delta$. The exceptional triple gives the relation at new $j=1$, including $\gamma'_1$. The set of these indices is exactly $1,\ldots,p'$.

**Lines 280–294.** The only possible vertical slots are over $M$ and the complementary singleton $e_1$ for mask 6 or $e_4$ for mask 3. The first 6 pair gives the left end relation and the last 3 pair gives the right end relation. The subcomplex $B_{k+1}[1]$ is untouched by the surplus pairs. The hypotheses for the pair lemma at $m=2$ follow from the two sublevel isomorphisms above. The multiplicity of each separated type is $b_k-1$.

An independent explicit check avoids the abstract splitting lemma altogether here. Use the new $B$ indices and omit primes. Write $A_j=\sum_{i=l}^j\alpha_i$, $d\lambda_L=\alpha_l-L_6$ and $d r_i=\alpha_i-\beta_i+\gamma_i$. For $j>l$ and $j<p$, respectively, one has
$$
\begin{aligned}
 A_j-\left(L_6+\sum_{i=l+1}^j(\beta_i-\gamma_i)\right)
 &=d\left(\lambda_L+\sum_{i=l+1}^j r_i\right),\\
 \gamma_{j+1}-(\beta_{j+1}-\alpha_{j+1})&=d r_{j+1}.
\end{aligned}
$$
The parenthesized lower combinations have masks contained in 6 and 3. When the exceptional $\gamma_1$ has mask 5, the first sum starts at 2. In either formula write $E-F=dU$. If the vertical lower cell is $y$ and its upper cell is $u$ with $du=E-y$, then $y'=y-F,\ u'=U-u$ satisfy $du'=y'$. This is an integral triangular splitting with exactly the claimed labels. I used these identities in the independent chain-map test.

### Path and intermediate states

**Lines 296–310.** A path has free degree-zero homology on one vertex class, and its incidence map is injective. The extra degree-one cell of label 7 kills exactly this class. Changing its endpoint adds a sum of path edges supported at 7. In $C_0$, the only proper restriction with a class is 3, and the full complex is acyclic. Hence $TC_0$ has horizontal mask 4 and its unique permitted vertical is 3, giving $C_1[1]$. Here $c_0=0$.

**Lines 311–335.** At proper masks the path splits into induced runs, and the label-7 killing cell is absent. At a singleton horizontal mask the runs avoid that color. At a pair the complementary color is isolated, so each old vertex gives one edge joining the two runs that contain it. The incidence sign changes if one reverses the orientation of a path edge, an allowed unit change. There is no degree-one homology to receive a second correction. Any run contains one or two vertices, since a three-letter block contains all colors. Neighbors share just one run and non-neighbors share none. Every incidence edge belongs to the resulting ordered path. For $k\ge2$ the old letters cycle forward, and the new first letter $q_2$, missing interior letters and last letter $q_{k-1}$ continue that same cycle one place later. At $k=1$ the new word is $12$.

**Lines 336–341.** The new length is $k+1$. For $\lambda=0,1,2$ the numbers of occurrences of color 2 are $r,r+1,r+1$, respectively. The number of admissible verticals is then $k+1-\lceil k/3\rceil$, at least one. An admissible vertical and the path edges fill the vertex group unimodularly. Clearing all other verticals gives precisely $c_k=k-\lceil k/3\rceil$ independent label-7 degree-two cells. A horizontal pair gives no vertical, so no other cell must be cleared.

**Lines 343–364.** The full states $D,E,G$ have respectively zero homology, $\mathbb Z$ in degree zero and $\mathbb Z$ in degree one. In $TJ_3$ the vertical 3 produces the relation $e_4-e_3$. The vertical 6 over $x_0$ minus $e_4$ has the allowed label 6 and splits freely in degree one. No vertical 6 exists over $e_4$.

**Lines 365–380.** $D$ has a degree-zero class only at $0,1,2$, which complement to $7,6,5$. The triple maps to $+6-5$. Neither of the surviving pair masks allows a vertical. This is exactly $E[2]$. For $E$, the full, 5 and 6 sublevels each have one vertex class, the two inclusions identify it, and the horizontal generators are $x_0,e_2,e_1$. The vertical 6 over $e_1$ yields $e_1-e_6$. The surplus vertical 3 over $x_0$ can be cleared by $e_1$, which is contained in mask 3.

**Lines 381–400.** In $G$, the restrictions at 3 and 6 realize the cycles $e_1-e_2$ and $e_6-e_2$, identified by $d_2$. Restrictions 4 and 0 supply $y,u$ via complements. The sole nonzero first-order coefficient of $u$ is $+y$ by deletion of bit 4. With the chosen fillings, the correction for $y$ has class $[e_1-e_6]=0$. The second deletion for $u$ gives $e_2,-e_1,e_1-e_2$ at $1,2,4$. The first projects to $e_2-e_6$, the second to zero and the last to $e_1-e_2$. Thus $\delta u=y+a-c$. The relation $d(v_3c)=c-V$ gives $d(u+v_3c)=y+a-V$. The latter expression has masks contained in 3. The other slots and both vertical pairs form $B_0[1]$, so the separated pair is $C_0[2]$. This confirms the pair lemma and the explicit calculation independently.

**Lines 402–404.** Every right-hand side is finite for each fixed index. Induction on columns using the functor lemma gives the finite sum at each finite length and integral freeness. In context this final sentence concerns the stated inputs and their iterates, especially $T^n J_7$.

## 5. Exact generating series

**`series.tex` 1–28.** The initial setting $\mathbb Z[t,t^{-1}][[x]]$ is appropriate. At each length only finitely many homological degrees occur. A degree-$q$ homology class of $T^nJ_7$ contributes $x^nt^{q-n}$, and $q-n=j$ means dimension $n+j-1$. The base term is $h(J_7)=1$. Reflection changes no graded rank, and shift by $r$ multiplies by $t^r$.

**Lines 28–43.** First differences of $s_k$ starting at $k=1$ have period $1,1,0$. Also $c_0=0$ and $c_k=s_{k-1}$ for $k\ge1$. This gives $s=(x+x^2)/L,\ b=s+1/(1-x),\ c=xs$. At a transition, a shift 1 costs $x$ and a shift 2 costs $xt$. Hence $\Phi_{A_k}=t b_k+x\Phi_{A_{k+1}}+2xt s_k U$, and $B_k$ uses $C$ in place of $U$. The $C_k$ family has no constant rank contribution and satisfies $\Phi_{C_k}=x\Phi_{C_{k+1}}+xt c_k F$. Iteration is justified coefficientwise in $x$ even before any lower bound on the $t$-degrees is known.

**Lines 45–61.** The nonfamily equations follow term by term from $h(D)=0,\ h(E)=1,\ h(G)=t$. In particular the shift-zero arrows cost $x/t$. Substituting once gives
$$
 \Phi_E=1+x+xU+x^2\bigl(b+(1+2xs)C\bigr),\qquad U=1+xU+x^2\Phi_E .
$$
Consequently $(1-x-x^3)U$ and $F$ are exactly as displayed in the manuscript. This confirms both the powers of $x$ and the factor 2 coming from the reflected alternatives.

**Lines 62–69.** Put $S=x+x^2,\ B=S+1-x^3,\ D=1-x-x^3$. Then $s=S/L,\ b=B/L,\ c=xS/L$. Direct elimination gives
$$
 Q=L^3D,\quad P=L\bigl((L+xB)DL+2x^2S((1+x^2+x^3)L+x^4B)\bigr),
 \quad R=2x^8S^2(L+2xS).
$$
Expanding the bracket in $P$ yields $(1+x^2)(1-2x+x^2+3x^4-3x^5+x^6+x^7+2x^8)$. In $R$, $L+2xS=1-x+2x^2+x^3+x^4$. Multiplication by $(1+x)^2$ and extraction of $2x^{10}$ produces $1+x+x^2+4x^3+5x^4+3x^5+x^6$. These are polynomial identities in $\mathbb Z[x]$.

**Lines 71–84.** As $Q(0)=1$ and $R$ begins at degree 10, the solution is unique and the geometric expansion in $tR/Q$ is finite in each $x$-coefficient. This proves that there are no negative powers of $t$ in $F$ before evaluating at $t=0$. Then $C=xtcF$ has zero constant term in $t$, and the equation for $U$ proves regularity and nonnegativity at $t=0$. The lower bound from $1+xb$ establishes strict positivity of $P/Q$ at every degree. The inverse of $Q$ is nonnegative by its displayed factors, and $R$ has nonnegative coefficients. Convolution therefore gives the full exact support and the leading multiplicities. The independent identity $P\det(I-xB)=L(Q+R)$ holds with the transfer matrix $B$ from `signed.tex`. This establishes the homology part of the theorem without any assertion that a chain equivalence by itself realizes a homotopy equivalence.

## 6. Topological proof

**`geometry.tex` 1–21.** The cup-square example is valid. The proposed labelled CW category is strong enough because preserving every principal sublevel sends each cell to the allowed cells. The single basepoint and absence of other cells in dimensions 0 and 1 imply simple connectivity for every sublevel and every skeleton under consideration.

**Lines 23–51.** At the bottom degree $d\ge2$ use a wedge of $d$-spheres. Each vector of degrees for a $(d+1)$-cell is realizable at its own sublevel by maps to this wedge. At each top-cell label $s$, the lower skeleton is $(d-1)$-connected, and $H_d$ is unchanged by the missing $(d+2)$-cells. The exact vanishing hypothesis makes the lower skeleton $d$-connected by Hurewicz. The desired $(d+1)$-cycle is thus spherical. The map from cycles to homology of this top skeleton is injective since there are no incoming cellular boundaries. The chosen sphere realizes the entire prescribed boundary with the correct label. This deals with existence even when some sublevels are points.

**Lines 53–60.** All positive homology below $d$ vanishes in $Y(s)$ and in its $d$-skeleton. The latter follows since the cellular boundaries that compute those degrees are already present. By simple connectivity and successive absolute Hurewicz isomorphisms the skeleton is $(d-1)$-connected, including when $d=2$. Each $f$-image of a bottom generator is an actual cycle and can be represented exactly in that skeleton.

**Lines 61–90.** For $i=d+1$, $Y_s^{i-1}$ has the connectivity just proved. For $i=d+2$ it has one further vanishing homology group by the hypothesis at that particular label and the levelwise homology isomorphism. The pair of adjacent skeleta is $(i-1)$-connected by cellular approximation, and the lower space is simply connected. Thus both Hurewicz maps are isomorphisms in the indicated dimensions, including the first case $i=3$. The boundary square is natural with the disk's induced orientation. The cellular differential down from $H_i(Y_s^i,Y_s^{i-1})$ factors through $H_{i-1}(Y_s^{i-1})$, which injects into the group of cellular $(i-1)$-chains. Therefore the chain equality $df(e)=f(de)$ is enough to identify the actual homology boundary. Hurewicz identifies the based homotopy class of the boundary. Adding a collar with the boundary homotopy preserves the relative class and gives exact agreement for gluing. All choices are made once per source cell. The resulting map is cellular and respects every larger sublevel, and homological Whitehead applies there. The proof needs no simultaneous choice of unrelated inverses in a diagram.

**Lines 92–117.** For an edge with endpoint set $e$, the permitted old cells form the full sublevel avoiding $e$. At a sublevel $U$ containing $e$, the attached part is the reduced cone over $Y(U\setminus e)$, and otherwise no cone cells occur. A map of these cofibers is a homology isomorphism under the two given sublevel equivalences, hence a homotopy equivalence by simple connectivity. Forgetting a bit $b$ reads the previous sublevel $U\cup\{b\}$. Introducing an unused bit just restricts to the old ambient set. The operations preserve based wedges. Coning in the order $4,2,1$ with each new coordinate first puts the horizontal coordinates in increasing order. Reorienting by $(-1)^{q|H|}$ converts the old differential to its original sign and the horizontal deletion to $(-1)^q\partial$. The vertical orientation then gives exactly the stated cone differential. No unproved compatibility with translations is needed beyond the chain lemma.

**Lines 119–136.** The simplicial join convention handles the case of no matching edges. For the complex $\{\varnothing\}$, $S^0*\{\varnothing\}=S^0$. In the coarser suspension cell structure one pole is the basepoint, the other is the empty-face cell, and a $k$-element face with $k>0$ has a $k$-cell from its interior times the open suspension interval. The two outer reduced suspensions add two to all nonbasepoint cell dimensions. Principal sublevels for genuine graph matchings are exactly the same construction on the corresponding subcomplexes. This identifies the source of the eventual three-fold degree shift.

**Lines 138–159.** The equality of simplicial unions follows from adjoining a vertex together with all simplices in its compatible link. The arc from the new cone vertex to the chosen pole is contractible and is a subcomplex of the join triangulation at every level allowing the new edge. At a level excluding the edge its intersection is only the basepoint. Quotienting therefore gives levelwise equivalences. The coarser face cell of $\{e\}\cup\sigma$ maps into the cone over the closed suspended face for $\sigma$, of the proper dimension, also for $\sigma=\varnothing$. This checks cellularity despite using the triangulation to justify the collapse. Reduced suspension commutes with the reduced mapping-cone pushout. The fully labelled initial sphere blocks all three fictitious horizontals, since their allowed sublevels are points and the reduced cone on a point adds no cell. The first forgetting operation puts label 0 on the empty face. Functoriality gives the zigzag throughout. The edge argument does not depend on a grid shape, which is what the continuation proof later uses.

**Lines 162–193.** In the individual input states with a degree-two generator, namely $A,B,D,G$ where applicable, such cells have mask 7 and the full $H_0$ vanishes. All other inputs have width at most one. For a whole one-step output the potentially dangerous rows are $A_k,G,B_k$, with bottom degree 1, and $J_3,E$, with bottom degree 0. In the first group the only degree-three labels are 7 and full $H_1$ vanishes, including for the paired $C_0[2]$ summands. In the second the degree-two cells have label 7 and full $H_0$ vanishes. The remaining $J_7,D,C_k$ rows have width one. Reflection preserves these checks. The common shift places the bottom at or above 2.

**Lines 195–209.** The small wedge $W$ is the source, so only it has to satisfy the width and vanishing hypotheses. The labelled chain equivalence supplies a chain map in this direction, even if first constructed by quotienting in the opposite direction. The target only needs the based, simply connected sublevels and the homology isomorphisms of the lemma. Applying the result separately to each summand avoids an invalid global width hypothesis at later lengths. Wedges and the operation preserve level equivalences, so an iterated zigzag suffices.

**Lines 211–218.** At the full level each realized state is simply connected and has either zero reduced homology or free homology in a single dimension. In the latter case Hurewicz realizes a basis at its first nonzero degree, and Whitehead identifies the wedge map as a homotopy equivalence. In the former case apply Whitehead to a point. For nonempty $M_n$, collapsing the suspension arc over a chosen vertex gives the reduced suspension up to based homotopy, including the disconnected case $n=1$. A matching of size $q$ starts in dimension $q-1$ and corresponds to cell dimension $q+2$. The triple suspension count is therefore exact.

**Lines 220–238.** The bound $c(q)=\lfloor(q-1)/2\rfloor-1$ has $c(1)=c(2)=-1$ and $c(q-2)=c(q)-1$. An inserted edge kills at most two original specified edges, so induction applies to the whole attachment subcomplex. For desired connectivity 0, nonempty intersection preserves connectedness. For desired connectivity at least 1 the attachment subspace is path connected and van Kampen preserves simple connectivity. The cofiber sequence gives vanishing through the desired degree and successive Hurewicz gives the corresponding homotopy vanishing. A snake traverses all $3n$ vertices and alternating path edges realize the size bound. At $n=4$, $q=6$ gives simple connectivity and the bound is nondecreasing.

**Lines 240–258.** The four starting edges are pairwise disjoint. I recomputed all eight link lists in the instructed column order. Their lengths are $2,4,3,5,4,5,7,8$, and each disjointness graph is connected. The 12 edges exhaust the grid. This proves the missing $n=3$ case by van Kampen without relying on CSS.

**Lines 260–276.** For $n\ge3$, the homology theorem and simple connectivity give $(n-2)$-connectivity by successive Hurewicz. The maximal face size gives $i\le\lfloor3n/2\rfloor-1\le 2n-3$, the inclusive surjectivity endpoint $2(n-2)+1$ of Freudenthal. At each further suspension the endpoint increases by two and the degree by one. Every suspended sphere generator thus lifts three times. Naturality of the homology suspension identifies the resulting classes with a basis. The wedge and target are simply connected, so Whitehead finishes the argument. No uniqueness of the lifts is necessary.

**Lines 278–285.** There are two grid edges sharing the middle vertex at $n=1$, giving two isolated points. For $n=2$, the perfect matchings are the three horizontals or the top or bottom horizontal together with the two remaining parallel verticals. Every two-edge face of a triangle has just one possible completion since only two vertices are left. The triangles can therefore be collapsed one by one. The remaining graph is connected by $q=3$ and has rank 2 in degree one. This covers both unstable cases.

## 7. Arbitrary graph attached at one end

**`continuations.tex` 1–23.** The hypotheses are a disjoint finite simple graph and any subset of the possible joining edges from the last grid column. The special convention for edgeless $H$ is necessary. It gives spheres of dimension $\ell+j-1$ and agrees with the augmented construction. At $\ell=10$ only $j=1$ occurs, with coefficient 2.

**Lines 25–50.** The weight of a transition path is multiplicative in its length and shifts. Each return to $J_7$ is produced by $TC_k$ or its reflection, so replacing $F$ by $y$ at precisely these exits counts stopped paths. The nonreturning term $P/Q$ still includes the ordinary homology weights of paths that stop at other states and the initial empty term. The coefficient of $y$ alone counts first returns, each with weight $tR/Q$. This distinction prevents ordinary terminal ranks from being confused with numbers of returns. Concatenation at the unique full state gives $x^\ell t^j$ coefficient $d_{\ell,j}$ and degree shift $\ell+j$. The stated first path has shifts $0,1,2,0,2,0,2,1,1,2$, summing to 11 in ten steps. Its only second choice is the reflected suffix. Nonnegative coefficients and the leading term prove shortest length and multiplicity.

**Lines 52–63.** A returning summand has a single nonbasepoint cell of dimension $\ell+j+2$ labelled 7, so every joining edge has only the basepoint as compatible sublevel there. This remains true after previous joining edges. Once grid bits are forgotten, the remaining graph operations on this summand are exactly those on an empty-labelled two-sphere suspended $\ell+j$ further times. The comparison works edge by edge on any graph. For nonempty matching complex this gives $\Sigma^{\ell+j+3}\mathcal M(H)$, and for edgeless $H$ it gives $S^{\ell+j+2}$. These are exactly the factors of $\Sigma^3 A$. The rest of the wedge remains separate by functoriality. Based sections and retractions may be transported across the zigzag after forgetting labels.

**Lines 65–86.** The grid contains a matching of size $m$. Together with a maximum matching of $H$ this yields $m+r$. With $s\le3$ joining edges the matching size is at most
$$
 r+s+\lfloor(3\ell-s)/2\rfloor
 =r+\lfloor(3\ell+s)/2\rfloor\le h+r.
$$
The connectivity bound gives $c$ for $X$. For $r\ge1$, suspending the matching complex of $H$ at least $\ell+1$ times gives the lower bound $a$. This also works for disconnected nonempty complexes since one suspension first gives connectedness and two give simple connectivity. For $r=0$, $a=\ell-1$ agrees with the smallest possible sphere dimension $\ell$. The parity estimates are
$$
 2c+1\ge m+r-3,\quad 2a+1\ge 2\ell+r-1,\quad
 a+c+2\ge \ell+r+\lfloor(m-1)/2\rfloor .
$$
The last inequality is equality for even $r$ and for odd $r$ gains $\lfloor m/2\rfloor-\lfloor(m-1)/2\rfloor$. The manuscript's identity follows from $m-\lfloor(m-1)/2\rfloor=\lfloor m/2\rfloor+1$ and $\lfloor m/2\rfloor=\lfloor 3\ell/4\rfloor$. Since $m\ge\ell+\lfloor\ell/10\rfloor+2,\ h\le2\ell,\ h\le m+2$, the three bounds follow, including the strict inequality needed for compression.

**Lines 88–98.** Adjunction identifies a suspended map with a map $D\to\Omega\Sigma Z$. The unit has connectivity $2b+1$ by Freudenthal, so the relative homotopy groups of its mapping cylinder relative to $Z$ vanish through $2b+1$. Compression relative to the basepoint works for the finite CW domain in exactly those dimensions. Every successive suspension increases the dimension by one and the available range by two. The first dimension inequality therefore lifts a section $A\to X$, and the second lifts a retraction $X\to A$. Their composite acts as the identity on homology by suspension naturality, so it is an equivalence of the simply connected $A$. Composing the retraction with its homotopy inverse gives $ps\simeq\mathrm{id}_A$. This step does not presume a split wedge from a retraction alone.

**Lines 100–112.** The cone of a cellular $s$ is simply connected. The cofiber sequence gives $H_*(C_s)$ in reduced degrees as the quotient by the image of $s_*$. This makes it $c$-connected by Hurewicz. The product/wedge is a CW pair with quotient smash product. Reduced Künneth gives vanishing below $a+c+2$, since the first possible tensor term has degree $(a+1)+(c+1)$, and Tor terms come one degree later. The spaces are simply connected, so relative Hurewicz inductively kills the relative homotopy groups through $a+c+1$. Compression of $(p,q)$ is therefore valid. To check the resulting wedge map on reduced homology, project to both factors. Its coordinate maps are $p_*,q_*$. Since $p_*s_*=1$ and $\ker q_*=\operatorname{im}s_*$ with $q_*$ onto, the joint map is an isomorphism. Whitehead gives the actual wedge. This final compression excludes the usual obstruction from a product-like attaching map.

**Lines 114–123.** The input $\widetilde H_1(\mathcal M(K_7))=\mathbb Z/3$ is independently verified below. Suspension by 11 gives degree 12, and the two factors give a direct summand $(\mathbb Z/3)^2$. The theorem neither bounds the other torsion nor requires the joining edges to form a matching.

## 8. Verification claims and reproducibility

**`verification.tex` 1–17.** The proof uses symbolic basis changes and induction, with no fit to a finite initial sequence. The repository URL, public availability, exact commands and Python-version claims were outside the permitted source set.

**Lines 18–29.** Conditioning on whether a vertex is matched gives the exact ordinary generating-polynomial recursion stated. I regenerated all coefficients by independent vertex deletion and by an eight-mask polynomial transfer for every length from 0 through 40. There are $16\,841\,658\,983\,944$ matchings including the empty one at 17. The Lean artifacts and their dependency on the graph model remain uninspected.

**Lines 31–45.** I independently recovered the reported homology ranges by graph-only constructions. The 294 and 23 critical-cell counts depend on a chosen matching tree, whose implementation I did not inspect. Conditional on those counts, 21 unit cancellations and a zero terminal boundary leave 273 and 2. The independent graph computation recovers these two ranks over $\mathbb Z$. It does not establish which tree or cancellation order the repository used.

**Lines 47–55.** I reproduced the exact raw generator count of 288,721 over 308 transitions and verified a chain equivalence at each via a direct map and contractible associated-graded mapping cone. I did not inspect the repository's particular quotient map or its claimed kernel description. The rank formula, path recursion and graph-only cancellation agree in every degree through length 150.

**Lines 57–67.** Independent path enumeration agrees with the return series through 150. The complete graph has 21 graph edges, 105 disjoint pairs and 105 disjoint triples. Direct simplicial integral cancellation with two orders leaves one 0-cell, one 1-cell and 21 2-cells, hence 20 cancellations in the first differential and 84 in the second. The remaining second-boundary row has gcd 3 in each order. The join cycle reduces respectively to $1$ and $-2$ in the last 1-cell after orienting faces by lexicographic graph-edge order. Both classes generate $\mathbb Z/3$. This provides an internal alternative to reliance on the exact citation of Bouc's theorem.

**Lines 69–86.** The restrictions to open strips and one-ended attachments are appropriate. The paper claims no compatible system of chosen wedge maps. I make no determination of the current open status for wider strips, the project history, prior review, or bibliographic checks.

### How to reproduce this review's finite checks

Run these commands from the directory containing this report, using ordinary Python 3 with assertions enabled. I ran Python 3.9.6 using only its standard library.

```sh
python3 -B audit.py
python3 -B components.py 150
```

- `audit.py` builds all raw $T(X)$ and desired targets for $0\le k\le100$, plus the five exceptional inputs. It verifies degrees, masks, $d^2=0$ and $dQ=Qd$ over the integers on every generator. On the mask diagonal it contracts the mapping cone by unit pivots. This is a sufficient equivalence check because the cone is triangular by mask, each diagonal pivot lifts to a same-label pivot, and cancelling it can only add terms at smaller masks. Equivalently one inducts on the finite mask filtration by contractible graded pieces. The raw counts by family are $99\,861$ for $A$, $128\,337$ for $B$, $60\,441$ for $C$, 8 for the two $J$'s, 27 for $D$, 12 for $E$ and 35 for $G$. The same script checks the signed transfer, determinants, ordinary matching polynomials, the cleared identities, support, table, path counts, three-column links, the complete graph, and sample inequalities. It also independently constructs the graph one edge at a time in both orders for every $n\le17$ and cancels same-label unit pivots. All final boundaries vanish. See `results.txt`.
- `components.py` performs the graph calculation through 150 in both orders with memoization. Each graph edge adds one cone over cells avoiding its endpoints. A bit is forgotten once its last possible use has passed. It uses unit pivots with a different queue order and splits only by actual connected components of the differential support. The key stores the ordered integer boundary matrices, labels and degrees up to a uniform shift. The edge transfers use no predicted states or rank recurrences. Only the final comparisons use the rational series. Both directions give the formula in every degree with zero residual differentials. See `components.txt`.
- These programs check finite assertions and individual arithmetic identities. The general proof depends on the state calculations, levelwise realization and connectivity arguments above.

### Optional intrinsic check on the return count

For the size-graded complex $C$ of a strip, let $C_{<7}$ be the sum of the proper mask sublevels. Geometrically it consists of matchings that leave at least one last-column vertex unoccupied. Labelled equivalences preserve both this subcomplex and the quotient. Every ordinary homology class of every listed state other than $J_7$ has a representative in the sum of proper sublevels, as follows from the explicit bases. Each returning $J_7$ contributes its whole class to the quotient. Consequently the image of
$$
 H_{\ell+j}(C)\longrightarrow H_{\ell+j}(C/C_{<7})
$$
is a free direct summand of rank $d_{\ell,j}$ for $j\ge1$. This characterizes the multiplicity independently of the choices of labelled splittings. It asserts no natural choice of the corresponding wedge maps. As an extra test `components.py` orders non-top columns of the reduced differential first and counts the top columns becoming dependent over $\mathbb Z$ using only unit pivots. Since the differential on the full-mask quotient is zero after same-label cancellation, this measures the rank of the projected cycle lattice. The resulting numbers match $d_{\ell,j}$ through length 150.

### External follow-up list

The supplied CSS text suffices for the conjecture, table and stated ranges. Other bibliographic checks include the historical attributions in `introduction.tex` 90–116, transfer precedents in `signed.tex` 55–58, methodological comparisons in `chains.tex` 93–105, cellular diagram references and exact Hatcher theorem numbering in `geometry.tex` and `continuations.tex`, the attribution of the graph connectivity bound, Bouc's result as quoted via Jonsson, and the matching-tree reference. The topological arguments above use standard absolute and relative Hurewicz, cellular approximation and compression, homological Whitehead, van Kampen, the cofiber sequence, reduced Künneth and Freudenthal in their conventional forms. I verified the hypotheses and ranges mathematically without consulting outside copies of these sources.
