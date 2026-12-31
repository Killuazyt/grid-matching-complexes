# Splitting off bottom spheres in lengths congruent to one modulo three

**[PROVED, computer-assisted]** Let $X_n=M(P_4\square P_n)$. For every $q\ge1$
there is a homotopy equivalence

$$
X_{3q+1}\simeq
\left(\bigvee^{2q^2+2q+1} S^{4q}\right)\vee B_q .
$$

The proof gives the sphere maps in both directions explicitly.
By the [bottom-rank calculation](four-row-bottom.md) this leaves just
one bottom class when $q=1$ and two when $q\ge2$. The assertion about
how many classes remain uses that calculation. The splitting itself
uses only the [support and connectivity proof](four-row-support.md)
and local pairings on three columns.

## 1. Three classes on a decorated block

Use the edge names and orientation order of the support proof. In a
three-column block write $p$ for the oriented pentagon on the matching
vertices $L_1,C_1,A_1,M_1,L_2$ in cyclic order. Define

$$
\begin{aligned}
 Z_0&=p*(M_3-L_3)*(D_2-D_1),\\
 Z_+&=(L_1-A_1)*(N_1-C_1)*(L_3-B_2)*(N_3-D_2),\\
 Z_-&=\text{the row reflection of }Z_+ .
\end{aligned}
$$

Each is the fundamental cycle of a triangulated $S^3$ in $X_3$.
Indeed each two-point set is a copy of $S^0$, the pentagon is a
copy of $S^1$, and the factors in each join use disjoint sets of grid
vertices. Both $Z_+$ and $Z_-$ omit $M_3$.

For a letter $w=0,+,-$ add pendants to the rows indicated at left and
right, numbering rows $1,2,3,4$. On the resulting matching complex use
the cochain $c_w$ taking value $1$ on the two displayed oriented faces
and zero on every other positively ordered face.

| $w$ | Left | Right | First face | Second face |
|---|---|---|---|---|
| $0$ | $1,4$ | $2,3$ | $M_1 M_3 A_1 D_1$ | $M_2 M_3 A_1 D_1$ |
| $+$ | $1,3,4$ | $2$ | $N_1 N_2 A_1 B_2$ | $N_1 N_3 A_1 B_2$ |
| $-$ | $1,2,4$ | $3$ | $L_1 L_2 D_1 C_2$ | $L_1 L_3 D_1 C_2$ |

These are induced by maps to $S^3$. In each row let $F$ be the
three common edges. In the link of $F$ the two alternatives form an
edge which is a whole connected component. This is checked by listing
the extensions of each of the two displayed faces. Each has only the
other alternative as an extension. Collapsing all matchings that miss
any member of $F$ gives the quotient

$$
(\Delta^2 *\operatorname{lk}F)/
(\partial\Delta^2 *\operatorname{lk}F)\simeq
\Sigma^3\operatorname{lk}F .
$$

Map the specified component to one point of $S^0$ and the other
components to the other point, then suspend three times. Equivalently,
use the join of the identity on $\Delta^2$ with that component map
and collapse $\partial\Delta^2*S^0$. The resulting cochain is $c_w$
up to a common sign, since both alternatives have the same insertion
position relative to $F$ in their respective row.

The matrix of evaluations on the original block, in the order $0,+,-$
for both rows and columns, is $-I_3$. The following
[incidence check](../../experiments/verification/check_four_row_bottom_spheres.py)
verifies all nine entries and the link components.

~~~sh
python3 experiments/verification/check_four_row_bottom_spheres.py
~~~

## 2. Building the global maps

Choose $0\le i\le q$ and place a central single column at $3i+1$.
The left and right wings have $i$ and $q-i$ three-column blocks
respectively. Read both wings outwards from the center. On the left
reflect the column coordinates of the local constructions accordingly.

Label the right wing of length $r=q-i$ by one of the $2r+1$ words

$$
0^r,\qquad 0^h(+)^{r-h},\qquad 0^h(-)^{r-h}\qquad(0\le h<r).
$$

On the left allow $(+)^i,(-)^i$ if $i>0$ and just the empty word if $i=0$.
For each choice take the join of the indicated $Z_w$ on the wings and
the two-point cycle $M-L$ on the central column. This gives a map of
$S^{4q}$ into $X_{3q+1}$.

For the opposite direction put pendants at both middle vertices of
the central column on each side where a wing exists. Send $M$ to one
point of $S^0$ and every other matching vertex of this enlarged central
block to the other. This is a simplicial map since $M$ is isolated
in its matching complex. The seam edges to either first wing block
can now be assigned to pendants, with the middle two assigned to the
central block and the outer two to the wing. At all subsequent seams
assign to the preceding block the rows listed in its right column of
the table, and the other rows to the following block. The allowed
transitions $00,0+,0-,++,--$ ensure these pendants exist.

Sending crossing edges to their assigned pendants and retaining the
other edges gives a simplicial map into the join of all enlarged block
complexes. At the assigned endpoint incidence is unchanged, and at the
other endpoint a fresh leaf removes an incidence condition. Compose
with the join of the stated maps to spheres. This gives a map
$X_{3q+1}\to S^{4q}$ for every choice.

Order the global maps by increasing $i$. Within one $i$ the pairing
matrix between the maps out of and into $X_{3q+1}$ is diagonal with
unit entries by the local calculations and the tensor product formula
for the augmented chains of joins. If an outgoing map has center $i$
and an incoming sphere has center $j>i$, its cycle omits $M_{3i+1}$.
That column is the outermost column of a left-wing block of the
incoming sphere, whose letter is $+$ or $-$. No other edge maps to
the isolated $M$ of the outgoing central column. Thus this evaluation
is zero. The full matrix is triangular and unimodular, of order

$$
(2q+1)+2\sum_{r=0}^{q-1}(2r+1)=2q^2+2q+1.
$$

## 3. From maps to a wedge

Put $d=4q$ and $X=X_{3q+1}$. By the link estimate $X$ is
$(d-1)$-connected. It has dimension at most $6q+1<2d$ since a
matching has at most $6q+2$ edges. Let $f$ be the map from the wedge
of the incoming spheres into $X$, choosing basepoints by paths.
Let $B_q$ be its homotopy cofiber. It too is $(d-1)$-connected by
cellular attachment and admits a CW model with a point as its
$(d-1)$-skeleton.

Take the product map from $X$ to the product of all outgoing spheres
and $B_q$, using the cofiber map in the last coordinate. All product
cells off the wedge have dimension at least $2d$, so cellular
approximation deforms the map into the wedge. In degree $d$ the
sphere coordinates on the image of $f_*$ give the unimodular matrix
above, and the cofiber map induces the quotient by that image. In
all other positive degrees the cofiber map is a homology isomorphism
by the long exact sequence and injectivity of $f_*$. The map to the
wedge is thus an integral homology equivalence between simply connected
CW complexes, proving the assertion. $\square$
