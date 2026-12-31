# Second homology through matching number four

**[PROVED, computer-assisted]** For an ordinary matching
complex $M(G)$, write $\mu(G)$ for the maximum matching size.

**Theorem.** If $\mu(G)\le4$, the torsion subgroup of
$H_2(M(G);\mathbb Z)$ is an elementary abelian $3$-group, possibly
zero. For a bipartite graph with a vertex cover given by four vertices
on one side, $H_2$ is free abelian.

Together with [the small matching number classification](first-homotopy.md),
this sharpens the homotopy description when $\mu=4$. The only
Moore summands required are $P(3,2)$, in addition to spheres in
dimensions $1,2,3$. The complete graph $K_9$ has eight such
Moore summands.

Loops do not enter ordinary matchings. Replacing a parallel
edge by several copies adds suspensions of links one at a time,
as in [the first degree classification](first-homotopy.md).
Their $H_1$ torsion is zero or $\mathbb Z/3$, and is zero for
bipartite graphs. Hence it suffices to consider simple graphs.
For $\mu\le3$ the complex has dimension at most two, so we may
take $\mu=4$.

## 1. A reduction for the boundary of maximum matchings

The argument in this section works at any matching number $r$.
The torsion in $H_{r-2}$ is that of the cokernel of the boundary
on matchings of size $r$, since the next boundary has free image.
Transposing that matrix preserves its nonzero Smith entries.

Choose a set $S$ attaining the [Tutte–Berge formula](https://www.cs.mcgill.ca/~ytamit/files/proof-tutte-berge.pdf#page=1),
so that
$$
 r=|S|+\sum_{C\ \mathrm{component\ of}\ G-S}
                \left\lfloor |V(C)|/2\right\rfloor .
$$
In a maximum matching at most $|S|$ edges meet $S$, and the
internal edges of each $C$ meet the indicated bound. Equality
forces every vertex of $S$ to be matched to a different odd
component. Indeed each component matches internally up to its
bound, leaving just one available vertex if odd and none if even.

Suppose some even component exists, or a given maximum matching
uses an edge from $S$ to a nonsingleton odd component. In such a
component choose an internal matching edge and delete it. Its
endpoints are the only exposed vertices of that component. All
vertices of $S$ are still matched and elsewhere each component
has at most one exposed vertex. Therefore the shortened matching
has a unique extension of size $r$. This gives a row of the top
boundary supported on the given column with entry $\pm1$.

Eliminate all columns of this kind by their private rows. The
remaining columns do not change, because a private row is zero
on them. If there was an even component no columns remain.
Otherwise the remaining columns are exactly the maximum matchings
using only the following disjoint graph pieces.

* The bipartite graph between $S$ and the singleton components.
* The individual nonsingleton odd components of $G-S$.

When any remaining column exists, those pieces have matching
numbers summing to $r$ and the remaining matrix is their join
boundary in top degree, up to unused zero rows. This is because
all faces of these remaining matchings use only the listed pieces.
For the group one degree below the top of the join, the reduced
Künneth formula has exactly one factor in the degree below its
top, all others in top degree. The possible Tor terms involve
only top homology groups, which are free. Factors with no edges
are omitted by the augmented join convention. In particular if
all nonempty pieces have matching number at most three, the
first-degree result and freeness in degree zero prove the claim
for $r=4$.

Discard isolated vertices. For $r=4$ and order at least ten the only remaining possibility
needing proof is $|S|=4$, with all outside vertices singletons.
Indeed if $S$ is empty and there are only odd components, a
piece with matching number four would have to be the only
component with edges, and have nine vertices. We have already
discarded isolated vertices. If $1\le |S|\le3$ all pieces have
matching number at most three. For $|S|=4$ edges inside $S$
are immaterial to the top boundary, so this leaves exactly the
four-row bipartite case.

## 2. Four-row bipartite graphs

Call the vertices on the side of size four rows, and the opposite
vertices columns. We use the board whose available entries are the
edges. Isolated vertices may be discarded. With a leaf at either
end the leaf splitting from [the first degree proof](first-homotopy.md)
gives a wedge of suspended matching complexes of bipartite graphs,
so their first homology settles this case. Take all row and column
degrees at least two and at least four columns.

Deleting a row $v$ leaves a three-row board $K$. Here and below
we also use the board name for its matching complex. Each entry
of row $v$ at column $j$ attaches a cone on $K-j$, obtained by
deleting that column. No two of these cone vertices occur in the
same simplex. Consequently the relative degree-two homology is
a direct sum of first homology groups of the boards $K-j$,
all free by [the first-degree proof](first-torsion.md).
If $H_2(K)$ is generated by cycles using at most six columns
apiece and row $v$ has at least seven entries, every such cycle
lies in one cone base. It follows by exactness that $H_2$ of
the original matching complex is free.

We establish the requisite generation in two cases. A two-row
board $L$ is a bipartite graph with vertices $B_i,C_j$ and
edges precisely for unequal columns on opposite sides, subject
to the given entries. Its cycle group is generated integrally
by chordless cycles, by successively cutting chords. Such a cycle
has length at most six, since it omits at most one possible
neighbour on the opposite side at each vertex. A six-cycle
uses just three columns, as each opposite nonedge requires
equality of column labels. Thus every chordless cycle uses at
most four columns.

Write the third row of $K$ as $A$. Every two-cycle is a chain
$$
        z=\sum_{i\in A} A_i*u_i,\qquad
        \partial u_i=0,\qquad \sum_{i\in A}u_i=0,           \tag{1}
$$
where $i\in A$ means the entry is available, and $u_i$ is a
one-cycle in $L-i$. These equations follow by ordering row
$A$ first and separating the boundary terms containing $A_i$.

**A singleton column.** If $K$ has a column $j$ with just one
entry, take $A$ to contain that entry. Then $j$ does not occur
in $L$. Decompose each $u_i$ in $L-i$ into chordless cycles.
By (1), $z$ is a sum of cycles $(A_i-A_j)*w$ for chordless
cycles $w$ each using at most four columns, giving the result.

**A row with at least eight entries.** Use this row for $A$.
Choose a spanning forest of $L$ with the property that all
internal vertices of its paths lie in at most three fixed columns.
If there is an edge $B_p C_q$, take it and all edges of $L$
incident to either endpoint. This gives a tree including every
vertex except possibly $B_q,C_p$. If one or both of these
remaining vertices exist, add just one edge to the tree if
possible. When both are present also use $B_q C_p$. If neither
can reach the tree they form a separate component or are isolated.
This forest uses at most one extra internal column besides $p,q$.
If $L$ has no edge there is nothing to prove.

Work modulo the subgroup of two-cycles generated by cycles
on at most six columns, allowing congruences of two-chains.
For each chordless cycle $w$ in $u_i$ choose $j\in A$
outside the columns of $w$ and the three forest columns.
Then $A_i*w$ can be replaced by $A_j*w$ modulo this subgroup.
Expand $w$ in the integral fundamental-cycle basis of the forest.
Every basis cycle $f$ appearing uses only endpoint columns of a
nontree edge of $w$ and the forest columns. Its support thus has
at most five columns, and $j$ avoids it. For each basis cycle
fix an entry $A_{j(f)}$ outside its support. Replace $A_j*f$ by
$A_{j(f)}*f$. This is again valid since $f$ splits along chords
into cycles on at most four of its columns, so the difference
is a sum of cycles on at most six columns. Now the chosen
representative of each basis cycle is independent of $i$.
The total sum is zero by the last equation of (1). This proves
the generation assertion in both cases.

Choose a row $v$ of maximum degree. With at least thirteen
columns the sum of row degrees is at least twenty-six, so
$v$ has degree at least seven. After deleting it either a
singleton column occurs or the remaining three rows still have
at least twenty-six entries, giving a row of degree at least
eight. Hence this entire range is covered.

For $4$ through $12$ columns use the finite check of §4, also
skipping the two cases just proved when $v$ has degree at least
seven. This proves the assertion for four-row bipartite graphs.

## 3. Simple graphs on at most nine vertices

On eight vertices every three-edge matching has at most one
extension of size four, so each top column has a private unit
row. On nine vertices a leaf with neighbour $u$ also causes
no torsion. Indeed the leaf splitting gives suspended complexes
on graphs obtained by deleting $u$ and another neighbour of $u$.
The old leaf is now isolated and at most six nonisolated vertices
remain. Their first homology is free. Thus on nine vertices it
suffices to check simple graphs of minimum degree at least two.

Take every seven-vertex orbit representative from
[the first-degree verifier](../../experiments/verification/check_first_homotopy.py).
Extend it by an eighth vertex of minimum degree in the new
graph, with this minimum at least one. Extend again by a ninth
vertex of minimum degree at least two. Test all possible
neighbour sets satisfying these rules. This covers every
required graph up to isomorphism, with repetitions allowed.
Indeed delete a minimum-degree vertex twice in reverse order.
Removing a vertex lowers every remaining degree by at most one.
The generated counts at the three orders are $1044,28711,1631170$.

Use the transposed top matrix. Its generators are four-edge
matchings and its relations are three-edge matchings with all
their possible extensions. Give the graph edges $uv$, $u<v$,
the order by $v$ and then $u$. For an inserted edge the
coefficient is $(-1)^j$ with $j$ earlier edges in that particular
matching. The complete graph has $945$ generators and $1260$
possible relations. A subgraph selects the supported rows and
terms. Keeping an unused generator simply adds a free summand.

The [C++ check](../../experiments/verification/second_nine.cpp)
starts with relations ordered by increasing support size, breaking
ties by lexicographic order of the triples. It solves for any
generator with coefficient $\pm1$, substituting in all later
relations. A stored rule depends only on generators solved later
or still free. Recursive normalization by these rules terminates,
and each pending relation is revisited until no unit remains.
A zero remainder certifies torsion-freeness. If the nonzero
remainder has every coefficient divisible by three, divide its
relations by three and try unit reduction again. Success certifies
that each nonzero Smith entry of the undivided remainder was
exactly three. All terms are computed using signed 64-bit
products of numbers of magnitude at most $10^6$ with each
addition checked before storing.

If this method is inconclusive or a coefficient exceeds the
storage threshold, retry from scratch for up to six orders in
total, applying the vertex permutation with one-line image
$(8,3,0,6,7,1,4,5,2)$ each time. There are $7335$ positive
certificates of elementary three-torsion and $136$ undecided
cases, counting repetitions. The latter are sent to the
[full-face Smith computation](planar-torsion.md#a-calculation-on-all-faces).
All nonunit factors from the size-four boundary are three, with
multiplicities $5,6,7,8$ in $57,70,8,1$ cases respectively.
The single last case is $K_9$.

## 4. Reproduction and the finite board check

Use standard-library Python 3.9+ and a C++17 compiler with the
GCC or Clang population-count intrinsics. The following commands
start in the repository root.

~~~sh
make tmp/second/nine
python3 experiments/verification/check_second_small.py tmp/second/nine
~~~

The [Python driver](../../experiments/verification/check_second_small.py)
performs the coverage check of §3 and resolves every deferred
matrix over the integers. It then enumerates column multisets
of the four-row board. Each available column is a subset of
the four rows of size at least two. Order the rows by decreasing
degree and discard choices with minimum degree below two. For
ties retain the lexicographically least sorted list of column
bit masks under permutations preserving row degrees. Discard
the cases covered in §2 for the first row. Testing this condition
before taking the least representative is safe, since every
least representative is itself either tested or covered by §2.

A size-four matching is an ordered choice of one available
column per row, the four columns distinct. In the transposed
boundary the relation for a size-three matching sums over the
choices for its omitted row. All signs agree in that relation
by ordering the generators by rows. Thus the equations are
obtained by grouping all four-tuples by the omitted row and
the three retained entries. Empty equations can be ignored.
All these matrices reduce to zero by unit elimination, so the
nonzero Smith factors are all one. The counts by column number
are as follows.

| Columns | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Boards | 42 | 140 | 391 | 707 | 786 | 530 | 217 | 47 | 7 |

The total is $2867$ boards. The complete check on the review
machine, including the compiled nine-vertex run, took about
19 seconds with Python 3.12.14. This proves the theorem. $\square$
