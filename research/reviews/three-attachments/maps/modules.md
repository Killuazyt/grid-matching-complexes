# Uniform integral torsion bounds for fixed attachments

## Result

Fix an attachment $D=(H,F)$ at the right end of a three-row strip. The tail $H$ may have arbitrary internal edges. Alternatively fix an inclusion $D\subseteq D'$ preserving the row bits. Let $X_{\ell,D}$ be the matching complex of the resulting graph at positive length $\ell$.

In degree $\ell+j-1$, let $M_{\ell,j}$ be any of the following finitely generated abelian groups.

* The reduced integral homology of $X_{\ell,D}$.
* The integral homology of the pair $(X_{\ell,D'},X_{\ell,D})$.
* The kernel, image or cokernel of the corresponding inclusion on reduced integral homology.

There exists a **single positive integer** $N=N(D,D')$ annihilating the torsion of every such group, for all $\ell$ and $j$ simultaneously. Thus both the possible primes and their exponents are uniformly bounded. The integer may depend on the fixed attachments.

For any one of these choices let $b_{\ell,j}$ be its free rank or its multiplicity of a fixed elementary divisor $\mathbb Z/p^a$. Then
$$
 \sum_{\ell\ge1,\,j\ge0} b_{\ell,j} x^\ell t^j
     =\frac{P_b(x,t)}{Q(x)-tR(x)},\qquad P_b(x,t)\in\mathbb Z[x,t].
$$
Only finitely many elementary-divisor series are nonzero. They and the free-rank series determine all the groups up to isomorphism. This assertion concerns the abstract groups and does not classify the homomorphisms up to changes of basis.

The argument is integral and uses the labelled chain reductions of the manuscript. The main step is to give each growing family **two commuting chain maps** after fixing the residue. Both preserve chain degree and add one to the segment count, which serves as a separate grading.

## Attachment complexes and the reduction to families

Use the manuscript’s size grading. Let $\mathcal E_D W$ denote the extension of a terminal labelled complex $W$ by the attachment-only edges $H\cup F$. For each matching $\tau$ of these edges and old generator $z$ whose mask avoids the rows of $\tau$, there is a generator $\tau z$ of degree $|\tau|+\deg z$, with
$$
 d(\tau z)=(\partial\tau)z+(-1)^{|\tau|}\tau\,d z.
$$
Use this also for $D'$. The relative functor is the quotient by the copies for old matchings. A degree-zero labelled chain map acts on the old coordinate in each allowed copy. All three functors preserve composition, direct sums and chain homotopies. A homogeneous homotopy of degree one has the factor $(-1)^{|\tau|}$. The manuscript’s translation keeps the old matrices unchanged, so the comparison for translation is the identity on copies. The inclusion of the two extended models is natural.

Consequently the old labelled decomposition splits the absolute and relative calculations and the inclusion diagram simultaneously as finite direct sums of extended terminal states with translations. Taking images, kernels or cokernels on homology respects these finite direct sums. Only the three families $A_k,B_k,C_k$ and their reflections have unbounded index. The remaining states give a fixed finite list. For each family it suffices to bound the torsion for all its members in the finitely many normalized chain degrees. Every extension is bounded in degree uniformly in the family index, since the fixed attachment has finitely many edges.

## Index convention for $A$ and $B$

Write $k=3q+\lambda$, $\lambda\in\{0,1,2\}$, and fix $\lambda$. Use $l=\mathbf1_{\lambda=1}$, $p=\lfloor(2k+1)/3\rfloor$ and $m=p-l$. In each residue **allow every $m\ge0$** by using the same state formulas with $p=l+m$, even at intermediate values of $p$ that do not occur for this residue in the original sequence. This is a family of auxiliary labelled chain complexes. The original indices are recovered by the following table.

| $\lambda$ | $l$ | Actual $p$ | Actual $m$ | First actual index |
|---|---:|---:|---:|---:|
| 0 | 0 | $2q$ | $2q$ | $k=0$ |
| 1 | 1 | $2q+1$ | $2q$ | $k=1$ |
| 2 | 0 | $2q+1$ | $2q+1$ | $k=2$ |

Throughout $I=\{1,\ldots,p\}$, with $0$ additionally included just for $\lambda=2$. Empty lists are allowed. The transition formulas involving $T$ are invoked only for actual indices. No transition claim at an intermediate index is required.

In the maps below, a name on the right belongs to the model with one larger $m$. Each formula is a labelled chain map in the sense of nonincreasing masks. Let $u$ add one segment at the left and $v$ one at the right.

## The $A$ family

The vertices are $v_0,\ldots,v_p$, all of mask zero except $v_0$ of mask $2$ at residue one. For $1\le i\le p$ the segment has
$$
 d\alpha_i=v_i-v_{i-1},\quad d\beta_i=v_i,\quad
 d\gamma_i=v_{i-1},\quad dr_i=\alpha_i-\beta_i+\gamma_i
$$
with masks $3,5,6,7$, respectively. The extra $\beta_0$ at residue two fills $v_0$ with mask $5$. The right cap consists of $\mu,\nu$ of masks $3,6$, each filling $v_p$.

* The left map $u$ increases every subscript by one and carries $\mu,\nu$ to the new $\mu,\nu$. In particular $\beta_0$ maps to $\beta_1$ when present. In residue one the old $v_0$ goes from mask $2$ to mask zero, which is allowed.
* The right map $v$ preserves all indexed cells and sends
  $$
   \mu\longmapsto\mu-\alpha_{p+1},\qquad
   \nu\longmapsto\gamma_{p+1}.
  $$
  The two new chains have boundary $v_p$ and retain the permitted masks.

Both maps commute with the differential by the displayed formulas. On indexed cells both composites shift once. On the two right cap cells the answers in either order are $\mu-\alpha_{p+2}$ and $\gamma_{p+2}$. These checks include the actual $A_0$, with no indexed segment, and the auxiliary $p=0$ at residue two, with the extra $\beta_0$. At $k=1$ the special vertex is allowed in the boundaries of $\alpha_1,\gamma_1$ and is absent from $\beta_1$. At $k=2$ the extra $\beta_0$ is distinct from the ordinary $\beta_1$, as required.

## The $B$ family

The vertices $v_l,\ldots,v_p$ all have mask zero. For $l<i\le p$ use the same four segment differentials as for $A$, now with masks $1,2,4,7$. The left cap always has
$$
 d\alpha_l=d L_6=v_l,\qquad dr_L=\alpha_l-L_6,
$$
of masks $1,6,7$. At residue two it also includes $\beta_0$ of mask $2$ filling $v_0$. At residue one it includes
$$
 d\beta_1=v_1,\qquad d\gamma_1=0,\qquad
 dr_1=\alpha_1-\beta_1+\gamma_1,
$$
of masks $2,5,7$. The right cap always has
$$
 d\gamma_{p+1}=dR_3=v_p,\qquad dr_R=\gamma_{p+1}-R_3,
$$
of masks $4,3,7$.

**Left map.** Increase every vertex index by one. Increase all ordinary segment indices $i>l$ by one. Carry the right cap to the right cap, with $\gamma_{p+1}$ going to $\gamma_{p+2}$. On the common part of the left cap put
$$
 \begin{aligned}
 u\alpha_l&=\alpha_l+\alpha_{l+1},\\
 uL_6&=L_6+\beta_{l+1}-\gamma_{l+1},\\
 ur_L&=r_L+r_{l+1}.
 \end{aligned}
$$
The first two chains have boundary $v_{l+1}$. Their difference is exactly $d(r_L+r_{l+1})$. The masks used in $uL_6$ are $6,2,4$, all allowed. At residue two take $u\beta_0=\beta_1$. At residue one take
$$
 u\beta_1=\beta_2,\qquad
 u\gamma_1=\gamma_2-\alpha_1,\qquad
 ur_1=r_2.
$$
The second formula is a cycle of permitted mask $5$. The image of the exceptional relation is
$$
 (\alpha_1+\alpha_2)-\beta_2+(\gamma_2-\alpha_1)
       =\alpha_2-\beta_2+\gamma_2=dr_2.
$$

**Right map.** Preserve all cells by name except $R_3,r_R$, and put
$$
 vR_3=\beta_{p+1}-\alpha_{p+1},\qquad
 vr_R=r_{p+1}.
$$
In particular the old $\gamma_{p+1}$ becomes the ordinary filling of $v_p$ in the new segment. The first displayed chain is supported in mask $3$, fills $v_p$, and gives the relation
$\gamma_{p+1}-(\beta_{p+1}-\alpha_{p+1})=dr_{p+1}$.

**Commutation and endpoints.** The two composites on $R_3,r_R$ are $\beta_{p+2}-\alpha_{p+2},r_{p+2}$, and on $\gamma_{p+1}$ they are $\gamma_{p+2}$. Cells in a left-cap formula after applying $u$ are untouched by the next right map. Applying the right map first also preserves the entire left cap. The remaining indexed cells are shifted once in both orders. This argument holds for $p=l$. The first newly added ordinary segment always has index $l+1$, distinct from the exceptional index one when $l=1$.

In particular the actual $B_0$ has $p=l=0$ with both caps meeting just at $v_0$, and the actual $B_1$ has $p=l=1$ with $\gamma_1$ of mask $5$ and $\gamma_2$ of mask $4$. The auxiliary model with $\lambda=2,p=l=0$ includes $\beta_0$ but no $r_0$. Appending one segment gives the actual $B_2$ with the distinct $r_1,r_L,r_R$. All formulas retain their counts and masks in these cases.

## The $C$ family

Handle $C_0$ separately. For a fixed positive residue sequence write
$$
 k=k_0+3m,\qquad k_0\in\{1,2,3\},\quad m\ge0.
$$
Fix the starting color prescribed for that residue. Let $v_1,\ldots,v_k$ be the colored vertices and orient $e_i$ with $de_i=v_{i+1}-v_i$. Put the extra full-label filling $b$ at $v_1$, so $db=v_1$. The right map preserves every old cell. The left map increases all path indices by three and has
$$
 ub=b+e_1+e_2+e_3.
$$
Its boundary is $v_4$, the image of $v_1$. The three-step translation preserves the colors and all path-edge masks. Since $b$ has full mask, its image is allowed. The maps commute, including on $b$. For $k_0=1$ the target already has the three required edges. At $k_0=2$ the old edge becomes $e_4$ under the left map. The separate $C_0$ is the two-term state of masks $3,7$ and needs no extension to this sequence.

In all three families, reflection gives valid maps by permuting bits in the foregoing descriptions.

## Finite generation and an explicit presentation

Fix one of the three extension functors, a family and a residue. Let $C_m$ denote any one chain degree of the extended model at index $m$. Both maps act in this chain degree. Their commutation makes
$$
 \mathcal C=\bigoplus_{m\ge0} C_m
$$
a graded module over $S=\mathbb Z[u,v]$, with both variables of degree one.

For $m\ge2$ every labelled basis generator at stage $m$ is the image of an individual generator of **the same mask** at stage $m-1$ under at least one of the maps. In $A,B$, take earlier segments and the left endpoint from the right map, and the last segment and right endpoint from the left map. For the last segment its preimage at stage $m-1$ is an ordinary segment because $m\ge2$. In $C$, the two old paths in the new path overlap in at least one vertex. Together they cover every path cell, and the unchanged right image contains $b$. These are equal-mask preimages, so the same assertions hold for every allowed attachment matching $\tau$, also in the relative quotient. Hence $\mathcal C$ is generated by $C_0,C_1$.

The following presentation makes this entirely explicit. The right map is a split injection on the underlying free abelian groups. In $A$ use the pivots $\mu,\gamma_{p+1}$ for the two changed images, in $B$ use $\beta_{p+1},r_{p+1}$, and in $C$ use the old cells themselves. The other images have unchanged distinct names. These pivots remain available for every crossing copy of an old generator, including the relative copies. The rank of $C_m$ is affine in $m$ for every $m\ge0$, since each step adds the same counts of each degree and mask. Consequently for $m\ge2$ there is an exact sequence
$$
 0\longrightarrow C_{m-2}
 \xrightarrow{z\mapsto(vz,-uz)} C_{m-1}\oplus C_{m-1}
 \xrightarrow{(x,y)\mapsto ux+vy} C_m\longrightarrow0 .
$$
The right arrow is onto by the equal-mask preimages. The first image is primitive because its projection onto the first coordinate is a split injection. Commutation makes it lie in the kernel, and affinity of the ranks gives equality of ranks. Primitivity then gives equality of subgroups.

Take free generators for the abelian bases of $C_0,C_1$, in degrees zero and one. For every basis vector $z$ of $C_0$, impose the two relations equating $uz,vz$ to their calculated linear combinations in $C_1$. There are no additional defining relations. Indeed this is a presentation through degree one. A higher relation can be written $ux+vy=0$. The exact sequence expresses the images of $x,y$ as $vz,-uz$ for the same $z$. Lift $z$ by generation and apply induction in degree $m-1$. The relation then follows from $uv=vu$. All differentials and inclusion maps are specified by their values on the first two stages.

## Uniform torsion and eventual multiplicities

The differentials commute with the two actions. The homology in a fixed normalized chain degree is therefore a finitely generated graded $S$-module, because $S$ is Noetherian by the Hilbert basis theorem. The same holds for relative homology and for the kernel, image and cokernel of the maps of homology modules. Taking the graded piece at $m$ gives exactly the group for that index, since the differentials and the inclusion maps have degree zero in $m$.

Let $M$ be any of these modules. Its integer torsion
$$
 T_{\mathbb Z}(M)=\{z\in M\mid nz=0\ \text{for some nonzero integer }n\}
$$
is an $S$-submodule. Choose a finite set of $S$-generators. Each is killed by a nonzero integer, so one positive integer kills all of $T_{\mathbb Z}(M)$. There are only finitely many residue families, reflections, normalized degrees, map statistics and separate states. The product of their bounds works for all original indices. Direct sums and degree shifts do not enlarge an exponent bound. This proves the uniform torsion assertion.

For the free rank use $M\otimes_{\mathbb Z}\mathbb Q$. For a prime $p$ and $a\ge1$ use the graded $\mathbb F_p[u,v]$-module
$$
 E_{p,a}=(p^{a-1}M)[p]=\ker\bigl(p:p^{a-1}M\to p^{a-1}M\bigr).
$$
It is finitely generated. In grade $m$ its dimension counts the $p$-primary elementary divisors of $M_m$ of exponent at least $a$. Subtract the corresponding dimension for $a+1$ to count the summands of order exactly $p^a$.

Every finitely generated graded module $E$ over a field with these two degree-one variables has Hilbert series of the form $P(z)/(1-z)^2$. For example
$$
 (1-z)H_E(z)=H_{E/uE}(z)-z H_{\ker u}(z).
$$
The two modules on the right are finitely generated over the one-variable polynomial ring. Repeating with $v$ gives the assertion since a finitely generated module over the field alone has a finite Hilbert series. The dimensions in grade $m$ are eventually affine in $m$, including their differences used for exact elementary divisors. This argument is independent of any certificate computed at finite lengths.

## Why the three residue slopes agree

The preceding Hilbert-series argument by itself gives eventual affine behavior on each residue. The following comparison is needed to get the smaller common denominator of the grid.

Compare the three states at $k=3q,3q+1,3q+2$ within one family. In $A$ or $B$ each contains a copy of the same chain subcomplex on $2q$ ordinary segments and their $2q+1$ vertices. Take the vertices from $v_l$ through $v_{l+2q}$ and the four ordinary cells of each intervening segment. In $A$ this omits the exceptional first segment when $l=1$. In $B$ it omits both end caps. In every case the number of omitted generators is bounded independently of $q$. For $C$, drop the extra full-label filling and retain a common subword of the three periodic color words. Their lengths differ by at most two, and shifting the start by at most two positions aligns the colors. Once again only boundedly many cells at the two ends are omitted. These comparisons concern large $q$, so the separate $C_0$ plays no role.

After any fixed extension the quotient by the common subcomplex still has a bounded number of generators. By the long exact sequence, the comparison on homology has kernel and cokernel generated by boundedly many elements as abelian groups. This also holds for relative homology, using the relative extension from the outset. To see the claim for the statistics of an inclusion, consider a commuting square with horizontal maps $f:A\to B$, $f':A'\to B'$ and vertical maps $\alpha:A\to A'$, $\beta:B\to B'$ whose kernels and cokernels have this bound. The map of images has kernel contained in $\ker\beta$ and cokernel a quotient of $\operatorname{coker}\alpha$. Apply the snake lemma to the two diagrams of short exact sequences
$$
 0\to\ker f\to A\to\operatorname{im}f\to0,\qquad
 0\to\operatorname{im}f\to B\to\operatorname{coker}f\to0 .
$$
Subgroups and quotients of abelian groups with a bounded number of generators still have a bounded number of generators, and extensions add the two bounds. Thus the comparisons on kernels and cokernels also have the asserted property.

For such a comparison $g:M_0\to M_1$, the free ranks differ by a bounded amount. For fixed $p,a$, the same is true of
$\log_p|M_i/p^a M_i|$. Indeed factor $g$ through its image and reduce the two short exact sequences modulo $p^a$. If the kernel and cokernel are each generated by at most $b$ elements, their reductions and the $p^a$-torsion of the cokernel each have order at most $p^{ab}$. These bound all error terms. The structure theorem for finitely generated abelian groups gives
$$
 \log_p|M_i/p^aM_i|
 =a\,\operatorname{rank} M_i+\sum_{e\ge1}\min(a,e)\,n_{p,e}(M_i),
$$
where $n_{p,e}$ counts the elementary divisors of order $p^e$. Taking first differences in $a$ counts divisors of exponent at least $a$, in addition to the free rank. A second difference therefore bounds the discrepancy of exact multiplicities. All these bounds are independent of $q$.

The eventual affine functions of $q$ for the three residues have bounded pairwise differences, so their slopes agree. In the two segment families the actual index $m$ is $2q$ or $2q+1$, and in the path family it is $q$ or $q-1$. These affine changes have the same leading coefficient within each family, as required. In particular, in every normalized degree the groups themselves eventually satisfy
$$
 M_{k+3}\cong M_k\oplus D
$$
for one fixed finitely generated abelian group $D$ for that family, normalized degree and statistic. The isomorphism here is abstract. Indeed the finite list of nonzero elementary-divisor multiplicities and the free rank all have eventually constant, necessarily nonnegative, three-step increments.

## Summing the transition paths

For a chosen statistic and rank or elementary-divisor multiplicity, put $w_W(t)=\sum_i b_i(W)t^{i-a(W)}$, with the normalized degree $i$ in the extended state. The potential $a$ of the manuscript is one on $A_k,B_k,D,G$ and zero on the others. In those states with $a=1$, ordinary old degree zero is already filled, adding edges creates no new degree-zero cells, and the relative extension has no degree-zero cells. Thus $w_W$ is a polynomial. A path with $j$ returns contributes the further factor $t^j$. The chosen multiplicities are additive under direct sums.

By the common-increment conclusion every series $W_A=\sum_k x^k w_{A_k}(t)$ and likewise $W_{B,\pm},W_{C,\pm}$ for original and reflected states has denominator dividing $L=(1-x)(1-x^3)$. Multiplication by $L$ takes the difference of two successive three-step increments. Let $s=(x+x^2)/L$, $J_+=J_3$, $J_-=J_6$. The no-return sum is
$$
 \begin{aligned}
 Z_{B,\pm}&=W_{B,\pm}+xs(W_{C,+}+W_{C,-}),\\
 Z_{G,\pm}&=w_{G^\pm}+xZ_{B,\pm}+xW_{C,\pm},\\
 D_\pm&=w_{J_\pm}+xw_{D^\pm}+x^2w_{E^\pm}+x^3 Z_{G,\pm},\\
 N_0&=w_{J_7}+x W_A+x^2s\,\frac{D_++D_-}{1-x-x^3}.
 \end{aligned}
$$
Indeed a stop along a family gives its $W$-series, the exits from the first two families sum to the indicated factors involving $s$, and the two $J$-states have one-step switches and three-step loops. Only actual family indices are used here. Thus $Q N_0$ is a polynomial for $Q=L^3(1-x-x^3)$. A return to the full label has first-return series $tR/Q$, independent of the final attachment. Consequently
$$
 \sum_{\ell\ge1,j\ge0}b_{\ell,j}x^\ell t^j
  =\frac{Q N_0-(Q-tR)w_{J_7}}{Q-tR}.
$$
This subtracts precisely the formal starting state, which for a general tail may have nonzero torsion. It concludes the proof.

## What computation is needed

No Smith or Gröbner calculation is necessary for the existence theorem or for the common denominator. The proof uses the explicit linear maps, Noetherianity and the elementary Hilbert-series argument. A Smith calculation on a single finite chain complex determines that one index. A finite initial list of Smith forms alone would not certify a uniform bound on the unseen indices.

For an effective bound, one possible algorithm uses polynomial modules. The presentations above provide finite matrices for the graded chain complexes and maps over $S$. Successive kernels, images and quotients can be obtained by module syzygies over $\mathbb Z[u,v]$. Given a resulting presentation $M=S^d/B$, the integer torsion is
$$
 \big((B\otimes_{\mathbb Z}\mathbb Q)\cap S^d\big)/B .
$$
A concrete saturation method is to compute a monic Gröbner basis of the rationalized submodule, retaining expressions in the original generators of $B$. Choose a positive integer $h$ divisible by all denominators in the basis and in those expressions. Division by the monic basis then takes place over $\mathbb Z[1/h][u,v]$. Any integer vector in the rationalized submodule has a representation there, so multiplication by some power of $h$ sends it into $B$. The reverse implication is immediate. Thus the intersection is $B:h^\infty$. The submodules $B:h^n$ can be computed successively by syzygies and stabilize by Noetherianity. Equality of two consecutive terms gives an exponent bound $h^n$. If the rationalized submodule is zero, take $h=1$ directly.

For each prime and exponent allowed by this bound, the modules $E_{p,a}$ can then be formed by images and kernels and their graded Hilbert series computed over the corresponding field. This is an optional exact algorithm. It requires genuine integer-module operations for the saturation and the integral kernels. Rational elimination by itself cannot certify the torsion. No such large symbolic calculation is being asserted here.
