# Ranked representatives and common annihilators at every capacity

**[PROVED, internal review]** Let $M_d(G)$ be the simplicial complex of sets of edges of degree at most $d$ at every vertex. A loop contributes two and parallel copies are distinguished. Let $b_{i,d}$ be the least positive common annihilator of the integral torsion in degree $i$ at capacity $d$, for all finite graphs, and $b_i$ the analogous number over all $d\ge1$. Put $p=i+1$. The following bounds hold with absolute constants.
$$
 \begin{aligned}
 \log_2\log_2\max(2,b_{i,d})
   &=O\left(\frac{p^2}{d}+
        \frac{p^2\log(p+1)}{d^3}+p\log(p+1)\right),\\
 \log_2\log_2\max(2,b_i)
   &=O\bigl(p^2\log(p+1)\bigr).
 \end{aligned}                                                   \tag{1}
$$
In particular the fixed-capacity estimate is $O(p^2/d+p\log(p+1))$ for $d\ge\sqrt{\log(p+1)}$. We use natural logarithms unless a base is indicated. The proof supplies a finite family of tests for a common annihilator.

The [deterministic argument](annihilator-lex.md) now gives a
stronger annihilator bound by using a different map for each
initial segment. The simultaneous ranking lemma below remains
a separate result.

## 1. Ranked representatives

Use a bipartite incidence graph on $r\le8p/d$ rows and $N$ nonempty columns. Its rows may include isolated vertices. Allow distinct parallel copies, but count distinct neighbours throughout this section. Set
$$
          M=\left\lceil 10^7p\left(1+\frac{\log(p+1)}{d^2}\right)\right\rceil.
$$

**Lemma.** For $N\ge M$ one can rank the neighbouring columns strictly at every row so that the following holds for every set $B$ of at most $p$ columns. There is a set $Y$ of more than $r$ columns outside $B$ such that the highest-ranked neighbour in $Y$ of each row meeting $Y$ is chosen by at most $d$ rows.

It suffices to work with any $M$ of the columns and extend the rankings arbitrarily. We therefore take $N=M$ in the proof.

### A uniform allocation estimate

For a current set of columns write $D_a$ for the current number of neighbours of row $a$. Suppose every current column satisfies
$$
           \sum_{a\sim c}\frac1{D_a}\le d/100.                     \tag{2}
$$
For any subset $S$ of positive-degree rows, consider all assignments of those rows to adjacent columns, with at most $d$ assignments per column. There is at least one assignment, by Hall's theorem with $d$ slots per column. Indeed every row subset $T$ contributes total mass $|T|$ to its neighbourhood in (2).

For a uniformly random such assignment the probability that a specified column is full is at most
$$
                  x=(2\mathrm e/100)^d<1/2.
$$
Here assignments record the chosen column of each row, with no ordering among the occupants of a column.

Prove the probability bound by induction on $|S|$, starting with the empty set. Let $A(U)$ count assignments of a subset $U\subseteq S$. For every $a\in U$, a uniform assignment of $U\setminus\{a\}$ leaves at least $(1-x)D_a$ choices for $a$ on average, by induction on the smaller row set. Thus
$$
           A(U)\ge (D_a/2)A(U\setminus\{a\}).
$$
For a prescribed set $T$ of $d$ rows, the number assigning all of $T$ to $c$ is at most $A(S\setminus T)$. Dividing by $A(S)$ and using the previous inequality successively gives probability at most $\prod_{a\in T}2/D_a$. Consequently
$$
 \Pr(c\text{ full})
  \le\sum_{\substack{T\subseteq S\cap N(c)\\|T|=d}}
        \prod_{a\in T}\frac2{D_a}
  \le\frac1{d!}\left(2\sum_{a\sim c}\frac1{D_a}\right)^d
  \le (2\mathrm e/100)^d.
$$
This proves the estimate.

### A procedure for one forbidden set

Choose the row rankings independently and uniformly. Fix $B$ and discard its columns. Maintain a set of rows called holders. Each holds its first choice among the current columns, subject to at most $d$ holders per column. All other positive-degree rows are waiting. Start with no holders. Scheduling decisions use only the current column set and the sets of holders and waiting rows, with fixed tie breaking.

1. If any column violates (2), discard one such column and release all its holders. Repeat this step first whenever the current column set changes.
2. If all positive-degree rows hold a column, stop.
3. Otherwise choose one waiting row and let it request its first choice among the current columns. If that column is not full, the request succeeds and the row becomes a holder. If it is full, discard the column, release its $d$ holders and keep the requesting row waiting. Call this a collision. Return to step 1.

Rows losing their last neighbour drop out. A row retaining its holding still has its first choice after a deletion. Thus the terminal column set has the required property if its size exceeds $r$.

Each deletion in step 1 decreases
$$
              \sum_a H_{D_a},\qquad H_j=\sum_{h=1}^j1/h
$$
by more than $d/100$. Other deletions can only decrease the sum. Throughout the procedure the number of deletions in step 1 is therefore at most
$$
              F=\frac{100r(1+\log N)}d
                \le\frac{800p(1+\log N)}{d^2}.
$$

### What is revealed

At a successful request reveal only that it succeeded. In particular the column requested is kept hidden. At any deletion reveal the discarded column and the entire set of holders being released. Use no other information about the random rankings in the recorded history.

The following joint assertion holds given this history.

* The current holdings are uniform among all assignments of the holding rows to current neighbouring columns with capacity $d$.
* Given the holdings, the remaining row orders are independent and uniform on their remaining neighbour sets. For a waiting row this is its entire current neighbour set. For a holder omit its first choice from this set.

This is true at initialization. At a request the new first choice is uniform and independent of the holdings. Conditional on this choice its unused tail is still uniform. On success the product of the old uniform assignment and the new choice, restricted to admissible extensions, is exactly the uniform distribution on the enlarged assignments. In particular it is important that no extra information about the number of previous occupants is revealed.

On collision condition on the discarded column and its $d$ former holders. Every valid assignment of the other holders avoiding that column has exactly one extension with this outcome, by placing those $d$ holders there and having the requester choose that column. For a deletion in step 1 the same argument uses the revealed set of holders, possibly empty, and no requester. The choice of column in step 1 depends only on the current incidence graph. Previously held choices of released rows have now been deleted, so their uniform tails are the full orders on their remaining neighbours. Restricting any other unused order by deletion preserves its uniform distribution. These checks establish the joint assertion, including during a sequence of forced deletions.

In particular each request has conditional probability at most $x$ of collision, by (2) and the uniform allocation estimate.

### One set of rankings for all forbidden sets

Put $L=\lfloor N/4\rfloor$. We have
$$
        r+F\le L,\qquad N-p-F-L>r.
$$
For example $N\le2\cdot10^7(p+1)^2$ gives $1+\log N\le28\log(p+1)$, which suffices with our choice of $M$. Until and including the $L$-th collision there are at most
$$
       r+dF+(d+1)L\le3dL
$$
requests. Indeed the number of successes cannot exceed the current number of holders plus all releases. Each deletion releases at most $d$ holders.

Padding with noncollisions after termination, the probability of at least $L$ collisions is bounded by
$$
       \binom{3dL}{L}x^L
       \le(3\mathrm e d x)^L
       <2^{-L}.
$$
The last inequality follows first for $d=1$ and then by decrease of $d(2\mathrm e/100)^d$. To count $B$ put $y=N/p\ge10^7$. Weighting by $(p/N)^j$ in the binomial expansion gives
$$
 \sum_{j=0}^{p}\binom Nj
 \le y^p(1+1/y)^N\le(\mathrm e y)^p .
$$
Since $\log_2(\mathrm e y)<y/5$ for $y\ge10^7$ and $L\ge N/5$, the product with $2^{-L}$ is strictly less than one. Some choice of rankings works simultaneously for every $B$. This proves the lemma. The dependence on the ratio $N/p$ is important when $d$ is large.

## 2. Strict triangularity

Suppose $G$ has a set of independent outside vertices playing the role of columns and all their neighbours are rows as above. Other edges and loops may be present away from these columns. Use the rankings of §1 and break ties among parallel copies consistently at each row.

For every $Y$ with the conclusion of the lemma replace every edge from row $a$ into $Y$ by the preferred representative in that row among its neighbours in $Y$. Fix all other edges. This gives a simplicial map $f_Y$ on $M_d(G)$, since degrees cannot increase at rows and each column of $Y$ receives at most $d$ distinct edges. Since there are more than $r$ nonempty columns in $Y$, its image omits an entire column and factors through a graph with fewer edges.

Give each board edge integer weight equal to its rank at its row, with larger being better, and every other edge weight zero. Order the oriented size-$p$ generators by total weight, resolving ties arbitrarily. A simplicial map $f_{Y\#}$ fixes a generator, sends it to zero because of repetitions, or sends it up to sign to a generator of strictly larger weight. Thus $1-f_{Y\#}$ is triangular, with zero diagonal coefficient at any generator avoiding $Y$.

Take the product of these differences over all eligible $Y$ in any order. Every size-$p$ generator occupies at most $p$ columns, so §1 provides a $Y$ avoided by that generator. Hence the product is strictly triangular in size $p$. No commutativity is required. Some power of the product is zero on the whole chain group in that size, and therefore on the corresponding homology.

Expanding that power expresses the identity on homology as a signed sum of nonempty composites of the simplicial maps. Each such composite factors through a proper subgraph. Any integer annihilating torsion for all those subgraphs also annihilates it in $G$, since homomorphisms take torsion to torsion.

## 3. Preliminary reductions and counting

Use augmented chains graded by size, so that size $p$ computes homological degree $i=p-1$. The following standard reductions are included to specify the range of the tests. For $d\ge2(p+1)$ every set of at most $p+1$ edges is a face, so there is no torsion. Otherwise work by induction on the number of edges. Remove loops at $d=1$.

If there are more than $2p$ looped vertices at $d\ge2$, choose one loop at each. For a face of size at most $p$ the restriction to that face and the chosen loops is a cone, since some loop avoids the face. These restrictions are nested on subfaces. The augmented identity through size $p$ is chain nullhomotopic by filling $\sigma-h\partial\sigma$ in the assigned cone successively from the empty face.

Put $c=\lceil d/2\rceil$. Choose an inclusion-maximal family $A$ of non-loop edges of degree at most $c$ at each vertex. If $|A|>2pc/(d-c+1)$, the same coning argument applies. A face of size at most $p$ has at most $2p/(d-c+1)$ vertices of degree exceeding $d-c$. Some edge of $A$ therefore avoids all of them. At both its endpoints the degree of the face together with $A$ is at most $d$, making that edge a cone point. We may thus assume $|A|\le 2p$ and use as rows the vertices of degree $c$ in $A$. Their number satisfies
$$
                  r\le 2|A|/c\le4p/(d-c+1)\le8p/d .
$$
All non-loop edges entirely outside these rows belong to $A$. Set aside the outside vertices incident to $A$ or carrying a loop, at most $6p$ in all. The remaining nonisolated outside vertices are independent and have neighbours only among the rows. They are the columns of §2, so it is enough by edge induction to keep fewer than $M$ such columns.

Likewise keep at most $p$ extra parallel copies overall, retaining one distinguished edge for each endpoint pair. If there are more, use $p+1$ maps each sending a different extra copy to its distinguished representative and fixing everything else. They are simplicial and commute. The product of their differences from the identity is zero in size $p$, since every generator misses one of the moved edges. Expand the product and apply edge induction as in §2.

Label the slots for rows, set-aside vertices and columns, allowing unused slots. The possible pairs touching a row, loops included, number at most
$$
           r(r+6p+M)=O\bigl(p^2/d+p^2\log(p+1)/d^3\bigr).
$$
Outside these rows there are at most $6p$ loop slots and at most $2p$ non-loop edges, all among the set-aside vertices. The extra copies and these last edges can be encoded in $O(p\log(p+1))$ bits. Thus the number of graphs has base-two logarithm bounded by the first right hand side in (1). Each model has $O(p^2\log(p+1))$ edges.

Take the product of the torsion orders in the indicated degree in all these graphs. By induction this is a common annihilator. For $m$ graph edges the boundary from size $p+1$ has rank at most $m^p$, with column norm at most $\sqrt{p+1}$. Torsion of homology embeds into that of the boundary cokernel, whose order of torsion divides every nonzero minor of maximal rank by Smith normal form. Hadamard's bound therefore contributes only $O(p\log(p+1))$ more to the double logarithm of the product. This proves the fixed-capacity bound, and a product over at most $2p+1$ capacities proves the unrestricted one.


## 4. One explicit constant

With $L_0=\log_2(p+1)$ one can use
$$
 \log_2\log_2\max(2,b_i)\le 2^{28}p^2 L_0 .                     \tag{3}
$$
Indeed $M\le 21\,000\,000\,pL_0$ and $r\le8p$. For each capacity
fix $\lfloor8p/d\rfloor$ row slots, $6p$ set-aside slots and $M$
column slots. The number of possible pairs meeting a row, counted
without multiplicity, is at most $170\,000\,000\,p^2 L_0$.
In addition to these bits, allow $6p$ loop bits, $2p$ entries
with $36p^2+1$ choices for non-loop edges away from rows, and $p$
entries for additional parallel copies, including blanks. There
are fewer than $22\,000\,000\,pL_0$ slots in all. The choices per
extra copy are at most $2^{50}p^4$ since $L_0\le p$. The additional
bit count, including the capacity, is at most $80pL_0$, using
$36p^2+1\le(p+1)^6$.

Each graph has fewer than $2^{28}p^3$ edges. In §3 the rank
bound thus has base-two logarithm at most $31pL_0$. Each torsion
order has base-two logarithm at most $2^{31pL_0}L_0$. Taking the
product gives (3), since $\log_2 L_0\le L_0$ and
$170\,000\,000+80+31+1<2^{28}$. For moderate $p$ the earlier
[explicit cubic estimate](annihilator-upper.md) can be smaller.
The estimates bound the least positive integer. The finite product
itself is a common multiple.
