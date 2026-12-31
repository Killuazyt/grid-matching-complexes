# Closing the strip with layer $P_2\square C_5$

**[PROVED, computer-assisted]** For every $n\ge3$ start with $P_2\square C_5\square P_n$. Add any
subset of the ten same-position edges joining the first and last
layers. For the resulting graph $G$ the following simultaneous
lower bound holds for every matching $F$.
$$
 |F|+\eta(M(G-V(F)))\ge\left\lceil\frac{10n-1}{3}\right\rceil .
$$
The all-edge case includes $P_2\square C_5\square C_n$. The spanning
open box and the detection theorem give the sharp homological
upper bound.

Use Rule 0 on the closing edges, recording marks at the positions
of the fixed crossing edges in $F$ and those selected by the rule.
All other positions are unmarked. As usual, an edge already missing
due to the fixed matching takes only the no-selection branch.
The resulting open strip loses a common set $A$ of positions in its
two extreme layers. The cost is one per mark. It suffices to check
$$
 10n-3D(G_n(w(A),A))\le1+3|A|,\qquad n\ge3 ,
$$
where $D$ is the minimum link index with the face size added and
$w(A)$ deletes the indicated positions on the first layer. The
last argument specifies the vertices deleted from the final layer.

Apply exactly the open-strip table construction in the
[eight-vertex closure note](closed.md) with $m=10$, replacing the initial floor
by $-20$. Compute the local bounds for a bare layer by Rule 0 on
every candidate edge, and choose the highest numbered vertex
with an attached leaf first when there is one. The sentinel 100
is a valid lower bound when the layer has a cone. For the base
table one can equivalently take the minimum of the local estimate
over all fixed internal matchings, charging one per edge, and
then apply the floor to $10-3$ times that minimum.

Group final masks by cardinality. In each group use the least binary
mask in each orbit of the simultaneous layer symmetries, namely
reflection of $P_2$ and the dihedral symmetries of $C_5$. Bit
$2j+i$ denotes row $i$ at position $j$ of the cycle. Starting
from the pointwise maximum of the final-mask base tables, perform
the transfer of the strip-depth proof. At each length at least
three test all the corresponding first words against $1+3|A|$.
Stop only upon equality of entire tables three steps apart, with
both compared lengths at least three. This proves the inequalities
in every later length as well.

The self-contained C++17 [verifier](../../experiments/verification/check_c5_closed.cpp) uses no unverified
input. It checks 78 representatives in eleven batches. The earlier
lengths of the equal table pairs in increasing batch size from zero
through ten are $8,10,11,11,12,13,12,12,12,12,9$. Its compact seam
cache stores each position as a digit in radix eight. In the order
0 through 7 these encode DR, DD, DP, RR, PR, a left vertex with
two leaves and a right ordinary vertex, pending RR, and pending PR.
A charge for a selected edge is kept in the budget. The terminal
lookup sums the suffix index and the local index from two groups
of five positions. The suffix occupies the low sixteen bits since
$3^{10}<2^{16}$. Cache collisions only evict a prior record after
comparison with the exact word. A successful or unsuccessful test
is reused only in the appropriate budget direction.
