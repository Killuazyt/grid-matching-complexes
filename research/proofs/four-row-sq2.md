# The four-row complex at thirteen columns

**[PROVED, computer-assisted]** For $X=M(P_4\square P_{13})$,

$$
X\simeq
\left(\bigvee^{43} S^{16}\right)
\vee \left(\bigvee^{47401} S^{17}\right)
\vee \left(\bigvee^{2141} S^{18}\right).
$$

The [integer calculation](../../experiments/scripts/four_row_chains.py)
gives exactly the indicated free homology groups. The
[link bound](four-row-support.md) gives simple connectivity. The
additional fact needed here is that

$$
\operatorname{Sq}^2:\widetilde H^{16}(X;\mathbb F_2)
\longrightarrow \widetilde H^{18}(X;\mathbb F_2)
$$

is zero. We compute all 43 columns on the original simplicial complex
by storing the chain maps of the integral reduction. This check is
independent of the [explicit splitting of 41 bottom spheres](four-row-bottom-spheres.md).

## 1. Why this operation suffices

Let $Y$ be a simply connected finite CW complex with reduced integral
homology free and concentrated in degrees $d,d+1,d+2$, where $d\ge3$.
A map $f:W\to Y$ from a wedge of $d$- and $(d+1)$-spheres inducing
isomorphisms in those two degrees can be built as follows. Hurewicz
gives $(d-1)$-connectivity and sphere representatives for a basis in
degree $d$. Write $B$ for their wedge. The mapping cylinder pair of
$B\to Y$ has relative homology zero through $d$ and relative homology
in degree $d+1$ identified with $H_{d+1}(Y)$. It is $d$-connected by
relative Hurewicz applied inductively. The degree $d+1$ relative
homotopy group thus maps isomorphically to relative homology. Its
boundary in $\pi_d(B)$ vanishes by the isomorphism on $\pi_d$. Hence
the generators in degree $d+1$ also have sphere representatives.

The mapping cylinder pair $(D_f,W)$ is now $(d+1)$-connected by the
same argument. Its relative $H_{d+2}$ identifies with $H_{d+2}(Y)$.
Represent a basis by relative maps of $(d+2)$-discs and attach cells
to $W$ using their boundaries. The resulting space $K$ maps to $D_f$
by a relative homology isomorphism and by the identity on $W$. It is
therefore homotopy equivalent to $Y$ by integral homological Whitehead.
See [Hatcher, Theorem 4.32 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

The components of the attaching maps in the $(d+1)$-spheres have
degree zero by the homology sequence of the pair. All components
together determine the maps in $\pi_{d+1}(W)$ since the product of
these spheres is obtained from the wedge by cells of dimension at
least $2d>d+2$. Each component in a $d$-sphere is either null or the
iterated suspension of the Hopf map by
[Hatcher, Corollary 4J.4](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=483).
A nonzero component makes $\operatorname{Sq}^2$ nonzero on its
two-cell cone. This follows from the cup square on $\mathbb CP^2$
and suspension stability, as in the
[proof of Hatcher, Theorem 4L.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=498).
Indeed, retain just the chosen top cell over $W$, then collapse all
other sphere summands in $W$. The quotient induces an isomorphism
on top cohomology of that one-cell extension, and its bottom class
extends to $K$. Naturality would give a nonzero square in $K$.
Thus vanishing of the square implies that all attaching maps are null,
which proves the criterion.

## 2. Both chain maps in the integral reduction

Work in matching size, so simplicial dimension $a$ corresponds to
size $a+1$. Fix the order of simplicial vertices given by the grid
edge sweep. All calculations of squares below are over $\mathbb F_2$,
so this order can be chosen independent of the orientation convention
used to verify the integral differentials.

The [edge-cone algorithm](../lemmas/edge-verification.md) repeatedly
adds a fresh edge $e$, followed by forgetting unused endpoint bits
and cancelling equal-label unit pairs. Adding $e$ makes two copies
of the current generators, the absent copy and the present copy
restricted to generators avoiding the endpoints of $e$. A labelled
chain map lifts by the same map on these two copies. Every inverse
and homotopy used in cancellation respects the labels, so the
reduction includes a chain projection $P$ from simplicial chains to
the final reduced model and a chain section $I$ back to simplicial
chains. Their composite $PI$ is the identity, and $IP$ is chain
homotopic to the identity.

Here are the two maps for one pivot, reduced modulo two. Suppose
$d x=y+\sum_{z\ne y} b_z z$ for the chosen unit incidence. Projection
sets $x$ to zero, sends $y$ to $\sum b_z z$ and fixes every survivor.
The section sends a surviving basis element $u$ to

$$
u+[y](du)\,x,
$$

where $[y]$ extracts the coefficient of $y$. Indeed $x,dx$ and these
corrected survivors give a direct sum decomposition by chain complexes.
All labels weakly decrease in the changes of coordinates, using the
equal labels of $x,y$. In the checker the pivot log stores the odd
entries of the remaining column and the odd entries of the row
outside the pivot. Those are exactly the data needed for the two maps.
Each raw chain complex, its signs and its differential square are
checked over the integers. The final grid differential is zero.

## 3. Reading a simplicial cochain one vertex at a time

For a terminal coordinate $j$ of size 17, let $\alpha=P^*e_j^*$.
These are cocycles giving a basis of $H^{16}(X;\mathbb F_2)$.
We describe a small sequence of binary linear maps that evaluates
$\alpha$ on any individual matching by reading its edge membership
bits in order. This avoids enumerating its support.

Start with the scalar coordinate function on the terminal model.
At a reverse step suppose each current generator has a column of
$r$ bits representing a vector of functions on chains. Pull the
columns back through the projections in reverse pivot order. The
value on a cancelled $x$ is zero and that on $y$ is the sum of the
columns indexed by the odd entries $b_z$. For each old generator $u$
we now have columns $p_u,q_u$ on its absent and present copies,
taking $q_u=0$ if the present copy does not exist.

Form a homogeneous basis of the span of the paired columns
$(p_u,q_u)$. Use the coordinates of every such pair as the new
values on the old generators. The two halves of the basis columns
define matrices $A_0,A_1$ taking these coordinates to the old
absent and present values respectively. Each new basis coordinate
has a size $d$ and its two halves use only coordinates of size
$d,d+1$ respectively. Binary elimination and an explicit check of
every factorization ensure both identities and all degree conditions.

The initial generator receives the column $(1)$. Reading absent or
present in forward order now means applying $A_0$ or $A_1$.
To justify this on original faces, induct on the steps. Just before
adding $e$, the projection of a matching avoiding the endpoints is
supported on generators also avoiding them. Thus the projection lifts
on a present face by the present copy of that same projected chain.
The two factorization identities give the next values in either case.
This proves the claimed evaluator, including the final step that
only forgets labels and cancels pairs and has no present copy.

## 4. Evaluating the square directly on the section

We use the simplicial cup-$i$ formula of
[Medina-Mardones, Definition 7 and Theorem 10](https://arxiv.org/pdf/2105.08025#page=8).
For a cocycle of simplicial degree $a$ the representative of
$\operatorname{Sq}^s[\alpha]$ is $(\alpha\otimes\alpha)\Delta_{a-s}$.
On a simplex of dimension $a+s$ this amounts to selecting $2s$
vertices, numbered by their positions in the simplex, starting at
zero. If the selected positions are $u_1<\cdots<u_{2s}$, omit $u_j$
from one of the two copies according to the parity of $u_j+j$.
All unselected vertices occur in both copies. Only choices omitting
$s$ vertices from each copy contribute. Sum the products of the two
evaluations modulo two. A simultaneous interchange of the two copies
does not change the result.

In a partial face of size $d$, each tensor coordinate corresponds to
two evaluator coordinates of sizes $d-i,d-h$, so $i,h$ count the
omissions already made. At the next edge use these rules.

* An absent edge contributes $A_0\otimes A_0$.
* A present edge contributes $A_1\otimes A_1$ and one additional
  term if the permitted number of omissions on that side has not
  been reached. For even $d+i+h$ this term is $A_0\otimes A_1$.
  For odd $d+i+h$ it is $A_1\otimes A_0$.

Indeed the next selected position is $d$ and its one-based index would
be $i+h+1$, so the displayed rules use the parity partition with the
two copies interchanged. Restricting to $0\le i,h\le s$ loses no valid
term since omissions never decrease. At the final size $a+s+1$ the
two surviving scalar coordinates each have size $a+1$, forcing
$i=h=s$. Thus the tensor recursion implements exactly the formula.

We need this calculation on $I$ of each terminal cycle. The checker
starts at the empty face with tensor value $1$. When adding an edge,
apply the just-described absent and present rules on each corresponding
copy. After a pivot add the value on $x$ to every surviving source
with odd $y$-coefficient in its differential and discard $x,y$.
By the section formula in §2 and linearity on chains, the maintained
values are precisely the tensor evaluations on the current section.
In particular the result computes the square on the original
simplicial chains. No cup product on the smaller chain model is assumed.

## 5. Verification and a nonzero test

Run the [standard-library checker](../../experiments/verification/check_four_row_sq2.py)
from the repository root.

~~~sh
python3 experiments/verification/check_four_row_sq2.py
~~~

The checker first constructs a separate finite complex, the suspension
of a staircase triangulation of $\mathbb RP^2\times\mathbb RP^2$.
The six-vertex factor has ten listed triangles, each edge belongs to
two triangles and every vertex link is a circle. Its Euler characteristic
is one. Over $\mathbb F_2$ the two degree-one generators $x,y$ of the
product have $x^3=y^3=0$ and $x^2y^2\ne0$ by the
[projective-space cohomology theorem](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=229)
and the [Künneth formula](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=225).
Consequently $\operatorname{Sq}^2(xy)=x^2y^2$, and after suspension
the map from degree three to degree five has rank one. The checker
constructs all faces directly in this test, confirms that the reduced
differential is zero modulo two, verifies the identity for
$\operatorname{Sq}^0$ and obtains rank one for $\operatorname{Sq}^2$.
Use the option `--control-only` for just this small test.

For the grid the integral ranks in dimensions $16,17,18$ are
$43,47401,2141$. The checker evaluates the square for **every** one
of the 43 basis cocycles and obtains the zero vector in all 2141
coordinates each time. The largest binary evaluator has 42 coordinates
at a cut. The criterion of §1 now gives the asserted
wedge decomposition. $\square$
