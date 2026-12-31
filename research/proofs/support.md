# The exact interval of nonzero homology

**[PROVED, computer-assisted for nonvanishing]** The upper and lower vanishing bounds below use only a finite
table of one-, two- and three-column graphs and elementary homology. The
nonvanishing direction uses the [computer-assisted splitting](propagation.md).

For every $n\ge1$ and every field $K$, the support of the reduced homology
of $M_n$ is exactly

$$
n-1,\ n,\ \ldots,\ n-1+\lfloor n/10\rfloor.
$$

The same support holds over $\mathbb Z$. The highest integral homology
group in the interval is free. The proof of the vanishing bounds is
independent of the conjecture and of previous connectivity estimates.

## 1. A six-graph induction

Fix a field. For each strip graph $X$ of length $n$ write

$$
X_n(t)=\sum_k \dim_K\widetilde H_{k-1}(M(X);K)\ t^{k-n}.
$$

We use the same letter for the family and its polynomial. At this point
negative exponents are allowed. A matching of size $k$ has degree $k$ in
augmented chains. A forced edge contributes one unit of size. An edgeless
graph contributes one generator of size zero. Inequalities between polynomials
are coefficientwise.

Modify the **first** column only. Read a word from top to bottom. The
letters R, D, P mean retain a vertex, delete a vertex, or retain it and
attach one pendant edge to a fresh leaf. Row reflection gives the same
polynomial. The last column in the table is a potential used below.

| Family | Word | $n=1$ | $n=2$ | $n=3$ | $u$ |
|---|---|---:|---:|---:|---:|
| $A$ | RRR | 1 | 2 | 5 | 0 |
| $C$ | RPR | 2 | 2 | 5 | 2 |
| $D$ | RRP | 1 | 2 | 4 | 3 |
| $G$ | PRP | 0 | 0 | 1 | 6 |
| $H$ | RRD | 0 | 0 | 1 | -3 |
| $I$ | RDP | 0 | 1 | 2 | -2 |

All entries are constant polynomials. Here is a short way to check the
base table. In the conflict graph on the grid edges, choose a vertex of
minimum degree. Pair independent sets with no neighbor of it by toggling
it. In the other sets force the first present neighbor and recurse on
the graph with its closed neighborhood and all preceding neighbors removed.
Order the neighbors by decreasing degree and break ties by lexicographic
order of the endpoint pairs, using column-major vertex numbering and
assigning final indices to the leaves in row order. Every surviving face
has size $n$ in these cases. Their counts are the displayed entries. The
[acyclicity argument](../lemmas/morse-check.md) justifies the count.
The [small checker](../../experiments/verification/check_support.py)
also verifies the base table directly on integral chains.

For $n\ge4$ we claim

$$
\begin{aligned}
A_n &\le A_{n-1}+C_{n-2}+C_{n-3},\\
C_n &=2D_{n-1}+C_{n-3},\\
D_n &\le D_{n-1}+D_{n-2}+G_{n-3},\\
G_n &=2t H_{n-1}+G_{n-3},\\
H_n &\le H_{n-1}+I_{n-1},\\
I_n &=A_{n-2}+A_{n-3}+I_{n-3}.
\end{aligned}
$$

## 2. Rules for the proof

For an edge $e$, split by its absence or presence. The first part is a
subcomplex. In the quotient the presence of $e$ removes its endpoints
and shifts size by one. The homology sequence bounds each Betti number by
the sum of the two contributions. Repeating the split is valid on each
branch. Disjoint graph components give joins, hence tensor products in
the size grading.

If a vertex $v$ has a leaf edge $p$, the subcomplex allowing no other
edge at $v$ is a cone with apex $p$. The quotient splits as a direct sum
over the other edges $vw$ incident to $v$. Each forces that edge and leaves
the graph with $v,w$ removed. This gives an **equality**, called the leaf
rule below. Isolated graph vertices can always be ignored.

One further rule concerns requiring a vertex $v$ to be covered in the
graph $Y$. The quotient of matching chains by the chains of $Y-v$ computes
the homology of the matching complex of $Y$ with an extra leaf at $v$.
Indeed the extra edge cones off exactly $M(Y-v)$. The same chain argument
works if that complex consists only of the empty face. This quotient
implements the coverage condition, with no additional degree shift.

## 3. Check of the six recurrences

Let $a,b,c$ be the first column from top to bottom and $a',b',c'$ the
second. A single surviving first-column vertex attached horizontally
becomes a pendant of the next column. Throughout, moving from length $n$
to $n-s$ while forcing $h$ edges multiplies the normalized polynomial
by $t^{h-s}$.

**Ordinary strip $A$.** If $bb'$ is present, the two remaining vertices
of the first column give leaves at $a',c'$. Their only alternatives are
the two horizontal edges to column three, because $b'$ is gone. Applying
the leaf rule twice leaves a single middle vertex in column three, giving
$C_{n-3}$ with three forced edges in total. If $bb'$ is absent, split by
$aa'$ and $cc'$. With neither, the separate first column contributes
size one and gives $A_{n-1}$. Exactly one leaves an isolated edge component,
a cone in the matching complex. Both together leave $b'$ as a pendant
at the next middle vertex, giving $C_{n-2}$.

**Middle pendant $C$.** Its three alternatives are $ab,bc,bb'$.
The first two each give $D_{n-1}$. The last was just treated in $A$.

**Outer pendant $D$.** The edge $bc$ gives $D_{n-1}$ by reflection.
For the alternative $cc'$, split according to $aa'$. If absent, $a$ is
a leaf at $b$ whose only alternative is $bb'$. Only $a'$ remains in
column two, giving $D_{n-2}$. If present, $b$ is a leaf at $b'$, whose
only alternative goes horizontally into the third column. That column
then lacks its middle vertex and becomes two leaves on the next column.
This gives $G_{n-3}$ with three forced edges.

**Two outer pendants $G$.** Apply the leaf rule at $a$ and $c$.
Choosing two vertical alternatives is impossible. One vertical and one
horizontal give $H_{n-1}$ with two forced edges, in two ways. Both
horizontal leave $b$ attached to $b'$ and give $G_{n-3}$ as in $D$.

**Missing corner $H$.** Classify by whether $a'$ is covered by an edge
*entirely in the suffix* starting at column two. The uncovered part is
a subcomplex. There the edge $aa'$ acts as a leaf edge at $a$, so its
only alternative $ab$ gives $H_{n-1}$ (the suffix with $a'$ deleted).
In the relative part $aa'$ is forbidden, $a$ is a leaf at $b$, and
$bb'$ is the only alternative. This leaf reduction respects the relative
condition because toggling $ab$ does not affect internal coverage of $a'$.
After forcing $bb'$, the suffix lacks $b'$ and requires $a'$ covered.
By the coverage rule this gives $I_{n-1}$ by reflection.

**Missing middle with an outer pendant $I$.** The pendant at $c$ forces
$cc'$, leaving the suffix PRD. Its top pendant has two alternatives.
A vertical one gives $A_{n-2}$. A horizontal one leaves the next suffix
DPR, the reflection of RPD. Its middle pendant in turn gives either
$A_{n-3}$ or $I_{n-3}$. These operations are all leaf rules. This
completes the verification.

## 4. Weight bound

The initial table and the recurrences rule out all negative exponents.
For an exponent $j$ in a nonzero term of family $X$ we claim

$$
10j\le n+u_X .
$$

The table verifies this for $n\le3$. A term $t^eY_{n-s}$ requires just
$u_Y+10e-s\le u_X$. In order down the six rows the maxima on the
right sides are

$$
\begin{array}{c|l}
A&\max(-1,0,-1)=0\\
C&\max(2,-1)=2\\
D&\max(2,1,3)=3\\
G&\max(6,3)=6\\
H&\max(-4,-3)=-3\\
I&\max(-2,-3,-5)=-2 .
\end{array}
$$

This proves the induction. Taking $X=A$ gives the upper bound. By the
[ten-column splitting](propagation.md) every degree in the interval
contains a free summand of positive rank. These classes remain nonzero
over all fields. Outside that interval vanishing over $\mathbb Q$ and
every prime field implies integral vanishing by the universal coefficient
theorem and finite generation. A torsion element at the top would also
produce homology over some prime field one degree higher. Therefore the
top integral group is free. $\square$

The inequalities do not assert that all the attaching maps are null.
For example the $D$ inequality is strict at $n=7$.
