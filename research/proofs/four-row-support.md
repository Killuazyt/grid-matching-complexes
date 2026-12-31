# Four rows, exact support and connectivity of every link

**[PROVED, computer-assisted]** Let $X_n$ be the matching
complex of $P_4\square P_n$ for $n\ge1$, and put

$$
l_n=\left\lfloor\frac{4n+1}{3}\right\rfloor
=\left\lceil\frac{4n-1}{3}\right\rceil,\qquad
u_n=\lfloor3n/2\rfloor .
$$

**Theorem.** The nonzero reduced homology groups of $X_n$ over any
field, and also over $\mathbb Z$, occur exactly in dimensions
$l_n-1,\ldots,u_n-1$. Each group in this range has an integral
free summand. The group in the highest dimension is free abelian.
Moreover every face $F$, including the empty face, satisfies

$$
\operatorname{conn}\bigl(\operatorname{lk}_{X_n} F\bigr)
\ \ge\ l_n-|F|-2 .
\tag{1}
$$

Consequently $\operatorname{conn}(X_n)=l_n-2$. The homotopical depth
and the shifted connectivity degree of $X_n$ both equal
$l_n-1=\lceil(4n-4)/3\rceil$. The former is the largest dimension of a
homotopy Cohen–Macaulay skeleton, the latter is connectivity plus one,
as in [Jonsson's thesis, §§3.4.2 and 3.6.1](https://kth.diva-portal.org/smash/get/diva2%3A7886/FULLTEXT01). This gives the four-row
case of [Jonsson's Conjecture 2.6, p. 4](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf#page=4).
Jonsson's Corollary 2.5 already covers $3\mid n$ and Lemma 2.3 supplies
bottom nonvanishing for $n\equiv0,1\pmod3$. We give explicit witnesses
for nonvanishing throughout the interval.

The proof uses a finite check on forests consisting of one column with
possible leaves. It does not require computing the homology of a long
strip. It leaves open the possibility of torsion below the highest degree
and does not establish a wedge decomposition in all lengths.

## 1. Conventions and two ways of cutting an edge

Grade matching chains by size $k$, so the homology group is
$\widetilde H_{k-1}$. An edgeless graph has matching complex
$\{\varnothing\}$ with one class in size zero. Use the connectivity
index $\eta(K)=2+\operatorname{conn}(K)$, with $\eta=0$ for the empty
realization, $\eta=1$ for a nonempty disconnected space and
$\eta=\infty$ for a contractible space. For disjoint graphs their
matching complexes join. Sizes of homology classes add over a field by
the tensor product of augmented chains. The join satisfies

$$
\eta(K*L)\ge\eta(K)+\eta(L).
$$

For nonempty complexes this is the usual join connectivity inequality.
It also follows from the connectedness of the join, simple connectivity
when at least one factor is connected, and the integral homology sequence
of the suspended smash product followed by Hurewicz. The complex
$\{\varnothing\}$ is the identity for the simplicial join.

At an endpoint, write R for retaining the vertex, D for deleting it and
P for retaining it with one new pendant edge to a fresh leaf. Consider
a seam edge $e=vw$, with $v$ on the left. Remove the edge and apply the
following local instructions to its two endpoints. A triple gives the
left instruction, the right instruction and a size shift.

| Rule | First branch | Second branch |
|---|---|---|
| 0 | $(\mathrm R,\mathrm R,0)$ | $(\mathrm D,\mathrm D,1)$ |
| 1 | $(\mathrm D,\mathrm P,0)$ | $(\mathrm P,\mathrm R,0)$ |

For either rule and any field, each nonzero homology size of the original
complex occurs in at least one branch after adding the indicated shift.
The connectivity index of the original complex is at least the minimum
of the two branch indices with those same shifts added. These statements
hold before cutting any of the other seam edges.

**Rule 0.** Split by the absence or presence of $e$. This attaches a
cone on the complex with both endpoints deleted to the complex with
$e$ absent. The homology sequence gives the size statement. For
connectivity, attaching a cone on a $(c-1)$-connected space to a
$c$-connected space preserves $c$-connectivity. In degrees zero and one
use path connectedness and van Kampen. For higher degrees use the homology
sequence and Hurewicz. For $c=-1$ the space being attached to is
already nonempty.

**Rule 1.** Denote the original complex by $X$. Let $A\subset X$ be the
matchings with no edge at $v$ other than possibly $e$. Here $e$ acts as
a new leaf at $w$, so $A$ is the first branch. Write $Y$ for the complex
without $e$. Then $X=A\cup Y$ and $A\cap Y$ is the matching complex
with $v$ deleted. The second branch is $Y$ with a cone attached along
$A\cap Y$, with the new leaf edge at $v$ as apex. It is a model for
the homotopy cofiber of $A\hookrightarrow X$. Indeed collapsing $A$
in $X$ identifies the intersection in $Y$ to a point, equivalently
collapsing the added cone in the second branch. If the intersection has
empty realization, both descriptions give $Y$ with a separate point.
Here $A$ is nonempty since it contains $e$. The homology sequence gives
the required size statement. If $A$ and the cofiber are $c$-connected,
so is $X$. For $c=0$ use path connectedness, for $c\ge1$ use
$\pi_1(X/A)=\pi_1(X)/\langle\!\langle\pi_1(A)\rangle\!\rangle$
and then homology and Hurewicz. The case $c=-1$ follows from $A$.

We need one variant of the connectivity statement when the right endpoint
has already been removed by a fixed matching in the suffix. In Rule 0
only the first branch is used. Rule 1 still works. The first branch
deletes $v$ and the extra pendant at the missing $w$ contributes nothing.
The second attaches a cone on that first branch to the current complex
by adding a leaf at $v$. Thus the preceding cofiber argument applies
whenever the first branch is nonempty. If it is empty, the minimum bound
is zero and is automatic.

## 2. The boundary states and their weights

A word $W$ of four letters R,D,P modifies the first column of the grid,
from top to bottom. Let $G_n(W)$ be the resulting graph. Write $M(G)$ for
the matching complex of a graph $G$. For a matching $F$ use $G-V(F)$
to delete every endpoint of an edge in $F$. This gives the graph for
the link of $F$. Isolated vertices have no effect on matching complexes.

We prove the following statements simultaneously over lengths for each
of the 81 words.

* **Upper bound.** For every field and every nonzero homology size $k$
  of $M(G_n(W))$, we have $2k-3n\le U(W)$.
* **Link bound.** For every matching $F$ of $G_n(W)$,

  $$
  4n-3\bigl(|F|+\eta(M(G_n(W)-V(F)))\bigr)\le V(W).
  \tag{2}
  $$

In the two matrices below the first two letters of the word index
the row and the last two letters index the column. Use the order
RR, RD, RP, DR, DD, DP, PR, PD, PP for both.

$$
U=\begin{pmatrix}
 0&-1& 0&-1&-2&-1& 0&-1& 1\\
-1&-2&-1&-2&-3&-2&-1&-2& 0\\
 0&-1& 1&-1&-1& 0& 1& 0& 1\\
-1&-2&-1&-2&-3&-2&-1&-1& 0\\
-2&-3&-1&-3&-3&-2&-1&-2&-1\\
-1&-1& 0&-2&-2&-1& 0&-1& 0\\
 0&-1& 1&-1&-1& 0& 1& 0& 1\\
-1&-2& 0&-2&-2&-1& 0&-1& 0\\
 1& 0& 1& 0&-1& 0& 1& 0& 2
\end{pmatrix}
$$

$$
V=\begin{pmatrix}
1&2&0&2&3&1&1&2&0\\
2&4&1&4&4&3&1&2&1\\
1&2&0&1&2&1&1&1&0\\
2&3&2&4&5&3&2&2&2\\
3&5&3&4&5&3&2&3&2\\
2&2&0&2&3&2&1&2&0\\
0&2&0&1&3&0&0&0&0\\
1&3&0&3&3&1&1&2&0\\
0&2&0&1&2&0&0&0&-1
\end{pmatrix}.
$$

## 3. The finite certificate

Every local graph needed is a forest on a subset of the four first-column
vertices with the surviving vertical edges and zero, one or two leaves at
each vertex. Its set $S$ of nonzero homology sizes and its connectivity
index are computed as follows.

An edgeless graph has $S=\{0\}$. Otherwise choose a leaf edge $ab$ with
$a$ the leaf and $b$ its neighbour. For each other edge $bc$ at $b$,
delete $b,c$, compute $S$ recursively, and add one to each resulting
size. Take the union over all choices of $bc$. The connectivity index
is the least member of $S$, with value $\infty$ for the empty union.

This is the simplicial-vertex lemma applied to a leaf edge in the
line graph. See [Engström, Lemma 2.5](https://arxiv.org/pdf/math/0512420#page=2).
To see it directly, the subcomplex permitting only $ab$ at $b$ is a cone.
Collapsing that cone leaves a wedge of suspensions of the complexes
obtained by deleting $b,c$, one for each $bc$. A summand for an
edgeless remaining graph gives $S^0$. This proves the assertions by
induction, with a contractible complex if the final union is empty.

For length one, check $2q-3\le U(W)$ on every resulting size $q$.
For the link bound, enumerate all matchings of the column including
the original pendant edges. For a matching of size $f$ delete its
endpoints and check $4-3(q+f)\le V(W)$ on every resulting size $q$.

For $n\ge2$ first consider the link bound. Split $F$ into its edges
entirely inside the first column including its leaves, its seam edges
going to column two, and the remaining matching $F'$ in the suffix.
Let $f=|F|-|F'|$. Enumerate the first two parts as a matching in the
column with four possible seam edges to distinct new vertices. Delete
their endpoints. In the suffix this replaces the corresponding letters
by D for the fixed seam edges. Only rows whose first vertex is still
available need to be processed.

Choose one remaining row and one of the two rules of §1. Check both
branches, choosing the next row and rule independently in each branch.
At termination the remaining graph is a disjoint union of the local
forest and a suffix of length $n-1$ with first word $Z$, with the
endpoints of $F'$ removed. Every D in $Z$ from a Rule 0 second branch
requires that its endpoint was available. If that endpoint was occupied
by $F'$, this branch is absent as in §1. The certificate checks both
branches regardless, so it covers every actual case. The P instruction
at an occupied endpoint introduces only an isolated vertex in the
remaining graph. Thus $F'$ is a matching in the modified suffix for
each branch used. Let $h$ be the total shift along this branch.
For each local size $q$ require

$$
4-3(q+h+f)+V(Z)\le V(W).
\tag{3}
$$

Indeed the index for the joined factors is at least $q$ plus the suffix
index when $q$ is the least size. The branch contributes the additional
shift $h$. Adding $|F|=f+|F'|$ and using (2) for the suffix gives (2)
for the whole graph by (3). A contractible local complex imposes no
condition.

For the upper bound use $F=\varnothing$ and the same search with
the terminal requirement

$$
2(q+h)-3+U(Z)\le U(W).
\tag{4}
$$

This follows by adding the upper bound for the suffix and using the
size rule of §1. The searches for (3) and (4) may use different trees.

The [standard-library verifier](../../experiments/verification/check_four_row_support.py)
checks existence of a tree by the following finite recursion. At a leaf
test all local sizes by (3) or (4). At an internal node take the logical
OR over choices of the next row and rule of the logical AND of the two
children. There are at most four levels of decisions. The verifier
confirms all 81 upper steps, all 464 one-column link cases and all 1,744
link steps, with the empty matching included. It also checks the ordinary
one-column cases. An [independent check](../reviews/four_checker.py)
parses the displayed matrices, computes the full simplicial chains of
all 256 local forests, and minimizes the worst terminal weight.

~~~sh
python3 experiments/verification/check_four_row_support.py
~~~

This proves the two bounds by induction. The word RRRR has $U=0$ and
$V=1$, giving the upper endpoint $u_n$ and the link assertion (1).

## 4. Three classes that survive boundary extensions

For each of three blocks we exhibit a cycle on the original block and an
integral cocycle on a larger block with pendant edges. Their pairing is
a unit. Write $L_i,M_i,N_i$ for the three vertical edges of column $i$
from top to bottom. Write $A_i,B_i,C_i,D_i$ for the four horizontal
edges from column $i$ to $i+1$, also from top to bottom. For orientations
place all vertical edges first, in column order and then top to bottom,
followed by horizontal edges in the same order and finally pendant edges.
The join of oriented chains concatenates lists of edges.

**One column.** Attach right pendants at the two middle vertices.
The cycle $M_1-L_1$ pairs with the cochain of $M_1$. This edge alone is
a maximal matching in the extended block.

**Two columns.** Attach right pendants at all four vertices.
Number the following eight edges from 0 through 7 in the order displayed,

$$
L_1,\ M_1,\ N_1,\ L_2,\ M_2,\ N_2,\ A_1,\ D_1 .
$$

Write a triple of digits for the corresponding oriented matching.
Use the size-three cycle

$$
025+156+135+246+147+037
-256-035-024-146-047-137 .
$$

Every boundary term cancels. The matching $135$ occupies the second
column completely and leaves only the two outer vertices of column one
unused among grid vertices. It is maximal in the extended block, so its
cochain is a cocycle and evaluates to $1$.

**Three columns.** Attach left pendants in the two outer rows and
right pendants in the two middle rows. Let $p$ be the oriented polygon
with consecutive vertices

$$
L_1,\ C_1,\ A_1,\ M_1,\ L_2,\ L_1 .
$$

Consecutive edges in this list are disjoint as grid edges. Take the
size-four cycle

$$
p*(M_3-L_3)*(D_2-D_1).
$$

The three factors have pairwise disjoint vertex sets in the grid. Use
the sum of the two matching cochains of

$$
(M_1,M_3,A_1,D_1),\qquad (M_2,M_3,A_1,D_1).
$$

Each matching has a unique one-edge extension in the enlarged graph,
and it is the same extension in both cases. The two incidences have
opposite signs. Only the first matching occurs in the given cycle,
with coefficient $-1$.

The [direct incidence check](../../experiments/verification/check_four_row_cycles.py)
verifies the three boundaries, coboundaries and pairings.

## 5. Joining witnesses and concluding the proof

Arrange any number $b\ge0$ of two-column blocks first, then one
one-column block and finally any number $a\ge0$ of three-column blocks.
This has length $n=2b+1+3a$ and the joined cycle has size $k=3b+1+4a$.
The ordinary block join embeds in $X_n$. In turn $X_n$ embeds in the
join of the enlarged blocks as follows.

* At a seam following a two-column block, send all four horizontal
  seam edges to the right pendants of that block.
* At every remaining seam send the two middle edges to the right
  pendants of the left block and the two outer edges to the left
  pendants of the right block.

Other edges keep their names. These maps preserve matchings, since
sending a seam edge to a pendant relaxes one endpoint condition and
uses a fresh leaf. The composite of the two inclusions is the join of
the local inclusions. On augmented chains, the join is the tensor product
in the size grading. Hence the tensor product of the three kinds of
cocycles, pulled back to $X_n$, evaluates by $\pm1$ on the joined
cycle. This gives an integral free summand and a nonzero class over
every field.

Given $l_n\le k\le u_n$ with $2k<3n$, take

$$
a=3n-2k-1,\qquad b=3k-4n+1 .
$$

Both are nonnegative integers and give the required length and size.
If $2k=3n$, use just $n/2$ two-column blocks with the same assignment
of seam edges. This proves nonvanishing in the entire interval.

The link bound on the empty face implies vanishing below the interval.
For integral vanishing above it, any nonzero finitely generated group
there would give a nonzero group over $\mathbb Q$ or some prime field.
Torsion at the highest size would give a group one size higher over a
prime field by the universal coefficient theorem. Thus the top group
is free abelian.

Finally put $d=l_n-1$. Every face of size less than $d+1$ extends by
another edge by (1), so the $d$-skeleton is pure. For a face of size
$f\le d+1$ its link in the $d$-skeleton is the $(d-f)$-skeleton of
the original link. It is $(d-f-1)$-connected by (1) and cellular
approximation, with the usual empty-face conventions. Thus the
$d$-skeleton is homotopy Cohen–Macaulay. The nonzero reduced homology
in degree $d$ rules out higher homotopical depth and higher connectivity.
This proves the stated equalities. $\square$
