# Geometric witnesses on the three-row grid

## Results and scope

Let $G_n=P_3\square P_n$, and let $M_n$ denote its ordinary matching
complex, including the empty simplex. A marker is a maximal matching of
the full grid. Its cochain reads off the coefficient of that oriented
simplex. Fix excess $j\geq0$, so a marker has $n+j$ edges and
dimension $n+j-1$. Put

$$
\begin{aligned}
 C&=1-x^3, & L&=(1-x)C, &
 W&=\frac{2x^{13}(1+x)^2}{C},\\
 B&=2x^{10}+10x^{11}+30x^{12}+W, &
 D&=2x^{10}+4x^{11}+2x^{12}+W,\\
 A&=\frac{B+2x^6 D/L}{C}, &
 T&=\frac{1+(x+x^2)/L}{C}.
\end{aligned}
$$

The following statements use the finite data in the companion scripts.
Each script is independent of the rank series of the grid.

1. For $n\geq3$, an actual homotopy wedge summand of $M_n$ is
   $\bigvee_{j\geq0}\bigvee^{w_{n,j}}S^{n+j-1}$, where
   $w_{n,j}=[x^n]T A^j$. The fundamental cohomology pairings with the
   corresponding maximal simplices are unimodular in each degree.
2. The first three diagonals, at widths $10j,10j+1,10j+2$, have
   multiplicities $2^j,(5j+1)2^j,(\binom{5j+2}{2}+1)2^j$, respectively.
   These numbers attain the ranks in the introduction of the supplied
   paper. The lower bounds alone have a geometric proof here.
3. Let $m_{n,j}$ be the dimension of the span of all marker classes in
   reduced cohomology over a field. For each fixed $j$, over every field,
   $$
      w_{n,j}\sim m_{n,j}\sim
      \frac{2}{9}\left(\frac{16}{27}\right)^j
      \frac{n^{4j+2}}{(4j+2)!}.
   $$
   The same conclusion holds for the integral rank and for the maximum
   size of a triangular family of marked spheres of this degree. The total
   number of maximal matchings of this cardinality has the same formula
   with $16/27$ replaced by $36/27$. In particular the detected
   fraction is asymptotic to $(4/9)^j$. This is an optimality statement
   for the use of individual maximal simplex cochains.
4. At width twelve, the entire family of joins from three eight-cycles
   and four three-vertex paths has homology rank exactly 42. The two
   additional spheres in the displayed geometric bound use a central
   fourteen-cycle and its reflection.

## Topological argument

Give each chosen letter a sphere subcomplex and a marked top simplex.
An edge of a letter means a grid edge, equivalently a vertex in the
matching complex. Its support is the union of *all* edges of its cycles
and paths. The absence of a marked edge from a competing support
implies that no simplex on that support contains the marker.

A three-vertex path gives a zero-sphere, with either vertex available.
For an eight-cycle numbered from 0 use the eight triangles
$\{i,i+2,i+5\}$ modulo 8 and the four caps 024, 046, 135, 157.
This is a square antiprism with the two square faces triangulated, as
in the supplied witness. The allowed markers are the side triangles.
The three circular gaps are 2,3,3. For a fourteen-cycle the allowed
five-edge markers have gaps 2,3,3,3,3.

Here is a direct sphere proof for the longer cycle. The line graph of
a cycle is a cycle on the labels. Subdivide one of its edges $uv$
by replacing it with the path $u,a,b,c,v$. Given a simplicial sphere
$K$ in the old independence complex using $u$, suspend $K$ with
apices $a,b$ and then stellarly subdivide the simplicial edge
$au$ with new vertex $c$. This yields another sphere. The
subdivision eliminates the forbidden pair $au$. The new neighbors
of $c$ lie in $\{a,u\}\cup\operatorname{lk}_K(u)$, so neither
$b$ nor $v$ can occur with $c$. The other independence checks
follow from the suspension and the old sphere. Choose $u,v$ to be
the two unmarked labels inside a three-gap of the old marker. The old
facet joined with $b$ survives the subdivision and replaces that gap
by two three-gaps. Starting from the antiprism and repeating twice
gives the required four-sphere. Rotation gives any requested marked
five-set of this form. The intermediate eleven-cycle is only used
as an abstract conflict graph.

On vertex-disjoint grid factors the join of the selected spheres
embeds simplicially. Shifted dimension, meaning dimension plus one,
adds under joins. Each marker is a facet of the whole grid complex
exactly when the uncovered vertices are independent. The coefficient
of a marked top simplex in an oriented triangulated sphere is a unit.

Suppose a family of these spheres is ordered so that an earlier marker
is contained in no simplex of any later sphere. Delete the open marked
facets in that order. At each step the sphere of the current marker is
still present. On deleting its open facet, the punctured sphere is
contractible, for it is a deformation retract of the sphere minus one
interior point of that facet. Thus the inclusion of the boundary of
the deleted simplex in the remaining complex is nullhomotopic. Reverse
restoration splits off a wedge sphere for every deletion. All facets
have dimension at least two when $n\geq3$. The one-skeleton remains
connected because $G_n$ contains a four-edge matching and any pair
of incident grid edges together meets at most three of those edges.
This also verifies the unit triangular pairing argument over any field.

## The large letters

The authoritative table is the pair of literals LIBRARY and FAMILIES
in marker_certificate.py. Coordinates use rows a,b,c and columns
numbered from one. For example, Q4.147 places the shape Q with its first
column at 4 and marks its edges 1,4,7. The shape lists are in grid
vertex order. A cycle includes the closing edge and edge indexing starts
from 0. A lower-case shape reflects the listed shape in the middle row.
The C in a mark string represents the single index 12. Include each
listed row and its reflection in that order. The three groups of
finite rows are read consecutively.

The four repeated rows are indexed by $i=0,1,2,3$, and a positive
integer $q$. Each has a prefix, a middle part and a suffix. Use the
prefix unchanged, repeat the middle part $q$ times translated by
$0,3,\ldots,3(q-1)$ columns, and translate the suffix by $3q$.
This inserts one horizontal three-vertex path per row on each repetition.
Their starting columns in a,b,c order are respectively
$(3,4,4),(5,5,1),(4,5,5),(5,6,6)$. Thus the three paths are
staggered. The widths are $10+3q,11+3q,11+3q,12+3q$.
Use the following total order.

1. Take the first four finite rows and their reflections.
2. Insert family 3 in increasing $q$, each row with its reflection.
3. Take all remaining finite rows with their reflections.
4. Append families 0, 1 and 2 in that order, each internally sorted
   by increasing $q$ and then by reflection.

Only a finite part of this order is used at each width.

A letter of width $w$ marks $w+1$ edges. The left uncovered set
is a subset of the outside rows, and the right uncovered set is a
subset of the middle row. Call a letter special if its entire left
column is covered. The finite table has 2,10,30 letters of widths
10,11,12, of which 2,4,2 are special. Every repeated letter is special.
Consequently the total and special generating functions are $B,D$.

The key local exclusion for an earlier letter and a later one of
width $h$ is a marked edge of the former, absent from the latter's
support, with at least one endpoint in columns 1 through $h$.
This condition includes a marked crossing of the cut $h\mid h+1$.
Factors after the later letter cannot supply the absent edge.

### Why the finite check covers every repetition

Use one symbol per column, recording its vertical and outgoing
horizontal edges, with separate sets for support and marks. Also
record its free rows. In every repeated row a given grid row $r$
has a fixed prefix of length $s_r-1$, a periodic horizontal interval
of length $3q$ and a fixed translated suffix. Here $s_r$ is
the corresponding starting column above. In the common interval
of all three horizontal rows the symbols are three-periodic.

For $q\geq3$, columns 6,7,8 lie far enough into all three periodic
intervals to delete one period simultaneously. Explicitly, the first
five symbols are unaffected, and each subsequent symbol in the shorter
word is obtained from the old position three columns later. This holds
row by row because $s_r\leq6$ and $s_r+3(q-1)\geq7$.
Vertical edges in the fixed prefix or suffix respect the same rule.
Thus for $q\geq2$ the word has the form $H U^{q-2} V$ with
$|H|=5, |U|=3$, and fixed $V$. The direct shape definitions
give disjoint coverage and a matching for all lengths by inserting
the translated path in each row. Alternatively, all local checks of
matching and free-set adjacency follow from consecutive symbol pairs.
By $q=4$ every such pair has already occurred, including the join
between repeated copies of $U$. The base case $q=1$ is separate.

If two repeated words with parameters at least 3 violate the directed
exclusion, deleting columns 6 through 8 in both leaves a violation.
The simultaneous deletion preserves order, including a strict inequality
between the two parameters of the same family. Iterate until one
parameter is at most 2. This word has width at most 18. A finite row
has width at most 12. Any other parameter above 7 can now be replaced
by 7, since its first $5+5\cdot3=20$ symbols have stabilized.
Only columns through the shorter width can matter, including outgoing
edges at that width. The directed exclusion therefore needs testing only
on the 42 finite letters and the $4\cdot7\cdot2=56$ repeated cases.
The script checks all $\binom{98}{2}=4753$ pairs.

## Filling the gaps

Use three kinds of auxiliary factors, of shifted dimension equal to
their width. The free-row masks below use the bits 1,2,4 in a,b,c order.

* $G$ has the three horizontal three-vertex paths on columns 1 through
  3. Mark the right, left, right edges in a,b,c. Its masks are 5,2.
* $E$ has the paths $b_1a_1a_2,c_1c_2c_3,b_2b_3a_3$. Mark
  $a_1a_2,c_1c_2,b_2b_3$. Its masks are 2,5.
* $U_m$ is a run of width $m$. For $m=1$ use the vertical
  three-vertex path, leaving the top uncovered. For $m\geq2$ first
  use the paths $b_1a_1a_2,c_1c_2b_2$, marking the vertical edges,
  or use their reflections. In the remaining columns take vertical
  paths alternating the free outer row, including the transition from
  the second column. Either orientation starts and ends with exactly
  one outer row free. The two first pairs are mutually distinguished
  by their marked vertical edges. There is no horizontal support
  across cut 2 or any later cut in a run.

A word is a sequence of $j$ main segments followed by one terminal
segment. All exponents below are nonnegative unless otherwise specified.
A main segment is one of the following.

* $G^a$ followed by any large letter.
* $G^a U_m E^b$ followed by a special large letter, with $m\geq6$.

The terminal segment is $G^a$ or $G^a U_m E^b$ with $m\geq1$.
All seams are legal. A large letter or $G$ leaves at most the middle
row free on the right. A run can then begin with an outer row free.
After a run, $E$ starts with the middle row free and ends with the
two outer rows free. A subsequent special letter covers its entire
first column. In the absence of $E$ the same rule for the special
letter works after any run.

To give the deletion order, first take larger $j$ before smaller
$j$, so a larger marker cannot lie in a smaller sphere. At fixed
width and $j$ compare segments successively. The following exhaustive
rules describe the first differing factors.

* Compare main segments first by the number of initial $G$'s, using
  smaller numbers first if the next factor is a large letter and
  larger numbers first against a run. Equivalently compare the initial
  symbols lexicographically in the order large letters, $G$, run.
  A large marker excludes the support of $G$. It also has a horizontal
  edge across some cut from 2 through 6, and hence excludes any run of
  width at least 6. Both facts are verified in the certificate. The
  marked $b_1b_2$ of $G$ occurs in no run. Use the large-letter
  order already given when both first differing symbols are large.
* When both segments enter a run, compare orientations of the first
  two columns before comparing lengths. The opposite orientation lacks
  a marked vertical edge. For equal orientations, order the shorter
  run first. The factor immediately following the shorter run is
  $E$ or a special letter. Each marks a horizontal edge across
  its first cut. The corresponding cut in the longer run, including
  its right boundary, has no such edge. Once run lengths agree, use
  increasing numbers of $E$'s. The next special letter excludes
  $E$, as checked in the certificate.
* Terminal segments of the same total width are ordered by decreasing
  initial $G$ count. The earlier $G$ excludes a run by
  $b_1b_2$. For equal counts put a run of length one before any
  longer run. When it has a competitor of larger length it is followed
  by $E$, whose first marked horizontal crosses the second cut,
  absent in the longer run. For two runs of length at least two,
  compare orientations and then lengths as above. Equal run lengths
  determine the rest of the terminal segment.

The initial-symbol rule defines a total order as the lexicographic
order on the leading string of $G$'s terminated by either a large
letter or the start of a run. No segment-length comparison depends
on how one orders unrelated pairs. A first difference between a
main and terminal segment cannot occur because the number of main
segments is fixed. The oriented sphere construction and deletion
argument now give the wedge bound. The series for one main segment
is $A$, since the run factor with $m\geq6$ contributes
$2x^6/(1-x)$. A positive-length run in the terminal segment has
series $(x+x^2)/(1-x)$, giving $T$.

Through degree two, $T$ agrees with $(1+x^2)/(1-x)$, and
$A/(2x^{10})$ agrees with $(1-x)^{-5}$. This gives the stated
three diagonals. In the notation of the supplied introduction, the
same truncated expansions hold for $P/Q$ and $R/(2x^{10}Q)$.
Thus the separate rank formula verifies equality at those widths.

Near $x=1$, the leading terms of $T$ and $A$ are
$(2/9)(1-x)^{-3}$ and $(16/27)(1-x)^{-4}$. Their only other
possible poles are at the two nonreal cube roots of unity, where the
orders are at most 2 and 3, respectively. Partial fractions now give

$$
 w_{n,j}=\frac29\left(\frac{16}{27}\right)^j
            \frac{n^{4j+2}}{(4j+2)!}+O_j(n^{4j+1}).
$$

## The matching upper bound

### A local relation among the cocycles

Suppose a maximal matching $F$ contains $a_i b_i$, uncovers both
$a_{i-1}$ and $a_{i+1}$, and covers $c_i$. Delete this vertical
edge. In the graph induced by the now uncovered vertices the only
nonisolated component is the three-edge star centered at $a_i$.
Indeed the original free set is independent, and $b_{i-1},b_{i+1}$
were forced covered by the two specified free vertices. The last
potential neighbor $c_i$ was assumed covered.

The coboundary of the cochain dual to $F-\{a_i b_i\}$ is therefore
a signed sum of the three maximal matching cochains obtained by
putting back one edge of the star. The other two matchings each use
one fewer vertical edge. Repeat this argument, including its reflection
in the middle row. By induction on the vertical-edge count all marker
classes are spanned integrally by the maximal matchings avoiding these
two patterns. Call those matchings reduced in the remainder of this note.
This terminology refers only to this local choice of representatives.

### A transfer for the reduced count

At a cut keep masks $(p,r,z)$, where $p$ records occupied sites
at the next column from outgoing horizontal edges and $r$ is the
set of free sites of the previous column. The guard $z$ forbids
one further site from being free to avoid completing the pattern above.
Initially all three masks are zero. For a column choose a vertical
mask $v\in\{0,3,6\}$ and an outgoing mask $h$, disjoint from
each other and from $p$. The current free mask $f$ is the
three-bit complement of their union with $p$. It must have no
consecutive bits and be disjoint from $r\cup z$. Move to
$(h,f,z')$. The new guard is 1 when $v=3$, bit 1 belongs to
$r$, and $f=0$. It is 4 in the reflected situation, and zero
otherwise. For the total maximal matching count set all guards to zero.
Accept exactly states with $p=0$. A nonzero guard at the right end
is harmless since the forbidden triple cannot extend beyond the board.

The raw step cost is $|h|+\mathbf 1_{v\ne0}-1$, counting a
horizontal edge when it starts. Add the potential of the source and
subtract the potential of the target. Since all initial and accepting
potentials are zero, total cost still equals $j$. For reflection
orbits of states choose the lexicographically smaller triple under
simultaneous bit reversal. Parallel arcs are retained. From either
representative of an orbit the multiplicity into each target orbit
is the same, so the quotient counts the original paths with their
full multiplicities.

The transfer table lists all reachable folded states, potentials
and target strings for costs zero and one. Repeated letters indicate
parallel arcs. The script maximal_count.py reconstructs every entry
from the local masks and checks against direct enumeration at small
widths.

    state   masks   potential    zero       one
    A       000       0          CCFFLNNPQ   -
    B       001       0          CFFNPQ      -
    C       010       0          CFGNPQ      -
    D       020       0          CCFFLNNQ    -
    E       050       0          GGPQ        -
    F       100       1          HKM         A
    G       104       1          HM          A
    H       120       1          KM          A
    I       140       1          HM          B
    J       200       1          EII         O
    K       210       1          I           O
    L       250       0          O           -
    M       300       2          -           CF
    N       340       1          F           -
    O       500       1          DJ          -
    P       520       1          J           -
    Q       700       2          -           A

State names in this table are independent of the tile notation.
For the unrestricted count delete B and G, replacing every target
B by A and every target G by F in the other rows.

### Leading constant without a determinant

The zero-cost graph has exactly four cyclic strongly connected
components, each a simple directed cycle. They occur in the order

$$
       (D,L,O),\quad(C),\quad(E,P,J),\quad(H,K,I).
$$

A cost-$j$ walk has $j$ positive steps, with $j+1$ zero-cost
stretches. Each of the first $j$ stretches can visit four cycles.
The final stretch can visit only three, since the last cycle has no
zero-cost route to acceptance. Removing full turns of each visited
cycle leaves a finite choice of paths for fixed $j$. A choice
visiting $k$ cycles contributes a fixed monomial divided by the
product of $k$ factors $1-x^\ell$ for the cycle lengths
$\ell$, hence at most $O_j(n^{k-1})$ walks of width $n$
when $k\geq1$. Acyclic choices give only finitely many widths.

For the leading term only paths visiting all $4j+3$ possible
cycles matter. Their choices are as follows.

* From the initial state A the entry into the first cycle must be
  via L. In later stretches one may also already start at O.
* From D to C there are two parallel arcs, and from C the entry
  into the third cycle must go through P.
* From the third cycle to the fourth there are four paths, two
  through $E\to G\to H$ and two through $J\to I$.
* To begin the next stretch with access to the first cycle, the
  positive step after the fourth cycle must be $H\to A$ or
  $K\to O$. These are two choices. For example, $I\to B$
  cannot return to the first cycle at zero cost.
* The final stretch ends at E after visiting the first three cycles.
  It has just the two choices of the arc from D to C.

The total number of leading paths after removing full turns is
therefore $2\cdot16^j$, and their common denominator is
$(1-x)^{j+1}(1-x^3)^{3j+2}$. The pole at 1 has strictly larger
order than the other poles. The reduced count is
$$
 \frac29\left(\frac{16}{27}\right)^j
          \frac{n^{4j+2}}{(4j+2)!}+O_j(n^{4j+1}).
$$
For the unrestricted transfer the third-to-fourth transition has six
choices, using $E\to F\to H$ or $E\to F\to K$ in addition
to $J\to I$, each twice. The positive step has three choices
because $I\to A$ is allowed. This gives $2\cdot36^j$ leading
paths. The cocycle reduction gives the upper bound on the dimension
of the marker span, and the geometric lower bound attains its leading
term.

For an independent generating-function check, write the transfer as
$P_0+zP_1$, where the matrices count cost-zero and cost-one arcs,
and use the start row, inverse of $I-x(P_0+zP_1)$, and acceptance
column. In the unreduced Cramer quotient the constant coefficient in
$z$ of the denominator is $(1-x)(1-x^3)^3$, the numerator's
constant coefficient is $(1-x^3)(1+x+x^4-x^5-x^6+x^7)$, and the
coefficient of $z$ in the denominator at $x=1$ is $-16$ for
the reduced count and $-36$ for the unrestricted count. These
identities are checked by independent determinant expansion.

## Width twelve and the role of the longer cycle

The short-cycle rank obstruction also has a small, independent
certificate. At width twelve the three eight-cycles and four paths
are automatically a covering since they use $3\cdot8+4\cdot3=36$
distinct grid vertices. All simple eight-cycles and all three-vertex
paths are included, with distinct supports counted separately. Enumerate
coverings recursively by the piece containing the first unused vertex.
There are 50.

Fix the following four factors, the first two cycles and two horizontal
paths of the reflected original ten-column example.

    b3 b2 c2 c1 b1 a1 a2 a3
    c3 c4 c5
    b4 b5 b6 b7 a7 a6 a5 a4
    c6 c7 c8

The complement is a three-by-five grid with a corner deleted. Exactly
eight of the 50 coverings contain the fixed factors. The four choices
obtained by reflecting independently in the horizontal and vertical axes
give pairwise disjoint groups of eight. The variable part in each
group contributes five marked matching edges, so the classes of the
eight joins lie in the image of a single homomorphism out of the local
fourth reduced homology. This is the join with the fixed fundamental
class followed by inclusion. Translations or reversals of the label
orders on an eight-cycle do not affect its class up to sign, because
its matching complex has a single second integral homology generator.
That fact also follows by collapsing its two tetrahedra along their
unselected cap triangles and then removing the remaining free cap
edges and triangles, leaving the antiprism with the chosen diagonals.

The local numbers of matchings of sizes 0 through 7 are
$1,20,149,523,901,718,219,15$. The boundary maps out of five- and
six-edge matchings have binary ranks 508 and 204. Each of these is a
lower bound for the corresponding rational rank, giving a local
homology upper bound of $718-508-204=6$. The four groups therefore
give a global rank upper bound $50-4(8-6)=42$.

For the reverse inequality a maximal matching of cardinality 13
supported by a covering must be maximal on every factor. On each path
it uses one edge, and on each eight-cycle at least three. Equality of
the total forces size three on every cycle and hence one of its side
triangles. Retain only unions with an independent free set in the whole grid. There are 2,235 distinct
markers across the 50 coverings. The binary incidence matrix of
markers versus coverings has rank 42. Its entries are precisely the
reductions of the integral unoriented-up-to-sign fundamental pairings,
so its rank gives the desired lower bound. The independent script
rank42.py verifies all the finite steps.

One can also see the lower bound directly from the large-letter table
by omitting its two fourteen-cycle rows at width twelve, keeping all
words at that width with one unit of excess. Reinstating the two
central fourteen-cycle spheres raises the geometric count to 44.

## Audit of the starting examples

The original ten-column argument is sound. Its stated cycle order,
right path markings, eight uncovered vertices, and separating vertical
edge agree. The antiprism is a subcomplex. The deletion proof uses no
claim about preservation of homology under arbitrary subgraph inclusion.

In the twelve-column construction of Zixuan He, WRS-P005521-v1,
the displayed cycle chain is a choice of orientation on the same
antiprism. The proposed alternative marker uses He's perimeter order
with labels 257,136,136 and the left edge of each lower path. In
one-based column indices its uncovered sets are

    a   2 5 9
    b   4 7 11
    c   3 6 9 12.

The boundary masks are 0 and 4. Its reflection is separated by the
marked vertical edge at the first column. Both markers have a first-cut
horizontal and a tenth-cut horizontal, so the simpler ordering with
twelve-column pieces before ten-column pieces before singles is
valid. With this small alphabet choose the first uncovered outer row
of a following vertical run opposite to the previous right free row.
He's paper itself chooses 147,025,146 and the right lower edges. The
larger alphabet of this report uses its own compatible markings on
these same supports.

The first three leading coefficients match the supplied full-grid
series, but the geometric argument alone does not give an upper bound
on all homology. The asymptotic optimality above concerns the span of
the individual maximal matching cochains.
