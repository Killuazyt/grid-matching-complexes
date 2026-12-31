# A linear degree condition for extracting a labeled bipartite block

**[PROVED, internal review]** All chains are augmented and graded by face size.
A board means a finite simple bipartite graph with possibly unequal
nonnegative integral capacities at its row and column vertices. Faces
are sets of edges of degree at most the respective capacities. Degree
at a row below refers to its number of neighboring columns of positive
capacity, irrespective of the capacities of the rows.

## Homology below the row bound

**Lemma 1.** Suppose the sum of the row capacities is greater than
$t\ge0$. If each row of positive capacity has degree at least $2t+1$,
the board has zero homology in size $t$ over the integers.

**Proof.** Induct on $t$, and for a fixed $t$ on the sum of row
capacities. In size zero a single edge suffices. In the inductive
step, if the sum is greater than $t+1$, reduce any positive row
capacity $h$ by one. The relative chains are the direct sum over
choices of $h$ edges at that row of the remaining board chains
shifted by $h$. On the other rows the capacities still sum to more
than $t-h$. The column capacities are reduced by one at the selected
columns. Hence each other row loses at most $h$ neighbors and still
has degree at least $2(t-h)+1$. The relative homology vanishes in
size $t$ by induction, automatically if $h>t$. The smaller sum of
row capacities gives the conclusion by the long exact sequence.

Suppose then that the sum is $t+1$. Fix a row of capacity $h>0$
and put $c=t+1-h$, the total other row capacity. Temporarily
remove the bound on this row. The resulting board chains are
acyclic. In fact, filter by the number of edges at other rows. For
any fixed matching there with at most $c$ edges, the remaining
choices at the distinguished row are a nonempty simplex in augmented
grading. At most $c$ neighboring columns can be full and
$2t+1>c$.

Filter these same acyclic chains instead by the number $i$ of
edges in the distinguished row. On the first page in bidegree
$(i,s)$ we have a direct sum, over the $i$-subsets of its edges,
of the size-$s$ homology of the other rows, with the indicated
column capacities reduced. Each other row has degree at least
$2t+1-i$. The page is zero at $s>c$, and for $i\le h$ it is zero
at $s<c$ by induction since
$$
2t+1-i\ge 2c-1 .
$$
For $c=0$ the second statement is vacuous. Higher differentials
have bidegrees $(-r,r-1)$ with $r\ge2$. At $(i,c)$ for
$0\le i\le h-1$ their outgoing targets are above the row bound.
Their incoming terms at $(i+r,c-r+1)$ vanish as well. If the
second index is nonnegative, use the outer induction, since
$c-r+1<t$ and
$$
 2t+1-i-r\ \ge\ 2(c-r+1)+1 ,
$$
the difference being $2h-i+r-4\ge0$. Thus the second page is
already zero there by acyclicity of the whole complex.

Restoring capacity $h$ truncates the filtration at $i=h$.
The second page at the indicated positions is unchanged, since
the first-page differential only moves one step. Every bidegree
of total size $t$ in the truncated complex is zero by the second
page, proving the lemma. All filtration arguments are finite.
$\square$

## Keeping the number of columns on one side small

Let $P,Q$ partition the columns. Label by row degrees. Fix a
target label $q$ of total size $j$.

**Lemma 2.** If each row active in $q$ has at least $2j-1$
neighbors of positive capacity in $P$, every cycle of label $q$
is an integral sum of cycles of this same label, each supported
on at most $j$ columns of $Q$. The supporting column set may
depend on the summand.

**Proof.** Truncate the row capacities to $q$. A cycle in this
label is a top cycle in the truncated board. For $j=0$ there
is nothing to prove. Take a largest number $a>0$ of $Q$ edges
in a term of a cycle. Fix a particular such set $K$ of $a$
edges. Its coefficient, writing $K$ first in the orientation,
is a top cycle of the $P$ board with the row capacities reduced
by the degrees of $K$. This follows by examining the component
of the differential with $Q$ set exactly $K$.

Extend that part of the cycle to a cycle using only $Q$-edges
from $K$. Starting with its prescribed component at $K$, work
in descending order on proper subsets $I\subsetneq K$. Once all
larger components have been set, the differential at $I$ is
a cycle on $P$ in size $j-|I|-1$, by the square-zero identity.
Its row bound is $q-\deg I$, of total size $j-|I|$. By Lemma 1
the cycle bounds on $P$. Add a filling at $I$ with the sign
that clears this component. All subsets of $K$ are legal and the
column sets of $P,Q$ are disjoint. This constructs the required
extension. Subtracting it leaves fewer maximal components. Repeat
to exhaust every $Q$-set. The residual cycles live on $P$.
$\square$

## Splitting a block

Take now uniform capacity $d\ge1$, and an integer $k\ge1$.
A sufficient condition for the entire conclusion of the splitting
lemma in [the logarithmic bound](annihilator-log.md) is
$$
 |N_P(a)|\ge 2k-1\quad\text{for every row }a,\qquad
 |N_Q(W)|\ge |W|+k\quad\text{for every nonempty row set }W.
$$
Indeed for $|q|=j\le k$ apply Lemma 2. Each resulting cycle is
disjoint in columns from a matching in $Q$ covering the full row
set, by Hall's theorem. Wedging the available matching edges
with the cycle gives the required cube maps. The projection by
partial row deletions and the direct summand argument remain
unchanged. In particular the condition involving a quadratic
number of reserved columns in the earlier splitting lemma can
be dropped when these two inequalities hold.

Both lemmas extend to bipartite multigraphs with degrees still
counting distinct neighboring columns of positive capacity. To
prove Lemma 1 keep a simple representative per pair and filter
by the number of extra edges in a face. For any fixed selection
of $i$ extra edges, reduce the row and column capacities by their
degrees. The simple board has row bound greater than $t-i$ and
each remaining positive row has at least $2t+1-i$ neighbors of
positive capacity. The simple version of Lemma 1 applies in
size $t-i$, proving the assertion by the filtration. Lemma 2
and the splitting now follow verbatim.
