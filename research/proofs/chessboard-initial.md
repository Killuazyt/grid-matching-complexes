# The full primary group at the first chessboard boundary

**[PROVED, internal review]** 31 December 2026. See [the full paper](../../paper/complete) for the extended theorem and scope.

Let $M_{m,n}$ be the matching complex of the complete bipartite graph with left side $[m]$ and right side $[n]$. Use augmented chains in matching size $t$, with homology in simplicial degree $t-1$. Put
$$
 x=m-t,\qquad y=n-t .
$$

**Theorem.** Let $p$ be an odd prime and $x,y\ge1$. Suppose
$$
                    x+y\le p+1,\qquad 0\le t<xy .
$$
Then $\widetilde H_{t-1}(M_{m,n};\mathbb F_p)=0$ unless
$$
              x,y\ge2,\qquad x+y=p+1,\qquad t=xy-1.            \tag{1}
$$
In (1) set
$$
 \alpha=(2x-1,x^{y-1}),\qquad \beta=(2y-1,y^{x-1}).
$$
With the original action of $S_m\times S_n$,
$$
 \boxed{\quad
 \widetilde H_{t-1}(M_{m,n};\mathbb Z)[p^\infty]
   \ \cong\ \widetilde H_{t-1}(M_{m,n};\mathbb F_p)
   \ \cong\ D^\alpha\boxtimes D^\beta .\quad}                    \tag{2}
$$
In particular the primary group is elementary abelian and absolutely simple. The first map is induced by coefficient reduction.

[Karasuma, Theorem C and §4](https://doi.org/10.5281/zenodo.25632758) detects the simple in (2) by its lifted projective cover, with length one. In his notation $(a,b)=(x,y)$ after transposing the board if necessary, $(m,n)=(ab+a-1,ab+b-1)$ and the homology degree is $ab-2$. Question (6) of §7 asks for the full primary group for this family as well as for his ordinary matching-complex family. The exclusion of all other factors below answers its chessboard part. Section 4 also gives a two-word verification of the length-one calculation along the lines of Karasuma's Laplacian proof. It uses no decomposition numbers.

## 1. A homology bound for several positive rows

Consider rook placements in $P$ rows and $c$ columns with row capacities $u_1,\ldots,u_P$ and column capacities one. Write $k$ for the number of rooks.

**Lemma.** The augmented homology in size $k$ vanishes whenever
$$
                  k<\sum_i u_i,\qquad c-k\ge P.              \tag{3}
$$

**Proof.** Work with oriented rook sets and start at column zero. At row $i$, let $j$ be the first column strictly after the preceding pivot which is unoccupied by another row. Thus $j$ may already contain a rook in row $i$. If there is no such column, give $j$ the value $\infty$. Filter by increasing $j$. Deleting a rook can only decrease $j$ or keep it fixed. The earlier pivot choices have already been fixed and their row deletions are zero in the current quotient.

In the graded piece for a fixed finite $j$, take the span of placements either containing $(i,j)$ or having room in row $i$ with $j$ empty. These form a subcomplex. They contract by adjoining the pivot rook first, with value zero if already present. Indeed toggling it does not change $j$ or any earlier pivot. Other deletions that preserve the pivot choices are the same before and after the toggle. The usual cone identity follows with the matching signs. In the quotient, row $i$ is saturated and $j$ is empty. Deleting a rook of this row is now zero. Continue with row $i+1$.

A branch with no pivot at row $i$ has at most $i-1$ empty columns. The previous pivots are empty and every intervening column, as well as every column after the last pivot, is occupied. A branch passing all $P$ rows has all of them saturated. Neither alternative has a chain in size $k$ under (3). The successive finite filtrations and contractible subcomplexes prove the lemma. $\square$

Partition the left vertices into $P$ positive and $Q$ negative blocks, each of size less than $p$. Take the trivial character on every positive block and the sign on every negative one. Projection onto their product is exact by averaging.

**Corollary.** If $Q<x$ and $P\le y$, then this projection of chessboard homology in size $t$ is zero.

**Proof.** Compute in the character coinvariants, which agree with the projection. In an orbit only unused points in a single block can be permuted by a stabilizer, since the right points have individual labels. The admissible placements therefore leave at most one point unused in each negative block. Filter by the number of rooks in the negative blocks. With their incidence sets fixed, say of total size $s$, the remaining complex is that of the positive rows, with capacities the block sizes and with $n-s$ available columns, translated by $s$. Order the negative edges first and the other edges by their right endpoints. This gives the ordinary oriented boundary up to the translation sign. At size $t-s$ at least $x-Q>0$ unused points are in the positive rows, and $y\ge P$ available columns are unoccupied. The lemma applies to each graded piece. $\square$

## 2. Bounding the heights of the simple factors

Use the ordinary $p$-regular labelling, with $D^\rho$ the quotient of the column-polytabloid Specht module by the radical of the row-tabloid form. We may extend scalars to an algebraic closure when testing composition factors. We prove the vanishing theorem and the restriction on possible labels in (1) simultaneously by induction on $t$.

If $x=1$, all $m=t+1$ left vertices may be positive singletons, since $y>t$. The corollary applies. The transposed argument works for $y=1$. Also $t=0$ is immediate since the graph has an edge. Hence suppose $x,y\ge2$.

We claim that the left label $\rho$ of any simple factor has height at most $y$. First assume $y+1<p$. Alternate on a set of $y+1$ left vertices. If there are fewer than this many vertices there is nothing to prove. Filter by the number $i$ of edges incident with this set. A nonzero orbit has $i=y$ or $y+1$. For each fixed set of $i$ right endpoints the graded piece is the shifted ordinary chessboard complex on
$$
                  m-y-1,\ n-i\quad\text{in size }t-i .
$$
For $i=y+1$ the deficits stay $x,y$, with strictly smaller size. For $i=y$ they become $x-1,y$ and $t-y<(x-1)y$. Neither smaller board is exceptional. Negative sizes contribute nothing. Thus this alternation kills homology by induction. It would be nonzero on a label of height at least $y+1$, by taking a column polytabloid with these entries in its first column. Its image in $D^\rho$ is nonzero since its translates span. Exactness gives the claimed height bound.

There remains $y=p-1$, forcing $x=2$. Then $m\le2p-1$. If the height $h$ is at least $p$, take $p-1$ first-column entries as one negative block. With $m\le2p-2$ the remaining vertices may be positive singletons and the corollary rules this out. With $m=2p-1$ take any two of the remaining vertices as one positive block and the others as positive singletons. Again $P=p-1$, $Q=1$, and the corollary applies. Thus on the alternating subspace for the negative block each transposition of the remaining vertices acts by $-1$, since its positive projector has zero image. The polytabloid also changes sign under a transposition joining the negative block to a further entry of the same column. These permutations generate the full symmetric group, so its line affords the sign character.

This is impossible for a label of height $h\ge p$. Indeed fill by columns. The polytabloid is an eigenvector for $X_j=\sum_{i<j}(i\ j)$ with eigenvalue the content of the box of $j$. To see this, the earlier boxes in its own column contribute $-1$ each, and the transpositions with any one earlier column contribute $1$ in sum. For the latter identity alternate on that whole earlier column together with $j$. Two of these entries share a row in each tabloid in the expansion. Grouping by the entry exchanged with $j$ and cancelling the column factorial over the integers proves the identity, which then holds after reduction. There is a second column, as a single column of this height is not $p$-regular. Its first entry gives $X_{h+1}$ eigenvalue $1$, whereas on sign it acts by $-h$. No $p\le h\le2p-2$ has this property.

This also proves the left height bound at the endpoint. Interchanging the two sides gives right height at most $x$.

## 3. The only labels left by the bound

We recall a signed-character test used in the ordinary matching problem. In a $p$-regular diagram, take a prefix of whole columns, itself $p$-regular, of heights below $p$, and make each such column negative. Partition the remaining columns into consecutive groups. Translate each group to the left and suppose its height plus width is at most $p$. Use the rows of each translated group as separate positive blocks. This signed projection is nonzero on the simple module.

Indeed start with a column polytabloid and apply the row sum for each translated group. Pair with a polytabloid differing only in the prefix. The pairing factors over the pieces, since column permutations stay inside each piece and tabloid equality can be tested on their disjoint label sets. Choose a nonzero prefix pairing by $p$-regularity. On a translated group $U$ the remaining pairing is $\langle a_U e_U,e_U\rangle$, the hook product by the Young symmetrizer identity. Explicitly, write $a$ for the row sum and $b$ for the alternating column sum. In the group ring the pairing is the identity coefficient in $ababa$ divided by the row-group order. Use $(ba)^2=H_U ba$ and take the identity coefficient of $aba$. This gives $H_U$ over the integers. Its hooks are less than $p$, so each factor survives reduction.

If the left diagram has fewer than $x$ columns, take them all negative. The corollary excludes this. Otherwise take its first $x-1$ columns negative. Their prefix is $p$-regular since its height is at most $y<p$. Write $A$ for the height of column $x$. Starting there, greedily take groups of $p-a$ columns, with $a$ the current starting height, taking all remaining columns if fewer are left. The total number $P$ of positive blocks is the sum of these starting heights. We must have $P\ge y+1$.

The first $x$ columns have at least $xA$ boxes. Between successive starts there are at least $p-A$ further columns, counting the new start but excluding the previous one, each of height at least that of the new start. Consequently
$$
 \begin{aligned}
 xy+x-1\ &\ge m\ge xA+(p-A)(y+1-A)\\
 &=xy+x-1+(y-A)^2+(p+1-x-y)(y+1-A).
 \end{aligned}                                                   \tag{4}
$$
Equality throughout forces $t=xy-1$, $x+y=p+1$, $A=y$ and $P=y+1$. There is one further start, of height one. Exactly $p-y=x-1$ columns of height one follow the first $x$ columns, with no additional columns. Thus $\rho=\alpha$. The transpose argument forces the right label $\beta$. This finishes the induction. Every factor in (1) has the same label pair, and outside (1) the homology is zero.

At this point one can apply Karasuma's Theorem C. The lifted projective-cover functor is exact and yields a two-term complex with sole homology $\mathbb Z/p$ in the stated degree. After reduction its homology there has dimension one, so the only possible factor occurs once. The nonzero integral torsion then maps onto that simple group by reduction. The next section verifies these conclusions directly.

## 4. Length one and the exponent

Write $R=\mathbb Z_{(p)}$. Use the commuting Jucys–Murphy elements of each symmetric group. In characteristic zero their simultaneous eigenvectors in ordinary Specht modules are indexed by standard tableaux, with eigenvalues the ordered contents. Group the distinct integral eigenvalues of each element by residue modulo $p$ and use Chinese-remainder projections over $R$. The linear factors from different groups have differences of roots that are units. The annihilating polynomial over the rationals still annihilates the free chain lattice. Thus the projections are defined over $R$, commute with the boundary and are self-adjoint in the usual simplex basis. Their products give orthogonal free summands indexed by pairs of residue words, each with perfect restricted pairing. Reduction gives the simultaneous generalized eigenspaces. Such projections are exact on subquotients, since all the module maps in question commute with the elements defining the projections.

Use the words of the column readings of $\alpha,\beta$. Their joint projection is nonzero on $D^\alpha\boxtimes D^\beta$ by the column-content argument above. The word on the left has just two ordinary tableaux, one each on
$$
        \alpha,\qquad \alpha_{\rm low}=((x-1)^{y+1},1^y).
$$
For clarity, in column $j$ at row $i$ the requested residue is $j-i$. A new box in a row of current length $c$ with $s$ rows above it gives $c-s$, and only the first row of each length is available. The first $x-1$ columns are forced. In column $x$ at the first box the choices are rows $1$ and $y+1$. Continuing down the chosen run is forced, giving $(x^y)$ or $((x-1)^y,1^y)$. In fact the unused alternatives within a column are the heads of the other runs and the first empty row, and the empty-row congruence $j-i=-y\bmod p$ in the original rectangle occurs only at $(x,1)$. After the lower choice, at step $i>1$ the first row has residue $x-1$ and the newly extended block has head residue $1-y$, when present. Neither equals $x-i$ modulo $p$.

The last $x-1$ letters are $x,x+1,\ldots,2x-2$ modulo $p$. From the rectangle these all extend row one. From the other shape they extend row $y+1$ from length one to $x-1$ and then start row $2y+1$. Indeed the competing old heads have residue $x-1$, and the empty row has residue $-2y\equiv2x-2$. This includes $x=2$, when the final step only starts a row. Interchanging $x,y$ gives exactly $\beta,\beta_{\rm low}$ on the right.

For oriented matchings of size $k$ the ordinary multiplicity of shape pair $\gamma,\zeta$ is the number of $\nu\vdash k$ with $\gamma/\nu$ and $\zeta/\nu'$ horizontal strips. This follows by induction from the diagonal $S_k$ with sign on paired labels and trivial actions on the two unused sets, followed by Pieri's rule. If $\gamma=\alpha_{\rm low}$, its height $2y+1$ forces $\nu'_1\ge2y$, impossible for a right shape of width at most $2y-1$. The other lower shape is excluded in the same way. For $\alpha,\beta$ the diagram $\nu$ fits the $y$ by $x$ rectangle. The horizontal-strip conditions force all boxes except possibly the bottom right one. Thus the projected chain complex has one free row in each size $xy-1,xy$ and vanishes elsewhere.

The chessboard Laplacian in this basis is the sum of the two transposition sums plus
$$
                    \tfrac12\big(m+n-(m-n)^2\big)I .
$$
This is the Friedman–Hanlon identity used in Karasuma's proof. Directly, swapping two used endpoints on each side gives cancelling oriented pairs. Swaps of a used and unused endpoint give the off-diagonal terms of the Laplacian. Its diagonal on a $k$-matching is $(m-k)(n-k)+k$, whereas the two transposition sums have diagonal $\binom{m-k}2+\binom{n-k}2$. Their difference is the displayed scalar. On the ordinary shape pair the transposition sums act by the respective sums of contents. The two rectangles contribute opposite sums, and the remaining boxes contribute
$$
         \tfrac12\big((x-1)(3x-2)+(y-1)(3y-2)\big).
$$
Adding the scalar above gives $(x+y-1)^2=p^2$.

On the projected rank-one terms the differential and its adjoint therefore have product $p^2$. Their valuations agree by perfection of the restricted pairings. Each has valuation one. The size-$t$ homology of the projected complex is $R/p$, and after reduction it has dimension one. All possible simple factors of mod-$p$ homology have the same label and each contributes at least one dimension to this projection. Thus the homology is absolutely simple. Its subgroup obtained by reducing the integral $p$-primary torsion is nonzero by the projected calculation, so is the whole group. Finally every further nonzero quotient $p^iT/p^{i+1}T$ of the primary group $T$ is a quotient of the same simple and would add at least one to the length of the projected homology. The length is one, proving (2). $\square$
