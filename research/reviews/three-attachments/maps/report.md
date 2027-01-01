# Referee report on the common summand and the image of the inclusion

## Verdict

The proposed strengthening of Theorem 7.1 is correct, conditional on the stated labelled realization and transition results of the manuscript. I found no counterexample to its claims. There are two substantive improvements.

* The **whole wedge equivalence**, including its complementary functor, may be chosen naturally in the based homotopy category for a fixed strip length. Using the actual matching number removes the apparent borderline in the compression argument.
* **Two added isolated vertices suffice**, and one cannot guarantee the same conclusion with one. For an edgeless tail there is an exact classification of the inclusion for all joining sets. The companion note gives the proof, including a distinction between the common summand and the full varying image.

This is a mathematical review of the supplied material. It makes no claim of bibliographic priority. The substantive advance over the frozen Theorem 7.1 is control of a specified inclusion and of its behavior under morphisms. An objectwise list of homotopy types would not imply those conclusions.

## Paragraph-by-paragraph review

### Setup and claim, lines 3–44

The specified domain of naturality is appropriate. Fix the grid and allow inclusions of graphs and of joining sets, including adding vertices with no edges and turning an edgeless tail into a tail with edges. The choice of a grid basepoint in $P$ is harmless. For the join involving $A$, choose a finite simplicial wedge of spheres with a base vertex. A based cellular representative of the fixed map $s$ suffices. Equivalently, use a based simplicial approximation after subdividing the source. Use augmented joins with the unit $\{\varnothing\}$ throughout.

The phrase “as a direct summand” holds both in the target and in the indicated image. Indeed for any homology theory on which the displayed maps act, if $s_F$ factors through $i$ and $p_Fs_F=1$, then
$$
 \operatorname{im}i_* =
 \operatorname{im}(s_F)_* \oplus
 \bigl(\operatorname{im}i_*\cap\ker(p_F)_*\bigr).
$$
No dimension or field assumption enters this identity. For ordinary reduced homology it works for every fixed abelian coefficient group, including when the tail contributes torsion. The wording “all homology groups below are reduced and integral” should include “unless otherwise specified.”

### The leaf model, lines 55–65

This is correct. If a matching contains a private leaf edge, it lies in the corresponding closed star. Otherwise an uncovered boundary vertex allows the corresponding edge to be added, since its private endpoint is unused. Conversely, membership in any of these stars forces the grid part to omit that boundary vertex. Pairwise edge-disjointness of the private edges and the flag property of the matching complex give exactly the stated multiple intersections. Every intersection is nonempty and contractible. The collapsed subcomplex is a CW subcomplex containing the basepoint, so the quotient is a based homotopy equivalence. Its restriction to the grid is the specified quotient arrow, with the indicated target identification.

This three-star proof requires genuine private edges. For a larger joining set the same stars need not cover the part being collapsed. The image statement nevertheless persists upon adding further joining edges on the same tail, by factorization of the inclusions and the common retraction.

### From labelled levels to a quotient arrow, lines 67–75

The gluing argument is valid. It suffices to take the three maximal proper masks $3,5,6$. Intersections are exactly the levels at their bitwise intersections. A map of the two diagrams inducing homotopy equivalences on all levels induces an equivalence on their unions by the gluing lemma for CW subcomplexes. On the full levels it is also an equivalence. This gives an equivalence of quotient arrows, using homotopy invariance of the cofiber for an inclusion of subcomplexes.

On the grid the union is $\mathcal S P$, including the empty-face cell. The pole-to-pole arc over the chosen grid basepoint is contained in the suspended proper union. Collapsing it therefore gives a map of pairs, and the corresponding quotient is the threefold reduced suspension of $U/P$. There is no choice of a basepoint in a tail in this step.

### Terminal-state calculation, lines 77–99

The full-label cell data agree with the definitions in the manuscript. Before the common shift, the relevant degrees are as follows.

| Terminal state | Ordinary homology degree | Degree of every full-label cell |
|---|---:|---:|
| $J_7$ | 0 | 0 |
| $J_3,J_6$ | 0 | absent |
| $A_k,B_k,G$ | 1 | 2 when present |
| $E$ | 0 | 1 |
| $D$ | acyclic | 2 |
| $C_k$, including $C_0$ | acyclic | 1 |

Reflection preserves every entry. In each individual state, removing the proper levels leaves cells in one dimension. The quotient is a wedge of spheres, since each attaching map lands in the lower skeleton of that state. For $A_k,B_k,G,E$ the equivalence from the ordinary sphere wedge to the state can be made cellular. Its image then misses the full-label open cells and lies in the proper subcomplex. The induced map to the quotient is null in the based homotopy category. This verification is stronger than vanishing on homology and is essential for the factorization claim.

The shifts telescope as stated. A path with $j$ returns ending at $X$ has raw shift $\ell+j-a(X)$. With the additional two degrees of the realization and the three suspensions removed, an old degree $q$ contributes dimension $\ell+j-a(X)+q-1$. This gives $\ell+j-1$ for a surviving $J_7$ and $\ell+j$ for all other full-label cells. Every return takes at least ten steps. The first-return series of Section 7 gives the asserted multiplicities. There is no zero-return terminal $J_7$ at positive length.

### Desuspending the arrow, lines 101–113

The stated bounds are sufficient. The leaf model gives simple connectivity of $V$, and the suspended homology calculation then gives $(\ell-1)$-connectivity by successive Hurewicz isomorphisms. The source is $(\ell-2)$-connected. With $t=\lfloor\ell/10\rfloor$, the largest source dimension is $\ell+t-1$, and the largest target dimension is at most $\ell+t$. Both lie in the asserted injective as well as surjective ranges.

Choose the two equivalences *from* sphere wedges to their respective spaces. Lift their summands individually. The suspended commuting square for the arrow then descends by injectivity on each source sphere with target $V$. This verifies the block form in the based homotopy category, including the absence of terms invisible to homology. Denote by $u:U\to A$ the source projection in these coordinates. One has $u\simeq pq$, $us\simeq 1$, and $q\simeq qsu$.

### Quotient after joining, lines 117–128

The two subcomplexes $Y_H,Z$ cover $X_{H,F}$, and their intersection is exactly $P*T$. Every joining edge occupies one boundary vertex, which its grid part must leave uncovered. Thus
$$
 X_{H,F}/Z\cong (U*T)/(P*T)\cong (U/P)\wedge T^\diamond .
$$
For nonempty $|T|$, take join parameter zero at $U$ and one at $T$. The copy at parameter one is collapsed to the base pole and the other endpoint of the suspension is the pole corresponding to $U$. This is a natural homeomorphism of the quotients. For $|T|=\varnothing$, define it by $u\mapsto[q(u),N]$, where $N$ is the nonbase pole of $S^0$. These descriptions agree under every inclusion, including the first edge of a tail. In particular no map choosing a vertex of a nonempty tail is needed.

### Natural maps and equality of images, lines 130–146

The map $\rho_W$ collapses the contractible subcomplex $\{w_0\}*T$. For an edgeless tail that subcomplex is a single point. For inclusions from such a tail to one with an edge, the source is included at the nonbase pole. This based map $S^0\to T'^\diamond$ is nullhomotopic when the new realization is nonempty. This agrees with the inclusion of $W$ into the larger join. Adding isolated vertices without adding tail edges leaves $T$, the poles and the map $\rho_W$ unchanged.

The quotient identities are strict in the join models. Their inverses in the based homotopy category are natural, yielding $p_Fs_F=1$. In the private-leaf example $Z$ is contractible even with an arbitrary extra tail. The three private endpoints are isolated in that tail. Since $q_F$ is now an equivalence and $q=qsu$, one obtains the more explicit factorization
$$
 i \simeq s_F\,(u\wedge1)\rho_U .
$$
This proves equality of the images with every fixed coefficient group. It also proves an equality on homotopy classes after applying any based covariant functor to this split factorization.

### Relative compression, lines 150–165

The written argument is valid. In the reduced mapping cylinder of a cellular representative of $s_F$, the copy of $A_H$ at the free end and the copy of $X$ are subcomplexes. The specified homotopies give the map of pairs into the product and the wedge. One must compress relative to the free end only. The map on $X$ is thereby allowed to move by a homotopy. The claimed projection identities are identities of homotopy classes.

The dimension bound is correct also for $r=0$. The suspended tail model has dimension $r$, with $S^0$ of dimension zero in the edgeless case. Thus
$$
 \dim A_H+1\le\ell+\lfloor\ell/10\rfloor+r\le h+r-1.
$$
The cone is simply connected by van Kampen, and the splitting of the homology injection makes its reduced homology a quotient of that of $X$. The connectivity assertion follows by Hurewicz. The relative homology of the product modulo the wedge vanishes through degree $a+c+1$ by the reduced Künneth theorem. The two spaces are simply connected, so relative Hurewicz gives the needed relative homotopy vanishing through the same degree. The homology of the wedge is the direct sum identified by the two projections. This proves the stated equivalence with the specified incoming inclusion.

## A shorter proof giving a natural complementary wedge

Let $D=(H,F)$, $X_D=X_{H,F}$, $\mu_D=\nu(G)$, $r=\nu(H)$, and take
$$
 c_D=\left\lfloor\frac{\mu_D-1}{2}\right\rfloor-1,
 \qquad a_D=\ell+\left\lfloor\frac{r-1}{2}\right\rfloor .
$$
Use a fixed cellular $s:A\to U$ and the **strictly natural** join map
$$
 j_D=i_D(s*1):A*T\longrightarrow X_D .
$$
Take its pointwise reduced mapping cone $C_D$ and cone map $\pi_D:X_D\to C_D$. These are functorial because the join squares commute strictly. Taking a cone on an arbitrary representative of a morphism of the homotopy category would not by itself give this functoriality. Use the section $s_D=j_D\rho_A^{-1}$ and retraction $p_D$ of the proposal in the homotopy category.

The map from $A_H\vee C_D$ to $A_H\times C_D$ is $k_D$-connected for $k_D=a_D+c_D+1$. Since $\dim X_D=\mu_D-1$, the exact slack is
$$
 k_D-\dim X_D=a_D-\left\lfloor\frac{\mu_D}{2}\right\rfloor\ge1 .
$$
Indeed $\mu_D\le h+r$ and $h=\lfloor(3\ell+3)/2\rfloor\le2\ell-3$ for $\ell\ge10$. This single inequality resolves both parities. Moreover $\dim A_H\le\dim X_D$ by $\mu_D\ge\lfloor3\ell/2\rfloor+r$.

A $k$-connected inclusion induces a bijection on based homotopy classes out of any CW complex of dimension below $k$. Existence follows by cellular compression, and uniqueness follows by compressing a homotopy relative to its ends and basepoint. Consequently $(p_D,\pi_D)$ has a unique lift in the based homotopy category
$$
 f_D:X_D\longrightarrow A_H\vee C_D .
$$
The composites $f_Ds_D$ and the first wedge inclusion have the same two projections and hence coincide. For $D\subseteq D'$, the two candidate composites from $X_D$ to $A_{H'}\vee C_{D'}$ also have the same projections. Here $\dim X_D\le\dim X_{D'}<k_{D'}$, so uniqueness proves naturality. The projections induce a homology isomorphism, and simple connectivity gives a homotopy equivalence. The inverses are natural in the same category.

This proves a natural wedge decomposition for fixed $\ell$. No claim of a strictly commuting point-set wedge equivalence or compatibility in $\ell$ is needed.

## An independent graph interpretation of the quotient

The three minimal matchings covering the last column are the three horizontal edges together, or either vertical edge together with the remaining horizontal edge. Every matching outside $P$ contains exactly one such minimal matching $L$, namely its edges incident to the last column. Distinct pieces meet only in $P$. Therefore $V$ is a wedge of the quotients
$$
 \frac{\Delta(L)*\mathcal M(G_\ell-V(L))}
      {\partial\Delta(L)*\mathcal M(G_\ell-V(L))}.
$$
Each has the homotopy type of the $|L|$-fold suspension of its residual matching complex. This gives
$$
 V\simeq \Sigma^3\mathcal M(G_{\ell-2})
 \ \vee\ \bigvee^2\Sigma^2\mathcal M(G_{\ell-1}-v_{\rm corner}),
$$
where the corner is at the right end. The argument describes the target of the quotient. The block form of the arrow still needs the labelled argument.

## A uniform connectivity improvement for arbitrary tails

There is also a useful stronger estimate when other applications require injectivity of suspension on maps out of the whole attached complex. Every boundary-deleted grid matching complex has reduced homology zero below $\ell-2$. Indeed its threefold suspension in the labelled model is a single level, and the smallest possible cell dimension in any terminal state is $\ell+1$.

Filter $X$ by the number of joining edges. For a size-$s$ matching $J$ of joining edges, let $R_J$ and $D_J$ be its sets of grid and tail endpoints. For $s\ge1$, the successive quotient is a wedge over the choices of $J$ of
$$
 \Sigma^s\bigl(\mathcal M(G_\ell-R_J)*\mathcal M(H-D_J)\bigr).
$$
This follows by collapsing the boundary of each joining simplex, just as in the preceding paragraph. The residual tail has matching number at least $r-s$. With the augmented degree $-1$ convention for an edgeless tail, the first possible homology degree of this quotient is at least
$$
 \ell-1+s+\left\lfloor\frac{r-s-1}{2}\right\rfloor
 \ge\ell-1+\left\lfloor\frac r2\right\rfloor .
$$
If $r-s<0$, the same lower bound on the tail is automatic. The initial layer $U*T$ satisfies the same estimate by the ordinary grid homology formula. The long exact sequences and simple connectivity imply
$$
 \operatorname{conn}X\ge b=\ell-2+\lfloor r/2\rfloor.
$$
Since $h\le2\ell-4$ for $\ell\ge10$, one has $\dim X\le h+r-1\le2b$. Thus the whole attached space lies in the injective as well as surjective Freudenthal range. The actual-matching-number proof above is shorter if only the natural wedge is wanted.

## Direct unsuspended variant

A direct start at four columns gives a second route, independent of the Freudenthal argument for the attachment. The transition calculation gives
$$
 T^4J_7\simeq A_3[3]\oplus 3(J_3\oplus J_6)[4]
                   \oplus(D\oplus\overline D)[3].
$$
Subtracting one from the size grading places the cells in dimensions $[2,4]$. All top labels are full and ordinary $H_2$ vanishes. Base the genuine four-column complex at an edge of the first column. Each sublevel is obtained from $M_3$ by adding allowed edges of the fourth column. At most one old grid vertex is deleted when computing any new link. A matching of size at least three survives in that link, so it is connected by the matching-number bound. Van Kampen and the explicit simple connectivity of $M_3$ imply simple connectivity of every sublevel.

For the realization lemma the target may have other zero- and one-cells provided every sublevel is simply connected. Use $C_*(Y,\{*\})$. The inclusion of each two-skeleton induces the same fundamental group as the full sublevel. All higher skeleton and relative Hurewicz arguments in the lemma then apply verbatim. The augmentation projects to the relative complex by killing the empty face and the chosen vertex. These two generators form a contractible pair of label zero, so this is a labelled equivalence. The lemma now supplies a map from the small wedge to the actual four-column complex, levelwise an equivalence.

For later columns every added edge is disjoint from the chosen base edge. Collapsing its arc to the basepoint gives the reduced cone operation on every relevant level. For all attachments at once one can collapse $\{*\}*\mathcal M(H\cup F)$ in the actual complex, where the second graph uses just the joining and tail edges. This contractible subcomplex includes all matchings with no grid edge. The quotient is natural under inclusions. It is the simultaneous version of the successive reduced cone operations. Filtering by the added simplices gives the same comparison on level equivalences. In this model the wedge of terminal states extends summand by summand, and the $J_7$ terms give the required natural wedge directly. The companion note spells out the corresponding exact calculation for an edgeless tail.

The direct start is valid from length four onward. Statements about all smaller lengths require a separate argument or the original suspended comparison.

## Companion proofs and reproducible finite checks

The [image calculation](minimal.md) gives the exact kernel and the sharp two-vertex construction. The [target calculation](targets.md) and [short strips](short.md) determine the full homotopy types for an edgeless tail. For arbitrary fixed tails, the [rank argument](universal.md) uses stabilization of boundary kernels, and the [integral module argument](modules.md) also controls torsion. Each argument specifies its own hypotheses and range.

The following commands use only Python 3.9 or later and its standard library. Keep the three scripts together.

~~~sh
python3 check_images.py --through 12
python3 check_targets.py --through 12 --series 55 --direct-lengths 5
python3 check_padding.py --through 100
~~~

The first run checked 50,688 extended matrices and 222,720 old cycle coordinates. The second checked 69,120 matrices of the entire extended complexes. Both used every one of the 512 possible joining graphs to three outside vertices and the fields of orders 2, 3 and 101. The second run also compared direct matching enumeration for lengths one through five to the transition calculation for three nested attachment pairs over the same fields. These include an internal triangle and an enlargement of the tail edge set. It checked the denominator-cleared series through length 55. The third run checked 247,652 old generators in the nine residue families, including intermediate indices. It verified both chain maps, the label restrictions, commutation, the right-map pivots, equal-mask coverage and affine degree counts.

These are finite checks. They do not certify integral torsion or infinite families on their own. The integral arguments and the all-index formulas are given in the companion proofs.
