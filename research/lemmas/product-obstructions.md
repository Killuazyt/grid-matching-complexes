# A cellular test for sphere representatives in a labelled product

**[PROVED, internal review]** Suppose two finite based CW complexes have cells
labelled by subsets of a finite set. The closure of each cell is
contained in the union of the basepoint and the cells of its label
or smaller labels, ordered by inclusion. The sublevel at $L$ consists
of the basepoint and cells with labels contained in $L$. We use
reduced integral cellular chains. Maps, chain maps and homotopies
called labelled preserve all sublevels. All non-basepoint cells
may be shifted up by common reduced suspensions, retaining their labels.
We work with non-basepoint cells of dimensions at least three.

For $A,B$ of this kind write $\Pi(A,B)\subset A\wedge B$ for the
CW subcomplex of cell pairs $(x,y)$ of **disjoint** labels, with the
basepoint. Its reduced chains have the corresponding restricted
tensor basis and the usual differential. We give a sufficient
criterion for all classes in $H_k(\Pi(A,B))$ to be spherical when
the first possible reduced homology is in degree $k-2$.
The test uses only the labelled integral differentials. It applies
even when some attaching maps of the factors are unknown.

## 1. Choosing precise cellular models

Let $Y$ be a based labelled CW complex. Suppose a finite free based
labelled chain complex $C$ concentrated in degrees $\ge3$ has a
labelled chain map $a:C\to\widetilde C(Y)$ which is a homology
isomorphism on every sublevel. There is a based labelled CW complex
$Z$ with exactly the chains $C$ and a labelled cellular map
$f:Z\to Y$ with cellular chain map labelled chain homotopic to $a$.
Moreover the attaching map of any $p$-cell $x$ of $Z$ avoids the
open $(p-1)$-cells whose incidence coefficients in $dx$ are zero.

To prove this, induct on dimension. On the $(p-1)$-skeleton assume a
map and labelled chain homotopy
$$
f_\#-a=dh+hd
$$
have been constructed. Work at the label of a proposed $p$-cell $x$,
writing $W$ for the sublevel of the skeleton already constructed and
$Y'$ for the corresponding sublevel of $Y$. The mapping cylinder
pair of $f:W\to Y'$ has zero relative homology in degrees below $p$.
Indeed the chain map on the truncated complex is an isomorphism on
homology through $p-2$ and surjective at $p-1$. Both spaces are
simply connected. Relative Hurewicz, applied successively, represents
any relative $p$-class by a map of a disc and its boundary into this
pair. We use [Hatcher, Theorem 4.32](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

Use the relative cellular mapping cone with differential
$(y,w)\mapsto(dy-f_\#w,-dw)$, oriented so that the connecting
map sends a cycle to $w$. Use the relative cycle
$$
\big(a(x)+h(dx),\,dx\big).
$$
The attaching sphere of a representing disc has cellular chain
exactly $dx$, since $W$ has no $p$-cells. It may be homotoped in $W$
to miss the unwanted open $(p-1)$-cells. In fact, take $W'$ consisting
of its $(p-2)$-skeleton and just those $(p-1)$-cells occurring in
$dx$. The pair $(W,W')$ has no relative cells below $p-1$, and the
relative homotopy class of the sphere is detected by its relative
degree vector by relative Hurewicz. This vector is zero. Extend the
boundary homotopy over the disc in the mapping cylinder. Use cellular
approximation and retract the cylinder to $Y'$ to extend $f$.

For clarity, a map of a disc to $Y'$ whose boundary is $f$ applied
to a map into $W$ represents the relative class by adding the
mapping-cylinder collar along that boundary. On relative cellular
chains this gives the image of the disc followed by the boundary
chain in $W$, in the stated convention. Retraction and addition of
this collar preserve the relative class by the mapping-cylinder
deformation. The disc image thus differs from $a(x)+h(dx)$ only by
a boundary in $Y'$, because the relative mapping cone in degree
$p+1$ has no summand from $W$. This gives $h(x)$ and completes the
induction, one cell at a time within its own sublevel.

This construction applies in particular to any labelled chain
homotopy equivalent model, including one specified by cancellations
and labelled changes of basis. The resulting map is a homotopy
equivalence at each sublevel by Whitehead. In the applications the
maps on chains are labelled chain homotopy equivalences. They stay
such equivalences after pairing with another factor. Indeed tensoring
a map or homotopy with the identity in the other factor preserves the
disjoint-label condition, with the tensor sign for a homotopy in the
second factor. Thus we may use exact cellular models of both factors
in finding sphere representatives. This does not assume that an
algebraic direct sum splits as a wedge of spaces.

## 2. Statement of the test

Set $P=\Pi(A,B)$, $n=k-2\ge3$. Assume

* $\widetilde H_j(P)=0$ for $j<n$ and $H_n(P)$ is free.
* We have integral cycles $z$ representing generators of $H_k(P)$ and
  integral cocycles $c$ representing a basis of $H^n(P)$.

Write $z_{xy}$ and $c_{uv}$ for coordinates in the product basis and
its dual, extending by zero off the disjoint-label pairs. For every
such $z,c$ test both of the following conditions.

1. There is no path of two nonzero differential coefficients from
   a cell in the support of $z$ to a cell in the support of $c$.
   The intervening cell has dimension $k-1$. This tests actual
   incidences before summing paths.
2. For every two cells $x,u$ of $A$ with
   $\deg x=\deg u+2$ and $\lambda(u)\subseteq\lambda(x)$, and likewise
   $y,v$ in $B$, we have the respective identities
   $$
   \sum_y z_{xy}c_{uy}=0,\qquad
   \sum_x z_{xy}c_{xv}=0 .
   \tag{1}
   $$

Then every class in $H_k(P)$ is represented by a sphere map.
The statement also applies after a common increase in the dimensions
of the factors. Even suspension counts preserve every tensor sign.

## 3. Detecting the attaching obstruction

Use the cellular models from §1 and put $K=P^{(k-1)}$. It has
zero reduced homology below $n$ and the same degree-$n$ homology as
$P$. For each $c$ choose a map
$$
f_c:K\longrightarrow S^n
$$
which is constant on the $(n-1)$-skeleton and has degrees $c_{uv}$
on the $n$-cells. Take it constant on every $n$-cell with coefficient
zero. This extends across the $(n+1)$-cells by the cocycle condition,
since the degree of the composite on each attaching sphere is zero.
We specify some choices of these extensions below.

For a $k$-cycle $z$ the sum of the attaching classes of its cells
with coefficients $z_{xy}$ gives $\gamma_z\in\pi_{n+1}(K)$. This
element has zero Hurewicz image by the cycle identity. It suffices
to show $(f_c)_*\gamma_z=0$ for all $c$. Here are the details.
Choose a wedge $W$ of $n$-spheres mapping to $K$ by a basis of
$H_n(K)$, using Hurewicz. Its mapping cylinder pair is $n$-connected.
By relative Hurewicz and exactness, every class of $\pi_{n+1}(K)$
with zero Hurewicz image comes from $\pi_{n+1}(W)$. On $W$ the
product of the maps $f_c$ induces an injection on $\pi_{n+1}$.
In fact each map to $S^n$ on that wedge is determined by its degree
vector. The resulting matrix is unimodular since the degree-$n$
homology is free and the cocycles give a cohomology basis.
The map is homotopic to a homotopy equivalence of wedges followed
by inclusion into the product, whose additional cells start in
dimension $2n$. Thus the claimed tests force $\gamma_z=0$.

The relative group $\pi_k(P^{(k)},K)$ identifies by Hurewicz with
the free group on the $k$-cells. The boundary of the corresponding
relative class of $z$ is precisely $\gamma_z$. Vanishing gives an
absolute sphere map into $P^{(k)}$, representing $z$ in $P$.

## 4. Evaluating the obstruction in a product

Fix $c$. For each $(n+1)$-cell hit by a nonzero differential
coefficient from any of the chosen $z$ supports, its attaching map
misses all the $n$-cells in the support of $c$. Indeed, in a product
a cell of dimension one lower can be met only by lowering one of
the two factor dimensions by one. The missing incidences in that
factor are avoided by §1, so the assertion follows from the
two-step path condition. Choose the extension of $f_c$ constant on
all these $(n+1)$-cells. These choices work for every $z$.

Consider the attaching sphere of a top cell $(x,y)$ in a chosen $z$.
Put $r=\deg x$, $s=\deg y$. On
$$
\partial(D^r\times D^s)
=(\partial D^r\times D^s)\cup(D^r\times\partial D^s)
$$
the map into $K$ uses the two characteristic maps. The model of §1
makes the sphere miss any open $(n+1)$-cell outside those just
treated. An open $n$-cell of bidegree $(r-1,s-1)$ in the support of
$c$ cannot be met either. Meeting it would require both consecutive
factor incidences to be nonzero, giving a two-step path, since all
labels decrease.

It remains to consider bidegrees $(r-2,s)$ and $(r,s-2)$. In the
first case the pair must be $(u,y)$, with
$\lambda(u)\subseteq\lambda(x)$. Whenever this term can occur,
no $(r-1)$-cell having nonzero coefficient in $dx$ has nonzero
incidence at $u$. Otherwise there would be a two-step path with
$y$ fixed. On the union of $A^{(r-2)}$ and these particular
$(r-1)$-cells, projection to the sphere of the cell $u$ is therefore
well-defined. It collapses everything outside that open cell,
using §1 for the attaching maps. The attaching sphere of $x$
lands in this subcomplex. Its projection gives a class
$$
\theta_{xu}\in\pi_{r-1}(S^{r-2})
$$
that depends only on the chosen factor model, $x$ and $u$.
On the product boundary, collapse the second face
$D^r\times\partial D^s$ for this term. The resulting map to
$S^{r-2}\wedge S^s$ is the $s$-fold suspension of that projection,
up to the orientation of the boundary identification. More
explicitly, after the second face is collapsed there is a quotient
$(\partial D^r)_+\wedge S^s$. Choose a point in $\partial D^r$ at
which the projection is based, after homotopy if necessary. Collapsing
the sphere over this point gives $S^{r-1}\wedge S^s$, and the map
from the original boundary has degree $\pm1$ on this sphere by the
product orientation. The term is weighted by $c_{uy}$.
The same construction with the factors exchanged yields suspended
classes from $y,v$.

More explicitly, on the union of the $n$-skeleton and the treated
$(n+1)$-cells, $f_c$ factors through the wedge of the indicated
$n$-spheres followed by maps of degrees $c_{uv}$. Projection to
individual spheres determines a class in degree $n+1$ of this wedge
by the wedge-to-product comparison in §3. Maps of degree $a$ on
$S^n$ act by multiplication by $a$ there. For instance,
[Freudenthal suspension](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369)
puts this group in the stable range. Thus the contributions just
described add in $\pi_{n+1}(S^n)$.

For fixed $x,u$ the suspension count $s=k-r$ and the orientation
sign are independent of the cell $y$ of that dimension. Its total
contribution to $(f_c)_*\gamma_z$ is a fixed class multiplied by
the first sum in (1). The analogous contribution for fixed $y,v$
is multiplied by the second sum. Both are zero. This proves the
test without determining the individual attaching classes.
$\square$

## 5. Verification on algebraic direct sums

The [verification module](../../experiments/verification/four_row_product.py)
applies the test to lists of signed blocks. Pairing distributes over
chain sums, so cycles and cocycles are obtained independently in each
pair of blocks. Paths remain within a single pair. The first identity
in (1) can involve two different blocks in the first factor, provided
the second block is the same copy. The module checks all these
combinations and also the ones with the factors interchanged.
Repeated copies of a given translated block need be listed only once.
If the fixed factor copies are different, each summand of (1) is zero.
If the moving factor copies are different but have the same signed
matrix, the test is identical to the one within that matrix.

For a unit pivot $d_{ij}=a=\pm1$ the contraction uses the quotient
by $j,dj$. Lifting a cycle in the degree of $j$ gives the missing
coefficient $z_j=-a\sum_{v\ne j}d_{iv}z_v$. Pulling a cocycle back
in the degree of $i$ gives $c_i=-a\sum_{u\ne i}d_{uj}c_u$.
In other degrees no correction of these kinds is needed.
The verifier records these formulas, requires a zero final
differential and reconstructs the coordinate bases in reverse
pivot order. It checks the cycle and cocycle equations again
against the original product differential.
