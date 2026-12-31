# Matching number five and the homotopy type in dimension four

**[PROVED, computer-assisted for the second homology input]** Write $P(a,j)=S^j\cup_a D^{j+1}$ for $a>1$.
For any finite graph $G$ of ordinary matching number five, with
parallel edges allowed, the ordinary matching complex $M(G)$ is a
wedge of
$$
 S^2,\qquad P(3,2),\qquad S^3,\qquad P(a,3),\qquad S^4 .
$$
The multiplicities are the ranks and the nontrivial cyclic factors
in the integral homology, with any chosen invariant-factor
decomposition in degree three. In particular this assertion gives
no bound on $a$. The wedge may be empty.

Indeed $M(G)$ has dimension four and is simply connected. The
contractible union of the closed stars of five matching edges contains
the whole one-skeleton. The
[ordinary second homology calculation](second-torsion.md) gives
elementary three-torsion in degree two. The
[suspension result](suspension.md) supplies a comultiplication.
For that step there is also a short argument with a single edge,
given below. The result now follows from the four-dimensional
criterion in §2.

## 1. A direct diagonal compression

Every simply connected nonempty ordinary matching complex $X$
admits a map $X\to X\vee X$ whose two projections are homotopic
to the identity. Choose a graph edge $e$ giving a vertex of $X$.
Order the vertices of $X$ so that all edges incident to the endpoints
of $e$ precede the others. Each simplex uses at most two of the
former vertices. Given barycentric coordinates, partition $[0,1]$
into consecutive intervals of those lengths in the chosen order.
Use twice their intersection lengths with $[0,1/2]$ for the first
map, and twice those with $[1/2,1]$ for the second. These continuous
maps take points into their original faces and are homotopic to the
identity by straight-line interpolation.

If the first image is outside the one-skeleton, at least three of
its intervals have positive length. The second image must then lie
in the closed star of $e$, since its support consists entirely of
edges disjoint from $e$. Thus the pair lands in
$$
 (X^{(1)}\times X)\cup(X\times\operatorname{st}(e)).
$$
The two inclusions $X^{(1)}\to X$ and $\operatorname{st}(e)\to X$
are nullhomotopic, by simple connectivity and contractibility,
respectively. Homotopy extension deforms the two identity maps of
$X$ to maps constant at the same basepoint on the two indicated
subcomplexes. One can use $e$ as the basepoint throughout.
Postcomposing the pair by these deformations gives the desired
map. Hence every product of two positive-degree cohomology classes
vanishes with coefficients in any commutative ring. Indeed the
diagonal is homotopic to a map through the wedge.

## 2. A four-dimensional criterion

Let $X$ be a simply connected finite CW complex of dimension at
most four. Suppose it has a comultiplication as above and
$H_2(X;\mathbb Z)$ is a direct sum of copies of $\mathbb Z$ and
$\mathbb Z/3$. Then $X$ has precisely the wedge type in the
statement.

Replace the three-skeleton by a homotopy equivalent wedge
$$
 Y=W\vee\bigvee_{i=1}^s S^3_i,\qquad
 W=\bigvee S^2\vee\bigvee P(3,2).
$$
This follows by diagonalizing the degree matrix of the three-cell
attachments to a simply connected two-skeleton, as in
[first-homotopy.md](first-homotopy.md). Transport the four-cell
attachments $g_j\colon S^3\to Y$ to this model. Changing the
skeleton by a homotopy equivalence has this effect by homotopy
invariance of the mapping cone. The model still admits the given
comultiplication up to homotopy. We show that for every summand
$R$ of $W$ the coordinate projection $Y\to R$ can be changed on
the free three-spheres so that it extends to $X$.

### Detecting the obstruction

Put $D=\mathbb Z$ for $R=S^2$ and $D=\mathbb F_3$ for $R=P(3,2)$.
Fix the bottom inclusion $i\colon S^2\to R$, and let
$\eta\colon S^3\to S^2$ denote a Hopf map of Hopf invariant one.
Then $\pi_3(R)$ is identified with the additive group of $D$ by
sending $i\eta$ to one. Moreover, for any $u\colon S^3\to R$,
the square of the bottom class in
$H^2(R\cup_u D^4;D)$ has coefficient $[u]\in D$ on the top
cell.

For the sphere this is the classical Hopf invariant. To see the
Moore statement, relative Hurewicz for the two-connected pair
$(P(3,2),S^2)$ identifies
$\pi_3(P(3,2),S^2)$ with $\mathbb Z$, with connecting map to
$\pi_2(S^2)$ equal to multiplication by three up to orientation.
Hence $i_*\colon\pi_3(S^2)\to\pi_3(P(3,2))$ is surjective.
The maps $i$ and $i\circ[-2]$ coincide in $\pi_2$, where $[-2]$
has degree $-2$. Postcomposition on $\pi_3(S^2)$ by a degree-$m$
map multiplies the Hopf invariant by $m^2$, by naturality of
the square on mapping cones. Thus $i\eta=4i\eta$.
For $u=i\circ(l\eta)$ the map of cones
$$
 S^2\cup_{l\eta}D^4\longrightarrow R\cup_uD^4
$$
is the bottom inclusion and has degree one on the relative cell.
The top cellular boundary in the target vanishes, as the attaching
map factors through $S^2$. This map identifies the chosen generators
in degrees two and four over $\mathbb F_3$. Therefore the square has
coefficient $l$ modulo three. In particular $i\eta$ is nonzero
and the identification is proved.

### Extending each projection

Fix $R$ and let $f\colon Y\to R$ be its wedge projection. Put
$\alpha_j=[fg_j]\in D$. Write $m_{ij}$ for the degree of $g_j$
on $S^3_i$. Form the map
$$
 X\longrightarrow R\cup_{(fg_j)_j}\bigcup_j D^4_j
$$
given by $f$ and the identity on each relative cell. Each attaching
map in the target factors up to homotopy through the bottom sphere.
Consequently the target has zero cellular boundary in degree four.
The bottom class extends uniquely in degree two. Its square in
degree four has coordinates $(\alpha_j)_j$, by restricting to
one attached cell at a time. Its pullback to $X$ is zero by
the comultiplication. On degree-four cellular cochains the map is
the identity on coordinates. Every integral degree-four cellular
boundary in $X$ is supported on the free three-spheres, since
the degree-three boundary is injective on the Moore three-cells.
The same degree-four matrix is then reduced over $D$. We conclude
that
$$
              \alpha_j=\sum_i c_i m_{ij}
              \quad\text{for some }c_i\in D.
$$

Modify $f$ on $S^3_i$ to represent $-c_i$ in $\pi_3(R)$.
The change on $[fg_j]$ is exactly $-\sum_i c_i m_{ij}$.
Indeed $Y\to W\times\prod_i S^3_i$ induces an isomorphism on
$\pi_3$ because the added product cells have dimension at least
five. Thus $[g_j]$ is the sum of its $W$ component and its
degree components on the free three-spheres. All obstructions now
vanish, giving a map $X\to R$ inducing the required coordinate on
second homology.

### Assembling the splitting

The quotient $C=X/W$ consists of a wedge of three-spheres with
four-cells attached. Diagonalize the degree matrix as before.
It is a wedge of three-spheres, four-spheres and $P(a,3)$.
Iterate the comultiplication on $X$, using the constructed maps to
each $R$ and the quotient to $C$. This gives a map
$X\to W\vee C$ which is an isomorphism on $H_2$ by construction.
In higher degrees it is an isomorphism by the exact sequence of
$(X,W)$, since $W\to X$ is an isomorphism in degree two and
$W$ has no higher homology. All spaces here are simply connected.
The homological Whitehead theorem proves the claim. $\square$

The argument uses the mod-three square as well as the integral
square. It asserts no corresponding classification for arbitrary
co-H-spaces in higher dimensions or for degree-two groups with
even torsion.
