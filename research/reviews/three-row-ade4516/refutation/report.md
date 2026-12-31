# Independent referee report C

> Internal AI review of the [frozen source](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper) · 31 December 2026 UTC · [Scope and follow-up](../README.md)

**Matching complexes of three-row grids**, frozen source supplied as `ade4516`, 31 December 2026. The line ranges below refer to the supplied TeX and BibTeX files. I inspected the 19-page rendering and the original Chauhan–Sharma–Shukla (CSS) source supplied as arXiv:2609.27366v1, especially original pages 1, 2 and 22. This is an offline mathematical review. I did not inspect repository implementations, other reviews or external literature.

## Verdict

I find the refutation correct, including the claim that ten is the first failing length. I also find the argument for the full homotopy classification and the arbitrary-tail theorem mathematically sound under the usual CW conventions. I found no fatal gap or major mathematical correction. My recommendation on correctness is **minor revision**, subject to separate source and reproducibility checks. The distinction between the first obstruction from Euler characteristic at 17 and the first failure at 10 is essential and is respected throughout the draft.

I give an independent geometric certificate of the failure at 10 below. It yields two explicit ten-spheres with independent integral pairings and an elementary splitting for arbitrary attachments to column ten. I also give a short finite check of the complete homology up to length 10 with no use of the proposed state families. Taken together these arguments independently settle the threshold, the homotopy type at ten and a lower bound in every claimed nonzero degree at all lengths. The exact general multiplicities, the exclusion of further degrees and the general return counts require further arguments. I checked the manuscript's proofs for those separately.

**Proposed changes in order of value**

1. Include the ten-column geometric certificate, or an equivalent direct witness, in the paper. The reader can then settle the original conjecture at its first failure independently of the long classification. The current six-coordinate proof is already a valid disproof.
2. At `chains.tex` 99–129, repeat the old-degree, free-homology and support hypotheses inside Lemma 3.2. They are stated in its preamble and are used essentially. At `geometry.tex` 162–203 say explicitly that the width bounds refer to the reduced output model on the right of (7). The unreduced target can have much larger width.
3. Specify the basepoint convention for iterated suspensions of a nonempty disconnected matching complex and say once that the choice is irrelevant up to unbased homotopy after one suspension. At `introduction.tex` 109–111 supply the CSS ranges for top homology vanishing and simple connectivity. Write “reduced integral homology” for their Table 1, particularly at one column.
4. For reproducibility cite an immutable revision or archive of the programs alongside `verification.tex` 3–67. The arithmetic can be checked independently. Which scripts, Python versions and Lean files run as claimed is a distinct question outside the supplied source bundle.

## 1. Original problem and an independent geometric witness

### 1.1 Scope of the original conjecture

The original text lines 10–12, 32–37 and 103–109 define matchings, Cartesian products, paths on **vertices** and the face dimension. Lines 59–65 give the two theorems and the connectivity corollary with their respective ranges. Lines 2136–2147 and printed page 22 give the integral table, its interpretation, and Conjecture 4.1. The conjecture is for every integer $n\ge1$ and requires a wedge of spheres all of dimension $n-1$. The numerical table stops at nine. No change of product, indexing, coefficient system, matching notion or boundary condition is needed. For $n=10$ the complex has simplicial dimension 14 from a perfect matching. A class in degree 10 is strictly below that dimension and is consistent with the CSS vanishing theorem. The older unrestricted wedge question is logically different.

### 1.2 A sphere built inside the ten-column grid

Use rows $a,b,c$ and columns $1,\ldots,10$. Select the following **subgraph**, ignoring extra edges of the grid. The first three rows of the display are cyclic and the last two are paths.
$$
\begin{array}{llllllll}
a_1 & a_2 & a_3 & b_3 & b_2 & c_2 & c_1 & b_1\\
a_4 & a_5 & a_6 & a_7 & b_7 & b_6 & b_5 & b_4\\
a_8 & a_9 & a_{10} & b_{10} & c_{10} & c_9 & b_9 & b_8\\
c_3 & c_4 & c_5\\
c_6 & c_7 & c_8
\end{array}
$$
Consecutive vertices, including the closing pairs of the cycles, are adjacent and the five lists partition all 30 vertices. The corresponding matching complex is the join of the five matching complexes, included in the full complex.

In each eight-cycle number the edges $e_0,\ldots,e_7$ from the first pair, reading cyclically modulo 8. Inside its matching complex take the eight triangles
$$
 \{e_i,e_{i+2},e_{i+5}\}\quad(0\le i<8)
$$
and the four cap triangles with indices $024,046,135,157$. These triples have no consecutive indices. The eight side triangles form the lateral surface of a square antiprism. Its two square rims are $0246$ and $1357$, and each vertex $i$ has cross edges to $i+3,i-3$. The caps triangulate the rims along $04,15$. This is a PL two-sphere. The two paths each give $S^0$, so the join contains the PL sphere
$$
 S=S^2*S^2*S^2*S^0*S^0\cong S^{10}.
$$

Choose the three side triangles with $i=3,3,1$, respectively, and the last edge of each path. Their join is the 11-edge face
$$
\begin{aligned}
 F=\{&b_2b_3,c_1c_2,a_1a_2,\ a_7b_7,b_5b_6,a_4a_5,\\
     &a_9a_{10},b_{10}c_{10},b_8b_9,\ c_4c_5,c_7c_8\}.
\end{aligned}
$$
The uncovered vertices are exactly
$$
 a_3,a_6,a_8,b_1,b_4,c_3,c_6,c_9.
$$
They are independent in the full grid. Thus $F$ is maximal in $M_{10}$. It also covers all of column ten. Reflect in the middle row to obtain $S'$ and $F'$. The edge $a_7b_7$ of $F$ is absent from the reflected subgraph, and the reflected edge is absent from the original subgraph. Consequently neither distinguished face lies in the other sphere.

A cochain supported on one oriented maximal face is a cocycle. Orient the two spheres to give coefficient $+1$ on their respective faces. The pairing of the two cocycles with the two sphere cycles is the $2\times2$ identity over $\mathbb Z$. This proves the presence of a free rank-two direct summand in $\widetilde H_{10}(M_{10})$ by inspection. The script `finite_certificate.py` also expands both cycles, each of size $12^3\cdot 2^2=6912$, checks all ambient matching conditions, computes the ordinary signed boundaries and verifies the pairing.

### 1.3 Direct unstable splitting and failures at all subsequent lengths

Let $Y=\mathcal M(H)$ for any disjoint graph $H$ attached by arbitrary edges to the last column. In the enlarged complex $X$, the links of $F,F'$ are both exactly $Y$. Their exposed vertices in the grid have no internal edge and the last column is saturated. The faces cannot have a common coface, since they are distinct maximal grid matchings.

Let $D$ consist of the faces of $X$ containing neither $F$ nor $F'$ as a subset. We recover $X$ by attaching the two contractible stars $\Delta F*Y,\Delta F'*Y$ along their respective subcomplexes $\partial\Delta F*Y,\partial\Delta F'*Y$. Their mutual intersection is already in $D$. The first attaching inclusion factors through
$$
 (S\setminus \operatorname{int}\Delta F)*Y\ \subset D ,
$$
a join with a PL ball. For the empty-face tail this space is the ball itself. The entire join lies in $X$ because the selected grid edges and the internal edges of $H$ are in disjoint vertex sets. The ball avoids the reflected face. The reflected attaching map is null by the same argument. The gluings are along simplicial cofibrations, and $D$ is path connected since deleting cofaces of size at least 11 preserves the connected one-skeleton. It follows that
$$
 X\simeq D\vee\Sigma^{11}|Y|\vee\Sigma^{11}|Y|.
$$
If $H$ has no edges use the simplicial join unit $\{\varnothing\}$. Each attaching space is then a nine-sphere, giving a ten-sphere summand. In particular this proves the ten-column case of Theorem 7.1 without a stable argument.

For a bare strip of length $n$, taking only the two vertical edges per column gives an $(n-1)$-sphere as the join of $n$ copies of $S^0$. The facet $F_0$ obtained by alternating top and bottom choices leaves just one exposed vertex in each column, with no two adjacent. It is maximal. For $n\ge10$, take $H=G_{n-10}$, interpreting the tail as edgeless at equality. The same deletion argument works with all three faces $F_0,F,F'$ simultaneously. Neither $F$ nor $F'$ lies in the vertical sphere, and neither $S*Y$ nor $S'*Y$ contains $F_0$. Indeed these joins allow at most nine vertical edges in the first ten columns. This gives simultaneous summands $S^{n-1}$ and two copies of $\Sigma^{11}M_{n-10}$. For lengths $2$ through $9$ the elementary pairing on the vertical sphere gives the bottom class, and the same facet deletion gives a bottom sphere summand for $n\ge3$ once connectivity of the one-skeleton after deletion is observed. At $n=2$ one may use the direct graph computation below and $M_1=S^0$.

Iterating the splitting gives at least $2^j$ sphere summands of degree $n+j-1$ for each $0\le j\le\lfloor n/10\rfloor$, including the convention at a final empty tail. In particular the prediction fails for every $n\ge10$. Excluding all other dimensions and determining exact counts inside this range require an upper bound or a classification. The geometric construction alone gives neither.

## 2. Independent finite proof of minimality and of the ranks at ten

This computation uses no strip recursion and no data from CSS. It also avoids assumptions about field coefficients. The two scripts use one finite acyclic matching method with two different edge orders.

### 2.1 Construction and justification

Build the conflict graph on grid edges. In any residual graph, choose a vertex $p$ of minimum degree, breaking ties by the original edge order. List the neighbors $w_1,\ldots,w_t$ in decreasing residual degree, breaking ties by increasing edge order. Partition the independent sets. Those containing none of the neighbors are paired by toggling $p$. In branch $i$ force the first selected neighbor $w_i$ and recurse on the graph left after deleting its closed neighborhood and the earlier $w_j$. On the empty graph the only residual choice is the empty set, a critical leaf. If the residual pivot is isolated there are no branches and all faces there are paired. Thus the polynomial counting critical faces by cardinality satisfies
$$
 L(\emptyset)=1,\qquad L(G)=z\sum_{i=1}^t L(G-N[w_i]-\{w_1,\ldots,w_{i-1}\})
$$
on nonempty residual graphs.

Direct face incidences down, reversing the matched incidences. Along a directed path the branch index can only increase, with the no-neighbor branch last. Inside this last branch an upward insertion of the pivot cannot be undone. The other branches are acyclic by induction. Hence the matching is acyclic, including the empty face used in the augmented complex.

Over $\mathbb Z$, let $K$ be spanned by all upper matched faces $g$ and their boundaries $dg$. In each degree the coefficient array of the matched lower faces in these boundaries is triangular up to reordering, with diagonal entries $\pm1$. An off-diagonal incidence from an upper face to a different lower one directs a path to that lower face's mate. A cycle among these pairs is excluded by the preceding argument. Replacing the lower faces with the boundaries of their mates therefore gives an integral basis of the original chains together with the upper and critical faces. The subcomplex $K$ is a direct sum of contractible pairs. Passing to the quotient leaves a free complex on the critical faces and preserves integral homology.

For a lower face $f$ with mate $g$, put $\epsilon(g,e)=(-1)^{\#\{b\in g:b<e\}}$. Projection $\rho$ to the quotient sends critical faces to themselves, upper faces to zero, and obeys
$$
 \rho(f)=-\epsilon(g,g\setminus f)\sum_{e\in f}\epsilon(g,e)\rho(g-\{e\}).
$$
In this formula the second argument $g\setminus f$ denotes its unique edge. This recursion is finite by acyclicity. Applying $\rho$ to each critical boundary computes the differential over the integers.

### 2.2 Results

Index vertices by $3i+j$ with columns $i$ and rows $j$ starting at zero. In each column order edges by the pair (starting row, endpoint increment) in the order
$$
 (0,1),(0,3),(2,3),(1,1),(1,3)
$$
omitting absent edges. The file `finite_certificate.py` applies precisely the preceding construction.

| Columns | Critical cardinality | Number |
|---|---|---|
| 1, 2, 3 | $n$ only | 1, 2, 5 |
| 4, 5, 6 | $n$ only | 9, 16, 31 |
| 7, 8, 9 | $n$ only | 55, 94, 163 |
| 10 | 10 and 11 | 275 and 4 |

For ten columns encode a face by the mask with bit $i$ indicating edge $i$ in zero-based order. Sort the critical faces of each cardinality in increasing numerical mask order and number rows starting from 1. The four size-eleven masks are $40142928806918,40142928814086,73122908931078,73122908938246$. With $E_i$ denoting a unit coordinate, the four columns are
$$
 E_{100}-E_{215}+E_{254},\quad 0,\quad 0,\quad -E_{72}-E_{143}+E_{172}.
$$
Their image has rank two and is a primitive sublattice, as seen by using rows 100 and 72. This proves reduced integral ranks $273,2$ in degrees 9 and 10 with no torsion or other groups. The order in `second_order.py` instead sorts by edge endpoints. It yields the reported 294 and 23 critical faces with 21 unit pivots, leaving the same free groups. This establishes the numerical feasibility of the report's finite claims, without attesting to the project programs.

The first nine lengths have zero differential in the quotient. For $3\le n\le9$, simple connectivity from the elementary argument in `geometry.tex` 220–258 and the first nonzero Hurewicz theorem realize the unique free homology group by a wedge of spheres. Homological Whitehead then gives the equivalence. At two columns the three perfect matchings are the all-horizontal matching and the two choices of a single outer horizontal edge with vertical edges covering the rest. Each triangle collapses along a free edge. The remaining connected graph has first Betti number two. One column gives two points. For ten columns the deletion of the two distinguished 10-faces preserves simple connectivity because it preserves the two-skeleton. The preceding splitting and ranks leave only $\widetilde H_9(D)=\mathbb Z^{273}$, so $D\simeq\bigvee^{273} S^9$ by the same Hurewicz and Whitehead argument. This independent finite proof establishes the precise first failure and the full type at that length.

## 3. Source-by-source mathematical audit

A pass records a check of the reasoning, conditional on earlier results explicitly invoked. A minor item is a local improvement. External items are outside this offline evidence set. They do not enter the logic of the main theorem except for standard results whose required hypotheses are checked below.

### `main.tex` and `introduction.tex`

| File and lines | Assessment |
|---|---|
| `main.tex` 1–39, 40–64, 65–78, 79–93 | Formatting, theorem counters, macros, metadata, title, scope and input order are coherent. Rendering preserves the mathematics. Project identity, URL contents and authorship declarations are external. |
| `introduction.tex` 1–16 | Pass. The abstract properly distinguishes the first failure and the later independent sign witness. The width-two realization argument and desuspension are separate necessities. |
| 18–29 | Pass. The source problem agrees with the conventions in Section 1.1 above. |
| 31–55 | Pass. The shift by one is forced by the empty face. $Q(0)=P(0)=1$ makes the coefficient formula well-defined. The separate rank and realization arguments below are needed to justify the asserted wedge. |
| 57–72 | Pass. Multiplication by $R/Q$ contributes at least twice the shifted coefficient, and multiplying by $x^{10}t$ adds 11 to the sphere dimension. The leading term gives $2^q$ at $10q$. The wedge comparison proves existence without prescribing maps. |
| 74–88 | Pass. Recalculation gives every table entry, including $6352-6672=-320$ and $21394-68696+4=-47298$. |
| 90–108 | External. CSS lines 38–42, 48–55, 2130–2133 and 2200–2201 corroborate broad background about earlier work and a withdrawn proof. The specific claims about Jonsson, the corrigendum, its formula and question numbering require their own source check. None is used as a premise in the new proof. |
| 109–116 | Minor. CSS Theorem 1.2 assumes $n\ge2$ and Theorem 1.3 assumes $n\ge3$. Their Table 1 uses reduced groups. The distinction between categorical, Cartesian and perfect-matching variants is important. External publication details remain to be checked. |
| 118–129 | Pass. The dependency order is accurate. |

### `signed.tex`

| Lines | Assessment |
|---|---|
| 1–11 | Pass. For a face of size $k$, including zero, the reduced Euler sign is $(-1)^{k-1}$. Thus the normalized sum is $(-1)^n Z_{G_n}(-1)$. Even a zero wedge count cannot give a negative value. |
| 13–31 | Pass. Incoming horizontals were charged previously. At most one vertical can be chosen, and the empty vertical choice has weight one. A transfer path alone need not specify a matching, but a path with the recorded vertical choices does, as stated. Both ends have empty mask. |
| 33–46 | Pass. The entries of a row of $B$ sum over the source orbit for a single target representative. This accounts for the 2 in row three, column two and the $-2$ in row one, column four. I regenerated every entry, including all zeroes. |
| 47–53 | Pass. The displayed powers and the full vector at step 16 match. Direct vertex deletion gives $Z_{G_{17}}(-1)=320$, hence $a_{17}=-320$. Earlier normalized coefficients from 0 to 16 are all positive. |
| 55–66 | Pass for the formula and limitations. Expansion of the actual cofactor and determinant gives exactly the two polynomials, with no cancellation needed. Positive $a_{10}$ alone says nothing decisive about a higher class. The first seven failures of the sign test are supplied by independent arguments. Attribution to Jonsson and Oh is external. |

### `chains.tex`

| Lines | Assessment |
|---|---|
| 1–10 | Pass. The notation switches explicitly from row subsets written as digit strings in Section 2 to binary masks. Complements are $7-S$, so mask 3 is the top pair. |
| 12–24 | Pass. Sublevels are subcomplexes by containment. Labelled chain equivalences restrict with the actual inverse maps and homotopies. Unsigned translation is isomorphic to signed translation by the degree parity factor. |
| 26–52 | Pass. A horizontal choice tests the occupied rows of the previous column. Verticals in the next column need avoid only the new horizontals. The illustration has old mask 3, horizontal mask 4 and vertical mask 3 exactly. |
| 54–72 | Pass. Cross terms cancel in $d^2$ by the old degree, and $d^2(\mathsf v_V y)=dy-dy=0$. The cone gives the vertical-first orientation. The initial fictitious label 7 allows only the empty horizontal set. |
| 74–91 | Pass. For a degree-$a$ map the vertical lift includes $(-1)^a$, so its differential commutator on vertical copies is $(-1)^{a-1}\mathsf v_V(df-(-1)^a fd)$. This yields the correct homotopy sign. A translation compensates by $(-1)^{r\,\#H}$ on horizontal copies. Reversing the order of a chosen subset uses its permutation sign. |
| 93–106 | Minor. No imported perturbation result is necessary. Restate the restrictions on old degrees and sublevel homology in Lemma 3.2 to guard against an invalid generalization. The preamble suffices for these applications. |
| 107–116 | Pass. Integral splittings exist since boundary subgroups and the indicated homology groups are free. The representative section plus boundary lifts is a new basis in each copy and the different choices are allowed because the whole copy has label $H$. Projection of $u$ is the class of $u-hd_Xu$. |
| 117–140 | Pass. Replacing $d_X\ell$ with $d\ell$ is triangular with respect to the number of bits and is label-preserving in both directions. In block coordinates $d_Kh_K+h_Kd_K=1$ and $d_K f=-fd_Z$ show that the proposed section is a chain map and the homotopy has the required sign. |
| 142–150 | Pass. A boundary replacement raises old degree and lowers horizontal size. A lift in old degree one contributes a plus sign. No old degree-two representative survives. This gives exactly the second term $+\pi\partial h\partial i$, with no third term. The resulting equivalence is sufficiently labelled for both vertical cones. |
| 152–171 | Pass. Injectivity makes $dy$ bound at level $S$, and surjectivity supplies $b$ there. Substitution gives $d(u-w)=y-a+b$. The full label on $u$ permits the unrestricted correction by $w$. Simultaneous pair separation is valid since the corrections lie in a common retained complex. |

### `states.tex`

For residue $r=0,1,2$ with $k=3h+r$, I obtained respectively $(p,s_k,l)=(2h,2h,0),(2h+1,2h+1,1),(2h+1,2h+2,0)$. In particular the exceptional cases $k=0,1,2$ are covered directly. The following checks use symbolic indices, including all endpoints.

| Lines | Assessment |
|---|---|
| 1–30, 32–45 | Pass. The eight proposed transitions use one global size grading. The families have all the asserted ranks after forgetting labels, including the acyclic states that cannot yet be discarded. The residues above verify the cardinality of $I$ and the formula for $b_k$. |
| 47–68 | Pass. Labels of all displayed boundaries are permissible. The only vertex with exceptional mask 2 cannot occur in a $\beta$-boundary of mask 5. Each relation has zero boundary. At $k=0$ there is one vertex and exactly the two cones required. |
| 69–93 | Pass. Eliminating the $\beta_i$ with $i\ge1$ has unit diagonal. The $a_i$ are a filling basis, and $a_i-a_{i-1}=\alpha_i$ gives $[\beta_i-a_i]=[g_{i-1}-a_{i-1}]$. At 5 the exceptional vertex survives only in residue zero. The listed restrictions cover each proper mask. |
| 95–113 | Pass. Complementing horizontal masks gives the listed groups. In particular at mask 5 every old vertex is allowed, also $v_0$ in residue one. The label-2 residual point $z$ occurs only in residue zero. |
| 114–131 | Pass. On a negative pair representative with bits $u<v$ the filling at $u$ is added and that at $v$ subtracted. Thus the differences are $g_i-\beta_i,g_i-a_i,\beta_i-a_i$, using projection onto cycles. In residue zero the first differential supplies $-z,+z$ at the two ends and the projected second terms are $w_0,0$. The negative signs on both triple and pair representatives restore $+,-,+$ for the triple. |
| 133–156 | Pass. The residue changes give index shifts $1,0,1$ and the only newly labelled vertex is the initial $z$. The two copies over $w_p$ are retained. Every remaining extra generator is corrected by its own-mask filling basis and has no higher incoming term. Exactly $s_k$ of each stated isolated generator survive. |
| 158–182 | Pass. In residue one $v_0=0$ denotes the zero chain, while $\gamma_1$ is a real cycle of mask 5. The first relation has zero differential even then. The two end relations have distinct unit entries on the end generators, including when $p=0$. |
| 184–210 | Pass. The eliminations at the full mask are integral. At 3 the images give the basis in order. At 6 consecutive differences along the index path, together with $-w_l$, give a unimodular basis by telescoping in both directions. When $l=1$, $\gamma_1$ is absent at 6 but appears at 5. Mask 5 misses precisely $w_{-1}$ when it exists. Singleton 2 leaves the residue-zero class only. |
| 212–237 | Pass. Negating the old one-cycle representatives cancels the singleton deletion sign. In residue zero the special filling at horizontal 1 is legitimately $L_6$. It makes $\delta z=[a_0-L_6]=0$, including $p=0$. |
| 239–254 | Pass. Triple deletion follows $6,5,3$ with signs $+,-,+$. The next chains at $1,2,4$ are $\beta_i-g_i,g_i-a_i,a_i-\beta_i$. The exceptional first projection uses $-g_0+L_6$, giving the stated $e_1(w_0)-e_2(w_0)-z$ after the change of signs. |
| 256–278 | Pass. The successor vertex order gives a triangular integral change to consecutive differences. For residue zero the exceptional $-z$ becomes $\gamma'_1$, exactly the required label-5 cycle. Residue two lacks the successor $\beta'_0$. All successor relations are present. |
| 280–294 | Pass. A vertical with mask 6 may see $e_1$ alone among the singleton types. Mask 3 similarly sees $e_4$. The first and last choices supply both end relations. Every remaining pair can use the common retained complex at the two restriction levels, so Lemma 3.3 applies with $m=2$. Counts and reflections agree. |
| 296–310 | Pass. The choice of the extra path vertex for the full-label boundary is immaterial by telescoping. For $C_0$ the proper homology occurs only at level 3, hence at horizontal mask 4, with precisely one vertical. |
| 311–335 | Pass. In each proper restriction the connected components of the induced forest supply a free basis. Any two successive old positions share exactly one run. Every run has length one or two. Each old position is incident with precisely two run vertices. These facts force the path including at $k=1,2$. The successor starts with $q_2$ for $k\ge2$ and continues in the same cyclic order. |
| 336–341 | Pass. The successor word contains exactly $\lceil k/3\rceil$ copies of 2, leaving $k+1-\lceil k/3\rceil$ available verticals. Retaining one and clearing the others gives $\lfloor2k/3\rfloor$ full-mask generators. |
| 343–359 | Pass. The complete input models have respectively no homology, one degree-zero class, and one degree-one class. The top relations in $D,G$ have a unit entry, so no degree-two class survives. |
| 360–371 | Pass. At $J_3$ the mask-3 cone includes the $e_4$ cell and the other cone over $x_0$ may subtract $e_4$ at label 6. For $D$, remaining old restrictions $0,1,2$ give masks $7,6,5$ with signed difference $6-5$ and no admissible vertical. |
| 373–379 | Pass. At $E$ the inclusions from 5 and 6 identify their generators in the full complex. The second vertical may subtract $e_1$ at mask 3. |
| 381–400 | Pass. The old restrictions 3 and 6 map onto the full degree-one class, while 0 and 4 supply the two degree-zero classes. Independently I obtain $\delta y=[e_1-e_6]=0$. The second deletions for $u$ contribute $e_2$ at mask 1 and $e_1-e_2$ at mask 4, with the mask-2 term projecting to zero. This gives $\delta u=y+a-c$ and $d(u+\mathsf v_3 c)=y+a-\mathsf v_3 w$, as required. |
| 402–404 | Pass. At any finite iteration only finitely many summands occur. Freeness follows from the retained integral bases and the full-mask homology calculation, independently of rational generating series. |

### `series.tex`

| Lines | Assessment |
|---|---|
| 1–18 | Pass. Since $q-1=n+j-1$, the appropriate rank contribution is $t^{q-n}$, and the artificial constant term is precisely that of the starting generator. |
| 19–32 | Pass. Reflection does not change ranks after iteration. Treating the coefficients as Laurent polynomials in $t$ at each fixed power of $x$ legitimizes $(x/t)^m$. The first differences of $s_k$ are $1,1,0$ periodically after $s_0=0$, and $c_k=s_{k-1}$ for $k\ge1$. |
| 33–44 | Pass. The factor for one transition of shift $u$ is $xt^{u-1}$, giving $2xtsU,2xtsC,xtcF$ exactly. Iteration is valid coefficientwise. |
| 45–61 | Pass. I obtain $U=1+xU+x^2(1+xU+(x/t)\Phi_G)$ and $\Phi_G=t+xtb+xt(1+2xs)C$. These give the displayed coupled equations including the $x^3$ on the right. |
| 62–69 | Pass. Clearing denominators in $\mathbb Z[x]$ gives the printed $P,Q,R$ exactly. In particular $R=2x^7 L^3 sc(1+2xs)$ starts in degree ten since $s,c$ start in degrees one and two. |
| 71–78 | Pass. Inverting $Q-tR$ first proves absence of negative $t$-powers. Only then is evaluation at $t=0$ needed. The $xb$ term is positive in every positive degree. $Q^{-1}$ is coefficientwise nonnegative through its factors. Convolution with the leading term of $(R/Q)^j$ gives strict positivity at every allowed length. |
| 80–84 | Pass. At $t=-1$, the displayed polynomial identity holds exactly in $\mathbb Z[x]$. The rank-two coefficient at $x^{10}t$ follows without space-level arguments. |

### `geometry.tex`

The main danger is an attaching map invisible on ordinary chains. I specifically tested whether the proof assumes that a chain equivalence classifies arbitrary spaces, that separate level equivalences automatically cohere, or that a stable wedge always desuspends. It avoids all three assumptions.

| Lines | Assessment |
|---|---|
| 1–21 | Pass. The example with $\mathbb{CP}^2$ is accurate. No one-cells and a single zero-cell ensure simple connectivity at every level. A single constructed map must preserve all sublevels. |
| 23–39 | Pass. The extra hypothesis concerns just labels supporting $(d+2)$-cells. The target may have higher cells, which is important. The realization sought is for a chain map inducing all sublevel homology isomorphisms. |
| 41–51 | Pass. Adding $(d+2)$-cells cannot change $H_d$, so the relevant $(d+1)$-skeleton has vanishing $H_d$. It is $d$-connected by Hurewicz. The top boundary vector is an actual top chain cycle in the skeleton. Equality in its top homology is equality of chains. Based attaching maps may be chosen at the cell's own label. |
| 53–59 | Pass. The target $d$-skeleton inherits vanishing below $d$, hence is $(d-1)$-connected by simple connectivity and Hurewicz. This statement includes $d=2$. Bottom cycles are represented exactly since there are no incoming boundaries in this skeleton. |
| 61–77 | Pass. For $i=d+1$, the preceding skeleton is $(d-1)$-connected. For $i=d+2$, the extra $H_d=0$ at this label gives $d$-connectivity. Cellular approximation gives an $(i-1)$-connected pair. Here $i\ge3$, and the lower skeleton is simply connected. Both Hurewicz isomorphisms apply without a nontrivial fundamental group action. |
| 79–90 | Pass. Naturality and the cellular chain condition give equality of classes of the two boundary maps. The absolute Hurewicz isomorphism in the lower skeleton then gives a based homotopy. A collar changes the representative to the prescribed boundary while preserving its relative class. Constructing once at the cell's own label prevents conflicting choices. Homological Whitehead applies separately to the resulting single map on each sublevel. |
| 92–108 | Pass. The compatible space for an edge is the sublevel excluding both endpoints. At allowed levels the cone map comes from a commutative square. The homology long exact sequence and simple connectivity imply a new level equivalence. A forgotten bit is unrestricted, and a new bit is absent. Reduced cones and all these finite operations commute with wedges. |
| 109–117 | Pass. With the cone coordinate first and oriented towards the base, $d(ez)=z-e\,dz$. Adding 4, 2, 1 puts the chosen coordinates in increasing order. Moving them past an old $q$-cell gives the stated parity. The untouched vertical coordinate matches the sign in (5). |
| 119–137 | Pass. The two-pole cell structure on $\lvert S^0*K\rvert$ has one extra zero-cell for the empty face, and each nonempty face of size $k$ gives a $k$-cell. Two reduced suspensions put these in degrees $k+2$, including when $K=\{\varnothing\}$. The level labels agree with occupancy. |
| 138–153 | Pass. The new simplicial cone boundary before reduction is $\lvert S^0*D\rvert$. The collapsed arc is contractible and a subcomplex in the simplicial triangulation. It meets each disallowing sublevel only at the basepoint. Its collapse at allowing levels produces precisely the reduced cone. The image of the cell from $\{e\}\cup\sigma$ has dimension at most its original dimension in the coarser structure, even when $\sigma=\varnothing$. Smashing with the two outer circles preserves the pushout. |
| 155–160 | Pass. The fictitious full label excludes all initial horizontal cells. The compatible based space at this stage is just the basepoint. Its reduced cone introduces no cell. The first genuine vertical operation therefore starts from the correctly labelled empty face. |
| 162–193 | Minor clarification. These are bounds for the reduced right-hand output of (7). All unshifted width-two states have degree-two cells at the full mask and zero degree-zero homology there. The outputs for $J_3,E$ have no $H_0$. Those for $A_k,G,B_k$ have no $H_1$. The other three outputs have width one or less. The common shift makes the realization lemma applicable. |
| 195–209 | Pass. A labelled chain homotopy equivalence supplies the necessary map from the reduced model into the full target. Applying the lemma in this direction is legitimate even if the target is large. Later columns preserve the entire zigzag, and separate wedges permit the width check per input summand. No global three-degree bound is imposed after many iterations. |
| 211–218 | Pass. A simply connected CW complex with free reduced homology in just one degree has that sphere decomposition by successive Hurewicz and homological Whitehead. An acyclic one is contractible. The additional suspension over $\lvert M_n\rvert$ is accounted for by collapsing a pole-to-pole interval. |
| 220–238 | Pass. For $q\ge3$, $c(q-2)=c(q)-1$. There is no circular appeal to the conjecture. The attaching complex contains a specified surviving matching, so lower connectivity follows by induction on its size bound. The base cases and the transition from nonempty to connected are valid. The snake matching has enough edges at $n=4$ and beyond. |
| 240–258 | Pass. The initial four edges are disjoint. I generated the eight lists from the preceding edges in the printed order. Each agrees exactly, and each disjointness graph is connected. Attaching cones on path-connected spaces preserves simple connectivity. |
| 260–276 | Pass. Once $M_n$ is $(n-2)$-connected, Freudenthal gives surjectivity through $2n-3$. The inequality includes the endpoint at $n=3,4$. Further suspension increases the bound twice as fast as the required degree. Lifting each sphere map and using the natural homology suspension suffices. Homological Whitehead applies to source and target. |
| 278–285 | Pass. Each two-edge face of a perfect matching in the two-column graph has only one completion. The three triangle collapses are compatible. Connectivity and rank two give a wedge of two circles. One column gives exactly two points. |

### `continuations.tex`

| Lines | Assessment |
|---|---|
| 1–23 | Pass with a minor convention. The stated graph is a disjoint tail plus arbitrary cross edges, all on the last grid column. Identifying vertices would be a different statement. For a disconnected nonempty tail matching complex, choose any vertex for the reduced suspension. Collapsing the corresponding interval in the unreduced suspension proves independence of this choice up to homotopy. The edgeless convention is explicit and dimensionally correct. |
| 25–42 | Pass. Only the $C_k$ transition and its reflection return to $J_7$. Replacing the continuation at that first visit with $y$ makes the generating function affine in $y$. The initial constant one contributes to its constant part alone. The coefficient $tR/Q$ counts first returns with excess one. Concatenation gives exactly the asserted copies of shift $\ell+j$. |
| 42–50 | Pass. The shortest exit from the $A$-family occurs at $A_1$ with multiplicity one for each of the two masks. The first positive $c_k$ is $c_2=1$. The displayed walk has 10 steps and total shift 11. The reflected walk accounts for the second copy. |
| 52–63 | Pass. On a full-label sphere a cross edge sees only the basepoint, so its reduced cone introduces no nonbasepoint cells. Forgetting grid bits leaves the seed with empty label for $H$. Applying the same edge construction gives $\Sigma^{\ell+j}\mathcal S\mathcal M(H)$. For a nonempty tail complex this agrees up to homotopy with the third suspension of the factor in (18). For an edgeless tail it gives the sphere of dimension $\ell+j+2$. |
| 65–86 | Pass. At most three joining edges can be used. Optimizing $s+\lfloor(3\ell-s)/2\rfloor$ over $s\le3$ gives the stated upper bound. For $r\ge1$ the tail connectivity bound gains at least $\ell+1$ under suspension. For $r=0$ the first factor is $S^\ell$. The inequalities are verified explicitly below. |
| 88–98 | Pass. The unit to the looped suspension is $(2b+1)$-connected. Apply relative cellular compression to its reduced mapping cylinder and the adjoint of a proposed suspended map. This gives surjectivity in the stated dimension range. Simultaneous suspension preserves the inequalities. Both maps lift and their composite is a homology isomorphism by suspension naturality. It is invertible up to based homotopy. |
| 100–112 | Pass. In the cofiber sequence the split injection gives the quotient description in each degree, even with torsion. Simple connectivity of the cone and Hurewicz give $c$-connectivity. Reduced Künneth for the smash gives relative homology zero below $a+c+2$, with Tor starting later. Both wedge and product are simply connected, allowing relative Hurewicz induction. The dimension bound gives compression through the wedge. On homology the two coordinates are the retraction and quotient, an isomorphism onto the direct sum, so Whitehead finishes. This is the necessary additional argument beyond having a homotopy retract. |
| 114–123 | Pass. I independently computed $\widetilde H_1(\mathcal M(K_7))=\mathbb Z/3$ below. After suspending eleven times its degree is 12. The two copies split for every allowed set of cross edges. The exact attribution to Bouc via Jonsson is external. |

For the floor inequalities, $2c+1\ge m+r-3$ and $2a+1\ge 2\ell+r-1$. The first dominates the bound on $\dim A$ because $m-\ell-\lfloor\ell/10\rfloor\ge2$ when $\ell\ge10$. The second dominates the bound on $\dim X$ since $h\le2\ell$. If $r$ is even then $a+c+2=\ell+r+\lfloor(m-1)/2\rfloor$. For odd $r$ the last floor is $\lfloor m/2\rfloor$. In either case, subtracting $m+2$ from $\ell+\lfloor(m-1)/2\rfloor$ gives $\lceil\ell/4\rceil-3\ge0$. Since $h\le m+2$, the strict final inequality follows. This includes the potentially tight case of edgeless $H$.

### `verification.tex` and `references.bib`

| File and lines | Assessment |
|---|---|
| `verification.tex` 1–17 | Pass for logical independence from computational fitting. External for the public repository, implementation details and runtime versions. The commands and outputs are descriptions, not premises of the proof. |
| 18–29 | Pass for the recurrence, all matching counts through length 40 and the quoted total of $16\,841\,658\,983\,944$ at 17. The proof partitions matchings by the unique status of the chosen vertex. The Lean verification is an external claim. |
| 31–45 | The two reported critical counts and 21 unit pivots are independently reproduced here. The chain runs at lengths 12, 22 and 150 and their particular implementation are external. Their evidence is supplementary. |
| 47–55 | The input model counts give 308 transitions and 288,721 raw generators. Each old label $0,\ldots,7$ gives respectively $12,7,8,5,7,4,5,3$ allowed $(H,V)$ choices. The fact that any program checked every quotient map or ran to length 150 is external. The polynomial equalities themselves were independently checked over the integers. |
| 57–67 | Pass for the return counts through 100 and the complete-graph calculation. In the matching complex of $K_7$ there are $21,105,105$ vertices, edges and triangles. A spanning tree gives 85 integral cycle coordinates. The 105 triangle boundaries admit 84 unit pivots and leave coefficient gcd three in the last coordinate. The oriented join in the text maps to $+1$ in my remaining coordinate, a generator. |
| 69–79 | Pass for scope. A wider strip need not satisfy the vanishing condition. The example above gives explicit representatives at ten and their reflected copies. It leaves open the more general question of compatible inclusion systems. Whether the stated wider questions are presently open needs external literature checks. |
| 81–86 | The research and software provenance claims require independent confirmation. The draft expressly disclaims independent human review and a priority claim. |
| `references.bib` 1–23 | The older problem context is consistent with the CSS bibliography and opening discussion. Check the exact journal status, corrigendum, years, links and page numbering independently. |
| 24–30 | Pass. Authors, title, identifier, version, date and conjecture page agree with the supplied CSS document. |
| 31–50 | Jonsson, Hatcher and Oh publication data and precise pointers are external. The algebraic-topology hypotheses are assessed above. |
| 51–80 | The distinctions among the graph variants and the motivation from labelled reductions and diagrams are clear. Check publication versions and locators externally. No result from those references is needed to fill a gap here. |
| 82–105 | The graph connectivity estimate has a proof in the draft, the small complete graph is checked separately here, and the perturbation and critical-face reductions have direct proofs. Historical attributions, versions and theorem numbers remain external. |

## 4. Reproducing the independent checks

Run these commands in the directory of this report with Python 3.9 or later and assertions enabled. No third-party modules, network access or project files are required.

```sh
python3 -B finite_certificate.py
python3 -B second_order.py
python3 -B arithmetic.py
```

`checks.txt` records the successful output. The primary and alternate finite reductions use a bounded memoization cache. Each took less than 30 MiB of measured resident memory in this run. The matching-polynomial computation uses a separate vertex-deletion recursion and an unsigned column enumerator. The determinant calculation uses the permutation expansion. The polynomial equalities are exact, and the comparisons involving finitely many coefficients or walks are checks over their stated ranges only.

**Final recommendation.** The most useful revision would place the explicit ten-column sphere or an equally direct certificate before the general classification. It explains why the first failure is geometric and gives the central splitting at ten by a direct attachment argument. No change to the claimed theorem statements or multiplicity formulas is indicated by this review.
