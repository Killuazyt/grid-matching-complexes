# A stronger cutoff

The numerator bound can be taken to be $3M+16$. This proof supplements the affine lemma and the mixed-coefficient presentation in the first subsection. It uses the original segment degree $m$, including the interpolated indices in families $A,B$.

## Quotients by acyclic subcomplexes

Write $U=\lambda(\sigma)$ for the allowed mask. In each exterior copy choose the following old subcomplex, taking zero where no generator is specified.

* In $A$, when $U=7$, take $v_i$ and $a_i=\mu-\sum_{j=i+1}^p\alpha_j$ for $0\le i\le p$.
* In $B$, use $l\le i\le p$. If $1\subseteq U$, take $a_i=\sum_{j=l}^i\alpha_j$. If $6\subseteq U$, take $f_i=L_6+\sum_{j=l+1}^i(\beta_j-\gamma_j)$. Include $v_i$ whenever either filling is used. When both are used, include $h_i=r_L+\sum_{j=l+1}^i r_j$.

Each filling has boundary $v_i$, and $d h_i=a_i-f_i$. For each $i$ the selected complex is therefore contractible. The chosen groups are direct summands of the old chain groups. In $A$ the fillings give a basis of the span of $\mu,\alpha_1,\ldots,\alpha_p$. In $B$ successive differences in the three lists give disjoint unit pivots on the $\alpha_i$, on $L_6,\beta_{l+1},\ldots,\beta_p$, and on $r_L,r_{l+1},\ldots,r_p$, respectively. The exceptional $\gamma_1$ of residue one is never used in the second list.

Exterior deletions enlarge the allowed mask, so these choices form subcomplexes in both absolute extensions and their relative quotient. Filter by exterior size. Each successive quotient is a direct sum of shifted contractible complexes, hence the selected subcomplexes are acyclic, also after coefficient reduction. The inclusion, projection and connecting chain map preserve the choices, since they use only identities on matching copies and exterior deletions. The same quotient operation preserves mixed homology by the short exact sequence defining $Y$. More explicitly, quotienting the two integral inputs gives free chains, and the corresponding subcomplex of $Y$ is acyclic by its own short exact sequence. Its quotient identifies with $Y$ on the two quotient inputs by exactness on the outside terms.

The left extension $u$ increases the index of each selected list by one and the right extension $v$ preserves it. This includes the empty sums in the formulas above. Every selected list in every copy is thus generated over $\mathbb Z[u,v]$ in segment degree zero. We can obtain the new chain presentations by adding these degree-zero relations to the original chain presentations and eliminating unit pivots. All degrees remain at most one. Incoming boundaries of generators in degrees zero and one still suffice.

## Counting in families A and B

For the inclusion and projection, eliminate the target generator on each common copy using the identity lift in $(p^as,-f(s))$. For the connecting map the matching sets on the two sides are disjoint. Each surviving matching contributes cells from a single old chain degree, allowing for the signed suspension. At $m=0$, the counts in old degrees $(0,1,2)$ for $U=7$ after taking the above quotient and before using incoming boundaries are

| Residue | $A$ | $B$ |
| --- | --- | --- |
| 0 | $(0,1,0)$ | $(0,2,1)$ |
| 1 | $(0,3,1)$ | $(0,4,2)$ |
| 2 | $(0,2,0)$ | $(0,3,1)$ |

In $B$ eliminate $R_3$ using $d r_R$. In residue one in both families also eliminate $\beta_1$ using $d r_1$. Use the boundaries on the surviving side. Exterior deletions go to smaller matchings, giving triangular pivots. For a proper mask the $A$ lists already have at most two cells per degree. In $B$, a two-bit mask has at most three old degree-one cells and loses a filling, while masks of size at most one have at most one old cell per degree. This gives $b\le 2M$ in both families.

## Counting in family C

Remove the acyclic subcomplex with no joining edge as in the original proof, leaving only proper masks. For $k_0=1$ each list has at most one cell in each old degree. For $k_0=2$ a restriction with two vertices contains the edge between them. Its incoming boundary eliminates one vertex, with the same triangularity as above. Thus $b\le M$ for these residues.

For $k_0=3$ the word is $(241)^{m+1}$. In each proper restriction, every permitted vertex type and every permitted edge type inside a block gives a free $\mathbb Z[u,v]$-module on one generator of degree zero. Each permitted edge from the last vertex of a block to the first of the next gives a free module on one generator of degree one. Indeed the two exponents count the additional blocks to its left and right. No other generators or chain relations occur.

Use the second bound of the affine lemma on the mixed presentation, retaining the coefficient relations. Their degrees cancel the generator degrees exactly. If a target generator $t'=f(s')$ is common to the two sides, its incoming boundary column is redundant, because
$$
 (0,d_T t')=p^a(d_Ss',0)-(p^a d_Ss',-f(d_Ss')).
$$
This also applies to projection. The connecting map has disjoint matching sets. Thus there is at most one remaining degree-one incoming boundary per matching, given by the edge between consecutive blocks. The difference between the sums of relation and generator degrees is at most $M$. For single coefficients the same argument takes the target to be zero.

## Returning to the strip length

The lengths of chains modulo incoming boundaries are affine from $m=2M$ in $A,B$ and from $m=M$ in $C$. The chain counts after taking quotients are still affine, since the ranks removed per matching are affine. The homology-length formula therefore gives the same starting points for homology. For $k\ge 3M+1$ one has $\lfloor 2k/3\rfloor\ge 2M$ and $\lfloor(k-1)/3\rfloor\ge M$. The common-interior comparison can be performed on the original complexes, since all quotients used here preserve homology. The common three-step increments imply degree at most $3M+4$ after multiplication by $(1-x)(1-x^3)$. The original summation adds at most twelve. The coefficient differences and polynomial divisions by $1+t$ preserve this bound. Hence $3M+16$ suffices.
