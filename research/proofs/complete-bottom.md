# The bottom homology of matching complexes of complete graphs

**[PROVED, computer-assisted, internal review]** Let $V$ have $n$ vertices,
$M_V=M(K_V)$, $\nu_n=\lceil(n-4)/3\rceil$, and $F=\mathbb F_3$.
The matching complex $M_V$ has no reduced homology below $\nu_n$.
We calculate the bottom group for every $n\ge12$. The proof identifies
its mod-three representation by elementary spaces of flows. The
[common-kernel proof](complete-cuts.md) below needs no finite rank
inputs for the mod-three dimensions. We retain the original proof
using the two finite dimensions as an independent check.

## Result

Write $b_n=\dim_F\widetilde H_{\nu_n}(M_V;F)$. For $n\ge12$,

$$
\boxed{
 b_n=
 \begin{cases}
  \binom{n-1}{2}+1,& n\equiv0\pmod3,\\
  1,& n\equiv1\pmod3,\\
  3\binom n4-(n-3)\binom n2+2\binom{n-1}2-1,& n\equiv2\pmod3 .
 \end{cases}}
\tag{1}
$$

The integral group is $(\mathbb Z/3)^{b_n}$, with the additional summand
$(\mathbb Z/5)^{233}$ at $n=14$. The elementary 3-group property away
from 14 and the middle line of (1) are prior results. The 14-point
integral structure follows from the [transposition proof](complete-cuts.md)
and the known 5-rank, or the separate [exponent certificate](complete-fourteen.md).

| $n$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $\nu_n$ | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 6 |
| $b_n$ | 56 | 1 | 2,157 | 92 | 1 | 5,475 | 137 | 1 | 11,646 |

The [module calculation](complete-modules.md) splits the two-edge
module equivariantly into two simple Specht modules up to sign.
It gives the full five-element submodule lattice in the one-edge case.
The [internal audit](../reviews/complete-graphs.md) includes a second
calculation of the two finite dimensions without group reduction.

The two polynomial degrees in the nonconstant cases are 2 and 4.
[Jonsson's upper bounds](https://arxiv.org/pdf/1203.5641#page=26)
have degrees 3 and 6. For a comparison of parameters and limits
of the literature search see [the source notes](../../docs/complete-graphs.md).
In particular, [Karasuma's December 2026 preprint](https://doi.org/10.5281/zenodo.25630166)
already implies stable cut injectivity and contains closely related
flow spaces. Its methods are independent of the finite-base proof here.

## Conventions and known inputs

A graph edge $ab$ is an unordered pair. Augmented simplicial chains are
graded by size, so that $k$ edges give degree $k-1$. The join $*$ of
chains on disjoint vertex sets concatenates ordered lists of edges.
It descends to a product on reduced homology because the boundary is
a derivation for the size grading. Let $\rho_e$ select faces containing
$e$, bring that edge to the front with its orientation sign and delete
it. Send the other faces to zero. This is a degree-lowering map on
homology since $\rho_e\partial=-\partial\rho_e$. Its target is the
matching complex on the vertices outside $e$. Two such projections
on disjoint edges anticommute.

Write $\gamma(a,b,c)=ab-bc$ and $\gamma_R$ for a product of these
zero-cycles on an ordered list $R$ of triples. The order within a triple
matters. We use the following facts.

1. [Shareshian and Wachs, Theorem 1.1](https://arxiv.org/pdf/math/0409054#page=3)
   gives the connectivity bound. Consequently a generating family for
   integral bottom homology generates over $F$ as well, by universal
   coefficients. Their [Lemma 2.5](https://arxiv.org/pdf/math/0409054#page=16)
   gives generation by products of $s$ triples on $3s$ or $3s+1$ vertices.
   For $3s+5$ vertices their [Lemma 4.1](https://arxiv.org/pdf/math/0409054#page=18)
   gives generation by a pentagon factor times $s$ triples, using
   [the Petersen graph argument](complete-fourteen.md) to put the
   five-vertex factor in this form.
2. For $|W|=3s+1$ with $s\ge2$, fix the sign coordinate
   $\delta_W:\widetilde H_{s-1}(M_W;F)\to\det(W)$ by

   $$
   \delta_W(\gamma_R)=(\text{vertices of }R\text{ in order})\wedge d,
   $$

   with $d$ the unused vertex. Here $\det(W)=\bigwedge^{|W|}F^W$.
   This is well-defined and is an isomorphism by
   [Bouc's theorem](https://arxiv.org/pdf/1203.5641#page=13)
   and generation. Indeed a transposition exchanging the outer vertices
   of the first triple acts by $-1$ on the one-dimensional space, hence
   every transposition does. See the [sign argument](grid-area.md).
3. For the alternative finite-base proof only, we use the dimensions $b_{12}=56$ and $b_{14}=2157$,
   reproduced in the [character calculation](../lemmas/complete-ranks.md).
   They also follow from the published finite results there.
4. [Shareshian and Wachs, Theorem 1.6](https://arxiv.org/pdf/math/0409054#page=4)
   identifies integral bottom homology as elementary abelian of exponent
   three for $n\ge12$ other than 14. Thus (1) determines those integral
   groups without any assumption about higher homology.

A directed edge $[a,b]$ denotes the graph chain with coefficient $1$ on
$(a,b)$, coefficient $-1$ on $(b,a)$ and zero elsewhere. The divergence
of a flow at $a$ is the sum of coefficients on edges directed out of $a$.
Write $Z(V)$ for the space of flows with zero divergence. It has dimension
$\binom{n-1}{2}$. It is generated by the triangle boundaries
$T_{abc}=[a,b]+[b,c]+[c,a]$, with the orientation signs and the
tetrahedron relations. This is exactness of the simplex chain complex.

Throughout, fix an ordering of $V$ to write determinants as scalars.
Each unspecialized map below is natural for bijections, with the
determinant factor in the target. No assertion requires a splitting
of a representation into irreducible summands in characteristic three.

## Direct route without the two rank inputs

The [transposition-sum argument](complete-cuts.md) proves that
over $F$ the cuts $\rho_e$ are jointly injective in the bottom
degree at $n=3s\ge12$, and in **every** degree for $n\equiv2\bmod3$.
Thus (2) below is injective since each $\delta$ in (2) is an
isomorphism. For (4), first cut from $3r+5$ vertices to $3(r+1)$
and then to $3r+1$. The first and second cuts are both jointly
injective, and the remaining sign coordinates are isomorphisms.
This proves injectivity of (4) directly. Read the two image
calculations below to obtain the isomorphisms and (1). In this
route the arguments beginning with local comparison on twelve
vertices and with lifting from fourteen vertices can be omitted.

## One edge, $n=3s\ge12$

Let $W_1(V)$ consist of graph flows whose divergence is constant on $V$.
There is an isomorphism of $S_V$-modules

$$
\theta:\widetilde H_{s-1}(M_V;F)\longrightarrow\det(V)\otimes W_1(V),
\qquad
\theta(z)(a,b)=(-1)^{s-1}a\wedge b\wedge
\delta_{V-\{a,b\}}(\rho_{ab}z).
\tag{2}
$$

**Image.** Multiply each product $\gamma_R$ by the sign of its
concatenated vertex list relative to the fixed ordering. Call the
result $g_R$. Permuting whole triples leaves $g_R$ unchanged. Swapping
two triple factors contributes a minus sign to the matching orientation
and another minus sign to the vertex list. Thus common whole triples
can always be moved to the end. We have

$$
\theta(g_R)=\sum_{(a,b,c)\in R}\big([a,b]-[b,c]\big).
\tag{3}
$$

Indeed if there are $i$ preceding triples, selecting the first edge of
this triple contributes $(-1)^i$. Moving its two vertices to the front
is even. Moving the unused vertex behind the remaining triples gives
$(-1)^{s-1-i}$. These signs cancel the prefactor of (2). For the second
edge use the even cyclic permutation of the three vertices and the
negative coefficient. The divergence on each triple is $(1,-2,1)$,
which equals $(1,1,1)$ in $F$. Thus these generators have constant
divergence one. Subtracting the product with $(a,b,c)$ replaced by
$(b,c,a)$ gives a class mapping to $T_{abc}$, since $-2=1$.
The image contains $Z(V)$ and a flow of divergence one. This proves
surjectivity and $\dim W_1(V)=\binom{n-1}2+1$. At $n=12$ it proves
injectivity as well, by the dimension input.

**Local comparison.** Suppose $S$ is a 12-set and the other vertices
are a fixed ordered list $Q$ of triples. Choose the orientation of $S$
so that its concatenation with $Q$ gives the orientation of $V$.
Then joining a normalized local product with $\gamma_Q$ gives the
normalized global one. Its coordinates on edges of $S$ are exactly
the local coordinates by (3). Thus any linear relation between these
restricted coordinates implies the corresponding relation in global
homology. Indeed the relation holds in local homology by injectivity
at 12, and can then be joined with $\gamma_Q$. The common outside
product is essential in this argument.

**Injectivity.** The lift of $T_{abc}$ by the rotation difference
above is independent of the other triples. Any change of their ordered
list is a sequence of transpositions of vertices. One transposition
touches at most two background triples. The distinguished triple and
the affected ones occupy at most nine vertices. Add unchanged whole
triples to make a 12-set. The two rotation differences have the same
coordinates there, so local comparison applies.

The lifts respect orientation and the tetrahedron relations. Choose
a common 12-set containing the at most four vertices of each relation
and complete all products using the same outside list. Use local
comparison again. We obtain a section of $\theta$ on $Z(V)$.

Finally, any two normalized products can be connected by transpositions
affecting at most two triples at a time. At one step the change in (3)
is a circulation on the affected vertices, a sum of triangles there.
Lift those triangles using a common 12-set containing the affected
triples and a common list outside. The local comparison proves the
same equality for the difference of products in homology. Hence all
normalized products agree modulo the section of $Z(V)$. They generate,
so the source has dimension at most $\dim Z(V)+1$. This proves (2).

## Two edges, $n=3r+5\ge14$

Let $W_2(V)$ consist of arrays $d(e,f)$ on directed graph edges
with the following properties.

* Reversing either edge negates the value, as does exchanging the edges.
* The value is zero when the two edges share a vertex.
* The row $d(e,-)$ has constant divergence $\mu_d(e)$ at every vertex
  outside $e$.

The flow $\mu_d$ is necessarily a circulation. Write $b_v$ for its
divergence at $v$. For distinct $v,w$, sum $d((v,u),(w,x))$ over
$u,x$ in both orders, interpreting terms involving loops as zero.
This gives
$b_v-\mu_d(v,w)=-b_w-\mu_d(v,w)$.
Thus $b_v=-b_w$ whenever $v\ne w$. There are at least three vertices
and two is invertible, so $b_v=0$ for every vertex. The kernel of
$d\mapsto\mu_d$ is the space $D(V)$ of
[skew 2-cycles](../lemmas/skew-cycles.md).

We claim an isomorphism of $S_V$-modules

$$
\lambda:H=\widetilde H_{r+1}(M_V;F)
        \longrightarrow\det(V)\otimes W_2(V).
\tag{4}
$$

**Coordinates.** For disjoint directed edges $e=(u,v), f=(a,b)$ put

$$
\begin{aligned}
\lambda(z)(e,f)&=-u\wedge v\wedge a\wedge b\wedge
  \delta_{V-\{u,v,a,b\}}\big(\rho_f\rho_e z\big),\\
\eta(z)(e)&=u\wedge\delta_{V-\{u\}}\big((j_v)_*\rho_e z\big),
\end{aligned}
$$

where $j_v$ restores $v$ by inclusion into the larger complete graph.
Extend $\lambda$ by zero on pairs sharing a vertex. The projections
anticommute and exchanging two blocks of two vertices is even. Thus
the required signs hold for $\lambda$. We have

$$
\sum_x\lambda(z)(e,(w,x))=\eta(z)(e)\qquad(w\notin e).
\tag{5}
$$

To check (5), expand $\rho_e z$ on the remaining $3(r+1)$ vertices
in products of triples. For each product put the triple containing $w$
first, retaining any reordering sign in the coefficient. For
$\gamma(a,b,c)*\gamma_R$ the determinant in $\eta$ has list
$(u,a,b,c,R,v)$. On selecting $ab$ the list in $\lambda$ is
$(u,v,a,b,R,c)$. The sign difference is $(-1)^{3(r+1)+3r}=-1$,
cancelled by the initial minus sign. Selecting $bc$ has the opposite
coefficient. Hence the whole row on such a product is its $\eta$
coefficient times the sum of the flows $[a,b]-[b,c]$ over its triples.
Their divergence is one. This proves (5), so $\lambda$ takes values
in the stated space and $\mu_{\lambda(z)}=\eta(z)$.

**Pentagon classes.** Let $P$ be an oriented pentagon in the complete
graph and let $p(P)$ be its matching cycle as in the
[integral proof](complete-fourteen.md). For any ordered triple list
$R$ covering its complement, $\eta(p(P)*\gamma_R)$ is a nonzero scalar
multiple of the graph circulation $P$. In fact selecting any pentagon
edge from $p(P)$ gives, up to sign, a difference of the two remaining
edges disjoint from it, a single triple factor. This produces a nonzero
determinant. Selecting an edge of a background triple instead leaves its
third vertex unused. Together with the vertex restored by $j_v$ it gives
a disjoint edge coning off the projected cycle. The flow is therefore
supported on $P$, and is a circulation by (5). This proves the assertion.
Let $Y(P;R)$ denote the scalar multiple normalized by
$\eta(Y(P;R))=P$ after fixing the vertex orientation.
Reordering the background triples changes the unnormalized join only
by a sign, which disappears upon normalization.

Oriented pentagons span $Z(V)$ even on five vertices. Indeed, suppose
a linear functional vanishes on all pentagons. Subtract the pentagons
$(i,j,k,l,s)$ and $(i,k,j,l,s)$ on five distinct vertices. The functional
vanishes on $T_{ijk}+T_{jkl}$. For fixed $j,k$ the evaluations on
$T_{ijk}$ for any two distinct remaining choices of $i$ therefore sum
to zero. There are at least three choices. Since two is invertible all
evaluations vanish. Triangles generate, proving the spanning assertion.
In particular $\eta$ is onto.

**Rotating a background triple.** For a triple $U=(a,b,c)$ disjoint
from $P$, consider the difference

$$
L(P,U;R)=Y(P;U,R)-Y(P;(b,c,a),R)
$$

where $R$ covers the remaining vertices. Then

$$
\lambda(L(P,U;R))=P\wedge T_{abc}.
\tag{6}
$$

Here $P\wedge T$ has entries $P(e)T(f)-T(e)P(f)$. For $e$ on the
pentagon, the row calculation proving (5) gives the assertion. In
that calculation the residual product has one triple from $P$ and all
the background triples. Rotating $U$ changes the sum of its flows by
$T_{abc}$, leaving the normalizing coefficient $P(e)$ fixed. For two
edges outside the pentagon there is no contribution. Either at least
one is absent, or two separate triples have been hit, leaving two
unused vertices and therefore a cone. Skew symmetry gives the other
rows. This proves (6).

Write $L\subset H$ for the span of these differences. By the
[presentation of skew 2-cycles](../lemmas/skew-cycles.md) the image
$\lambda(L)$ is $D(V)$, suppressing the determinant factor. Indeed
express the first triangle of a disjoint pair by pentagons on its
three points and two additional points avoiding the second triangle.
Then use (6) on each term. This proves that $\lambda$ is onto, since
$\eta$ is onto and $D(V)$ is the kernel of row divergence. It also gives

$$
\dim W_2(V)=\dim D(V)+\dim Z(V)
=3\binom n4-(n-3)\binom n2+2\binom{n-1}2-1.
$$

At $n=14$ this is 2,157. The finite dimension input proves (4) at
14, and also $\ker\eta=L$ there. Neither conclusion yet uses an
injectivity assertion for larger sets.

## Lifting relations from fourteen vertices

Let $S$ be a 14-subset and let $Q$ be a list of $q$ triples covering
$V-S$. Give $S$ the vertex orientation for which concatenation with
$Q$ gives the chosen orientation of $V$. The map

$$
J_Q:H(S)\longrightarrow H(V),\qquad
J_Q(z)=(-1)^q z*\gamma_Q
$$

has two useful properties.

1. Both $\lambda$ on edge pairs in $S$ and $\eta$ on edges in $S$
   recover the corresponding local coordinates of $z$.
2. It sends normalized pentagon products to the global normalized ones
   with $Q$ appended, and local rotation differences to global ones.

For the first assertion, the selected edges are all in the first
factor, so projection introduces no sign from $Q$. After projection,
expand the local class in triple products with one spare vertex, using
the generating theorem in the sign-coordinate space. Appending $Q$
moves this spare vertex across $3q$ places in the determinant, giving
precisely the sign cancelled by $(-1)^q$. This applies also to the
projection with a vertex restored. For the second assertion use the
first on a pentagon edge, together with the support of $\eta$ already
proved.

Two consequences will be used only for expressions with **one common
outside product**. If the restricted $\lambda$ coordinates vanish, the
local expression is zero by the 14-vertex isomorphism, so the joined
expression is zero. If just the restricted $\eta$ coordinates vanish,
the local expression belongs to the local rotation span, hence the
joined expression belongs to $L$. The latter uses $\ker\eta=L$ only
at 14.

### Injectivity on $L$

Construct a lift of $T\wedge U$ for each pair of disjoint oriented
triangles, now writing $U$ also for its cyclically ordered triple.
Choose two more vertices disjoint from both triangles. Express $T$
by pentagons on its three vertices and the two new ones. Replace each
$P\wedge U$ by (6), using the same list on the remaining $n-8$ vertices.

The result depends only on the oriented triangle pair. All comparisons
below use a 14-set containing the indicated data and a fixed list of
triples outside that set.

* With the eight vertices fixed, changing the expression in pentagons
  gives equal $\lambda$ images. With a fixed remaining list add two of
  its triples to obtain the 14-set and apply the first consequence.
* Changing the remaining list is generated by transposing two entries.
  At most two triples are affected. Together with the eight points
  these use at most fourteen. Pad by unchanged triples where necessary.
* Change one auxiliary vertex by exchanging it with an entry of one
  of the remaining triples. The old eight points plus that triple
  occupy eleven vertices. Add one more unchanged triple. This proves
  independence of the auxiliary pair, since one-point replacements
  connect all choices.
* For an orientation change or a swap of the triangles choose the same
  auxiliary vertices on both sides and the same remaining list.
  Each sign relation lifts by exactly the same comparison.

For each relation in the presentation of $D(V)$, choose a 14-set
containing its support of at most seven vertices. Use auxiliary points
and all local completions inside it, with a common outside product.
The relation of $\lambda$ images lifts by the first consequence.
This defines a linear section $D(V)\to L$. It spans $L$. In fact,
decompose the pentagon of any single difference (6) into triangles on
its five vertices. For each triangle use the other two of those five
vertices as auxiliaries and keep the background fixed. The equality of
the lifted sum with the original difference is tested inside fourteen
vertices. Thus $\lambda:L\to D(V)$ is bijective.

### The quotient $H/L$

For fixed $P$ all $Y(P;R)$ agree modulo $L$. Change two entries of the
ordered triple list at a time by transposition. The pentagon and the
affected triples use at most eleven vertices. Pad by unchanged triples
to fourteen. The $\eta$ images agree there, so the second consequence
gives equality modulo $L$.

Now lift a triangle to $H/L$ by expressing it as pentagons with two
auxiliary vertices, then using these well-defined pentagon classes.
For any two choices of the auxiliary pair and of the expression,
the union uses at most seven vertices. Choose a 14-set containing it
and evaluate each pentagon with one common outside list. The second
consequence proves equality in the quotient. The orientation and
tetrahedron relations lift by choosing one such 14-set for each
relation and choosing all auxiliaries inside it. This gives a section
$Z(V)\to H/L$. It spans because every pentagon is a sum of triangles
on its own vertices, and this equality lifts by the same argument.

The map induced by $\eta$ on $H/L$ is therefore bijective. Any class
killed by $\lambda$ first lies in $L$ by (5), and is then zero by
injectivity on $L$. This proves (4) in all lengths, and completes
the proof of (1). $\square$

**Scope.** These statements determine the bottom homology and the
mod-three module by explicit equivariant isomorphisms. They do not
classify the higher groups, the 5-primary representation at 14, or
the homotopy types of complete-graph matching complexes.
