# Further cutoff bounds

This note gives a separate refinement of the constant $1/2$ in the reviewed proof. It uses the same reductions and the same pencil lemma. No additional structure of the exterior homology is assumed. The first, short refinement gives the numerator bound
$$
  \boxed{\max\{16,\lfloor 6M/13\rfloor+15\}}.
$$
Masks in the A and B argument are allowed masks. In the C argument the subscripts of $S_i,D_{ij}$ are occupied rows. Put $s=\min\{d(I),1+d(J)\}$ separately for each matrix.

## 1. A fourth count in A and B

For all A and B residues,
$$
 4s\le M+1.
$$
Here are the additional counts, supplementing the three in the reviewed proof.

* In A0 separate the mask-5 rows from the others. The only degree-zero columns crossing are from masks 1 and 4 in old degree zero. The mask-5 vertex has no surviving vertex at mask 7. This gives $s\le N_1+N_4$ in addition to $N_5,N_7,N_6$.
* In B0 separate the old degree-zero rows from the old degree-one rows in the long lists. The only crossing constant columns use the old differential at mask 4. The list in old degree one at mask 2 is short. This gives $s\le N_4$ in addition to $N_2,N_3+N_6,N_0$.
* In A1, the two source and the two target mask sets are all disjoint. They give $N_0+N_4,N_5,N_2+N_6,N_7$.
* In A2 put aside all short columns with masks 0 or 4. The remaining short columns divide into masks $\{1,5\}$ and $\{2,6\}$, with no shared short row. There is a small counting point here. At each of masks 0 and 4 there is exactly one old homological position. Thus the extra columns cost at most $N_0+N_4$ even after accounting for the mixed relations. The dual bound gives $s\le1+N_0+N_4$, supplementing $N_5,N_6,N_7$.
* In B1 and B2 set aside the short columns at mask 0, which also has just one homological position. Separate the mask-2 columns from all the remaining short columns. The latter have masks 4 and possibly 5. There is no shared short row. Thus $s\le1+N_0$. The other three bounds use only masks 2 through 7.

This proof needs only the supports already verified in the main report.

## 2. An additional inequality for C

Let $D=|D_{ab}|$ and $N=N_7$, the number of matchings with no join. Define $P_a$ to count those matchings in $S_a$ obtainable from a matching in $D_{ab}$ by deleting its join at $b$. Define $P_b$ symmetrically. For these counts use the whole larger exterior, including rows that could be missing in a specific presentation.

**The three bounds by active rows.** In C1 separate $S_a$ from all the other long rows. The crossing columns are from $D_{ab}$, and their projections to the $S_a$ rows can hit only matchings counted in $P_a$. That projection bounds the generator number of the intersection by $P_a$. Interchanging $a,b$ gives the bound $P_b$. In C2 the two variable row counts themselves are bounded by $P_a,P_b$. In C3 the shared short rows at $S_a$ in the partition $\{D_{ac},S_a\}$ versus the rest must be hit from the other side by a $D_{ab}$ column. The other short classes on that side cannot hit $S_a$. This bounds the shared row count by $P_a$, with the same reasoning for $P_b$. Altogether
$$
 \min(P_a,P_b,D)\ge
 \begin{cases}s & k_0=1,2,\\ s-1 & k_0=3.\end{cases}
$$

**The graph inequality.** For a fixed internal matching $\tau$, take the available joins at $a$ and $b$ as the two sides of a bipartite graph. Allowed pairs are edges. The graph is complete bipartite with a partial matching deleted, since incompatibility means using the same exterior vertex. Its nonisolated part has at most two connected components. Indeed, if there were three, a vertex in one would miss neighbours in both of the other two. A graph on $v$ nonisolated vertices with at most two nonempty components has at least $v-2$ edges. Summing over the $N$ choices of $\tau$ gives
$$
 P_a+P_b\le D+2N.
$$
If parallel joins were permitted, the same argument would work by grouping them by endpoint. In three components a vertex in the first part of component one forces the second-part vertices in components two and three to have that same endpoint. Repeating the argument from component two forces all second-part vertices to have one endpoint, precluding three nonempty components.

**The resulting count.** The five proper classes other than $D_{ab}$ have total size at least $5s-1,5s,5s-2$, in the three residues. The last inequality and the active-row bounds show that $2D+2N\ge 3s,3s,3(s-1)$ respectively. Adding gives
$$
 13s\le 2M+2,\quad 2M,\quad 2M+7
$$
in the three cases.

## 3. Conversion

In A or B, failure of the computed affine threshold implies
$$
 8k\le 12s-12\le3M-9.
$$
In C, failure gives $k\le 3s-2,3s-1,3s-3$, respectively. Thus $13k\le6M-20,6M-13,6M-18$. In every family failure implies $13k\le6M-13$. Taking $K=\max(1,\lfloor6M/13\rfloor)$ proves the announced bound by the same summation and coefficient extractions.

The local graph inequality is saturated by the complete set of six joins from three rows to two exterior vertices, with no internal edge. In this example $M=13$ and all six proper classes have size two. This checks the limitation of that counting argument. It says nothing about the sharpness of the actual homology cutoff.

## Independent test

The command `python3 -B check_further.py` checked these additional counts in all 419,091 matrices from the original fixture set, using the state and matrix generator in `check_cut.py`. It also checked the cutoff conversion through $M=100,000$. Its saved output is `further.log`. The stronger, separate argument in `periodic.md` is unnecessary here.
