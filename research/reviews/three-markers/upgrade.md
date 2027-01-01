# Strengthening the terminal segments and determining the bottom rank

Use the layouts and exclusion order of the [original proof](original/proof.md). Write
$C=1-x^3,\quad V=((x+x^2)/(1-x)+x^4)/C$ and $V_6$ for the part
of $V$ in powers at least six. Put
$A=(B+D V_6)/C,\quad T=(1+V)/C,\quad P=(6x^{11}+20x^{12})/C$.
This is a changed definition of A,T for this version. The improved
bound in excess j is

* $T+x^3/C$ if $j=0$,
* $A^j T+A^{j-1}P x^3/C$ otherwise.

Do not use the letter P here for a three-vertex path. The following new
factor R has four paths
$a_1a_2a_3,c_1b_1b_2,c_2c_3c_4,b_3b_4a_4$.
It marks $a_2a_3,b_1b_2,c_2c_3,b_3b_4$. Both free boundary masks are
5. An excursion is $R E^b$ or $U_m E^b$ with $m\ge1,b\ge0$,
giving V. A main segment is $G^a$ followed by any large letter, or
$G^a$ followed by an excursion of total width at least six and a
special large letter. A terminal segment is $G^a$ optionally followed
by an excursion of any positive width. Also permit a terminal segment
$E^b,\ b>0$ at the very start or immediately after a large letter
whose right column has no free row. The latter letters occur only among
the non-special finite ones with generating function $6x^{11}+20x^{12}$,
hence the complete last main segment has series P. Seams are compatible.

At the initial disagreement of a main segment use large before R
before G before U. R excludes G by crossing the last cut of G, and excludes
U or E with $b_1b_2$. Equal R's lead to the comparison by E count
in the original proof. For U, include $U_1$ before every other U.
If a shorter U is followed by either E or a special letter, the latter
marks a horizontal edge across its first cut, absent from the longer
U and across its right seam. To certify large before an excursion
the following finite tests suffice.

1. A run $m\ge6$ is already covered.
2. R and at least one E, and $m=4,5$ and at least one E, exclude
   all competing large markers by the end of the first E.
3. $m=1,2,3$ and at least two E's work by the end of the second E.
4. For $m=3,b=1$, the same test uses additionally the first three
   columns of the following special letter.

The prefixes used have length at most nine. Enumerate both orientations
for $m\ge 2$. For a repeated letter q=4 has 11 stable initial symbols,
sufficient for the large marker and also for the special follower.
Tests performed using the original table. More precisely a marker must
contain an edge whose left endpoint is in the prefix (including a
vertical), absent from every support edge with such an endpoint.
For the terminal segment use R before G before E before U. All initial
E-only words compete at position one. The E marker contains $b_2b_3$
which is absent from every U with at least two columns and from
$U_1 E^b$, where no E contains the middle edge of its first cut.
Compare E to G via the original marker $b_1b_2$ of G. End-of-word
cases are resolved by the fixed residual length.

Every maximal n-edge matching has exactly one of the terminal forms
for $j=0$ if both choices for $U_1$ are allowed. Indeed their masks
in column order, recording vertical edges by u or l and outgoing
horizontal bits by digits, are G=250, E=520, R=2520, and the alternating
vertical runs. These give distinct words. From the zero-cost graph of
the transfer, after removing states from which acceptance is impossible,
the only possibilities at the start A are to
stop, take a 250, take a nonempty alternating vertical run optionally
followed by positive powers of 520, take 520 and repeat it, or take
2520 and optional repetitions of 520. To see this, at A the usable next
states are C,L,P. After a 250 one is at D, where C,L remain possible
but P is excluded, so that a bare 520 may only begin the word. L leads to O then D or J, the latter to E. P leads
to J then E. At E one can only finish or go round its three-cycle. At
C one either stops, alternates or takes P. This also proves uniqueness.

For each $G^a U_1 E^b$ remove the one vertical edge. The only
nontrivial component on uncovered sites is a star at its middle
vertex with the two vertical options and possibly one horizontal
option to either side. Each gives a maximal matching. A left horizontal
option yields $G^{a-1}R E^b$, a right one $G^a R E^{b-1}$.
Thus the signed coboundary eliminates exactly one candidate per such
pair from the spanning list. The remaining markers already have a
unit triangular pairing, so these relations are complete over the
integers, over all fields and, with split maps of coefficient modules,
over any commutative ring. The discarded series is $x/C^2$. The case
n=1 uses the augmented coboundary and the two-point complex. For n=2
use a triangular pairing only (or the connected graph plus 2-cells
as in the first paper).
