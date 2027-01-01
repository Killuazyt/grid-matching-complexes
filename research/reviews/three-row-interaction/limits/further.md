# A separate refinement of the linear cutoff

This note is independent of the proposed $3M+16$ replacement. It assumes the affine lemma in the reviewed text, the three segment maps and the mixed-coefficient construction there. The exterior is fixed, the two attachments are nested, and $M$ counts all larger exterior matchings including the empty matching. I obtain the further numerator bound
$$
 \boxed{\max\{16,\lfloor 3M/2\rfloor+14\}}.
$$
The argument changes the chain models only for estimating the mixed homology lengths of terminal states. The original models still give the common-interior comparison across residues. No compatibility of these additional quotients with the column transition functor is needed.

## 1. Presentation bookkeeping

Let $R=\mathbb Z[u,v]$, with both variables in degree one. Consider a chain map $f:P\to Q$ among the inclusion, projection and connecting map, after any of the reductions below. Write $b$ for the number of degree-zero generators of a given presentation, and
$$
 c=\sum\text{relation degrees}-\sum\text{generator degrees}.
$$
For a presentation of $Y_i$ modulo incoming boundaries, use presentations of the two chain groups $P_i,Q_i$, incoming boundaries of generators of $P_{i+1},Q_{i+1}$, and the coefficient columns $(p^a x,-f(x)),(0,p^e y)$. As in the original argument these columns are imposed on generators. Their degrees cancel the generator degrees in $c$. Homogeneous lifts always exist. For a single coefficient group take $Q=0$.

For inclusion and projection use identical lifts on the common copies. If such a copy has a target incoming column from $y'=f(x')$, omit it using
$$
 (0,d_Q y')=p^a(d_Px',0)-(p^a d_Px',-f(d_Px')).
$$
This equality holds modulo the chain relations before imposing incoming boundaries. If the common copy has identical chain relations on generators $x_j,y_j$, a target relation $\sum h_j y_j$ is also redundant. Indeed its column is $p^a$ times the source relation minus $\sum h_j(p^a x_j,-y_j)$. These two omissions can be made together, by first omitting target boundaries and then omitting redundant target chain relations. For the connecting map the two sides have disjoint matching sets. Suspension changes the chosen chain degree by one, and does not affect any segment degree. Thus each kind of column still being counted contributes at most once per matching, subject to the lists below. For a bound on $b$ one may eliminate common degree-zero target generators by their identity pivots, which does not change $c$.

## 2. Quotients for A and B

Use $p=l+m$ in the state notation, separate from the prime in the preceding paragraph. Write $U$ for the allowed mask of a matching. In any of the two absolute extensions or their relative quotient, make the following choices in each old copy.

**Family A.** For $U=3,7$ take the acyclic pairs $a_i\mapsto v_i$, with $a_i=\mu-\sum_{j=i+1}^p\alpha_j$ and $0\le i\le p$. For $U=7$ take also $r_i\mapsto d r_i$ for $1\le i\le p$. The first list has pivots on $\mu$ and every $\alpha_i$. The second list has new pivots on $r_i$ and $\beta_i$. The quotient is free over the integers. On both the first list and the $r_i$, the left extension increases the index by one and the right extension preserves it. Their boundaries have the same property.

**Family B.** For $l\le i\le p$, use the following lists whenever the indicated condition holds.
$$
 \begin{array}{ll}
 a_i=\sum_{j=l}^i\alpha_j & (1\subseteq U),\\
 f_i=L_6+\sum_{j=l+1}^i(\beta_j-\gamma_j)&(6\subseteq U),\\
 h_i=r_L+\sum_{j=l+1}^i r_j &(U=7).
 \end{array}
$$
Take $v_i$ wherever a filling is selected. We have $d a_i=d f_i=v_i$, $d h_i=a_i-f_i$. When both fillings are present they form the two pairs $a_i\mapsto v_i$ and $h_i\mapsto a_i-f_i$. At $U=7$ add the pair $r_R\mapsto d r_R$ and, in residue one, also $r_1\mapsto d r_1$.

Successive differences in the first three lists give pivot sets $\{\alpha_l,\ldots,\alpha_p\}$, $\{L_6,\beta_{l+1},\ldots,\beta_p\}$ and $\{r_L,r_{l+1},\ldots,r_p\}$. The added pairs have the further pivots $r_R,R_3$, and in residue one $r_1,\beta_1$. In that residue the second and third lists skip the exceptional index one. All pivots are units and give a primitive sublattice. In the full quotient one has $\alpha_i=L_6=0$, $\beta_i=\gamma_i$ for $i>l$, $R_3=\gamma_{p+1}$, and in residue one $\beta_1=\gamma_1$.

The maps $u,v$ increase and preserve the indices of $a_i,f_i,h_i,v_i$, respectively. Also $u r_R$ is the new $r_R$, whereas $v r_R=r_{p+1}=h_{p+1}-h_p$ in the longer complex. In residue one $v r_1=r_1$ and $u r_1=r_2=h_2-h_1$ there. Both differences make sense at $m=0$. Their boundaries are preserved by the chain-map property. This proves stability of the entire selected subgroup, including all additional pivots.

In each family a larger mask retains every selected old subcomplex at a smaller mask. Exterior deletion therefore preserves the selected subcomplexes. Filtering by exterior size shows that they are acyclic, even over the finite coefficient rings. The maps of the pair and the connecting chain map preserve them. In the short exact sequence defining $Y$, passage to the two quotient inputs is surjective on the outside terms and its kernels there are acyclic. Thus the same holds in the middle. This justifies the replacements for all mixed homology lengths.

## 3. Explicit sequence presentations

In both families write $V=(v_l,\ldots,v_p)$ and $H=(\beta_i)_{i\in I}$. Use $V^*=(v_0,\ldots,v_p)$, $G=(\gamma_1,\ldots,\gamma_p,\nu)$ in $A$, and $T=(\gamma_{l+1},\ldots,\gamma_{p+1})$, $T^*=(\gamma_1,\ldots,\gamma_{p+1})$ in $B$. Concatenation in a table entry denotes a single ordered list. A bracketed first entry is included only under its stated condition.

| $U$ | $A$ degree zero | $A$ degree one | $B$ degree zero | $B$ degree one |
| --- | --- | --- | --- | --- |
| 0 | $V$ | — | $V$ | — |
| 1 | $V$ | — | — | — |
| 2 | $V^*$ | — | $V$ | $H$ |
| 3 | — | — | — | $H,R_3$ |
| 4 | $V$ | — | $V$ | $T$ |
| 5 | $V$ | $H$ | — | $T^*$ |
| 6 | $V^*$ | $G$ | — | $[\beta_l]_{\lambda\ne0},T$ |
| 7 | — | $[\beta_0]_{\lambda=2},G$ | — | $[\beta_0]_{\lambda=2},T^*$ |

There are no surviving cells of old degree two. In every nonempty list the left map increases the position by one and the right map preserves it. In $A$, $v\nu=\gamma_{p+1}$ supplies the previous last position. In the full mask $u\beta_0=\beta_1=\gamma_1$ in residue two. In $B$, mask three gives $vR_3=\beta_{p+1}-\alpha_{p+1}=\beta_{p+1}$. Mask six gives $u\beta_l=\beta_{l+1}=\gamma_{l+1}$ whenever the extra first cell occurs. At masks five and seven in residue one $u\gamma_1=\gamma_2-\alpha_1=\gamma_2$. At mask seven in residue two $u\beta_0=\beta_1=\gamma_1$. All remaining positions follow from the unchanged indexed formulas. Reflection permutes the masks.

A list of length $m+1$ gives a free $R$-module on one degree-zero generator. A list of length $m$ gives one free generator of degree one. A list of length $m+2$ gives two degree-zero generators with one relation $u z_0=v z_1$ in degree one. For the last assertion, identify the entries at degree $m$ with the monomials of degree $m+1$, in order of increasing $u$-exponent. The degree-zero generators map to $v,u$ and their relation module is generated by $(u,-v)$.

Ignoring dashes, in residue zero every list has length $m$ or $m+1$. There are no chain relations and at most one degree-one incoming boundary generator per matching at a fixed chain degree. In residues one and two every list has length $m+1$ or $m+2$. There are no degree-one incoming boundary generators, and there is at most one degree-one chain relation per matching at a fixed chain degree. Section 1 now gives $c\le M$ in every case. All mixed homology lengths in $A,B$ are affine from $m=M-1$, using the chain-length identity and the affine chain ranks in the table.

## 4. Path family

As in the reviewed text, first discard the acyclic no-join part. For each remaining proper mask the old complex is a forest. Project to the free abelian group on its components in degree zero, sending each vertex to its component and all edges to zero. This is an integral chain map and a homology isomorphism over every coefficient ring. It is natural under restrictions enlarging the mask, and under $u,v$. Filtering by exterior size and using the mixed short exact sequence again proves that the resulting extensions compute the same homology lengths.

At a nonempty proper mask order the components from left to right. An added period on either side contributes exactly one component. For one colour the occurrences are isolated. For two colours each run is cut off by the third colour, which occurs once per period. An end run may be extended but two old components cannot merge. Thus $u$ increases the position by one and $v$ preserves it whenever there are old components. The empty mask contributes zero.

Set $n=m$ for $k_0=1,2$ and $n=m+1$ for $k_0=3$, temporarily using $n$ only as a segment degree. For nonempty proper masks the lists have length $n$ or $n+1$. The masks of length $n+1$ are as follows.

| $k_0$ | first word | masks |
| --- | --- | --- |
| 1 | $4$ | $4,5,6$ |
| 2 | $12$ | $1,2,3,5,6$ |
| 3 | $241$ | $3$ |

For $k_0=3$ these lists initially apply at $n\ge1$. Extend to $n=0$ by using the free modules just described. The only additional entry per copy is the one at mask three, when this mask is allowed. The maps from singleton masks to masks five and six, when allowed, preserve the component index. The maps from masks two and one into mask three preserve and increase the index, respectively, and thus are multiplication by $v,u$ between the corresponding free modules. Equal masks use the identity. These formulas extend every required inclusion to degree zero. In particular the differential and the three chain maps extend there. Their identities hold because they hold in every positive degree and multiplication by $u$ is injective on the free targets. This auxiliary degree-zero chain model is unrelated to the isolated state $C_0$.

After omitting the redundant target incoming columns and eliminating common degree-zero target generators as in Section 1, each matching at a fixed chain degree supplies at most one degree-zero generator or one degree-one incoming boundary column. It cannot supply both, since there is only one degree-zero old homological position and a single free segment generator. There are no chain relations. The count gives $b+c\le M-1$, using the omission of at least the empty matching. Both numbers are nonnegative. The two affine starts imply affineness from
$$
 H=\max\{0,\lfloor(M-2)/2\rfloor\},
$$
since $\min(b,\max(0,c-1))\le H$. The mixed chain counts are still affine. Thus the conclusion also holds for the homology lengths.

## 5. Length conversion

Return to the original indices. For $A,B$ one needs $\lfloor 2k/3\rfloor\ge M-1$, and for $C$ the sufficient condition is $k\ge3H+1$. Both hold from
$$
 K=\max\{1,\lceil 3(M-1)/2\rceil\}.
$$
For $M=1$ the positive part of $C$ is already zero after quotienting. For even $M=2h\ge2$, $K=3h-1$ and $3H+1=3h-2$. For odd $M=2h+1\ge3$, $K=3h$ and $3H+1=3h-2$. The common increments therefore give family numerator degree at most $K+3$. The original summation and coefficient operations give at most $\max(16,K+15)=\max(16,\lfloor3M/2\rfloor+14)$. This is an upper bound only.

## Finite consistency checks

The independent script `check_states.py` tests both quotient constructions in all residues and masks. It checks the old differentials, the segment maps and their commutation, integral unit pivots, containment along mask inclusions and the extension action on the displayed quotient lists. It also checks ordered components in the three path residues. These finite checks supplement the general arguments above.

Run `python3 -B check_states.py` from this directory with assertions enabled. It uses only the Python standard library (`collections.Counter`) and was checked with Python 3.9.6. The run checks 2,880 chain images, 864 mask and quotient instances, and 450 nonempty proper path restrictions.
