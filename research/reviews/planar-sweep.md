# Diagram checks for two integral retractions

This internal mathematical review concerns the [planar sweep](../proofs/planar-path-retracts.md)
and the [straight cylinder](../proofs/four-row-straight-integral.md).
An earlier argument used localizations at two and three and a
finite calculation. The current proof uses the integral module
throughout. In this first check write $\Lambda=T$ for the coefficient
ring spectrum and use the universal square before tensoring.

## 1. Arrow maps and the universal model

1. Adding an edge gives (2) on the indicated upper face. This follows
   by taking the suspension-spectrum cofibers of the augmentation maps
   in the cone attachment pushout, including an empty cone base.
   Extending the source by zero is left Kan extension from an upper set,
   so adjunction applies to the entire mapping space. Objectwise
   nullity without the other bits would be insufficient.
2. With $Q=(0\to\Lambda)$ and $J=(\Lambda\xrightarrow{1}\Lambda)$,
   maps from $Q$ and $J$ are given by evaluation at endpoint one and
   endpoint zero respectively. In particular
   $\operatorname{Map}(Q,L)$ and $\operatorname{Map}(J,\Sigma Q)$
   are zero **spectra**. Restricting to the components of each relevant
   square loses no homotopy choice. For $L\to\Sigma Q$, apply
   $\operatorname{Map}(-,\Sigma Q)$ to the triangle of $j$. Its
   generator is $\ell$. Here base change to integral chains is an isomorphism on $\pi_0 T$.
3. The formula for $D_Y$ is a finite pushout of exact functors and is
   linear over the coefficient module category. On the universal pair
   $Q\to J$ its values are $A\to B$. With $W=(Q\to J)$,
   $D_W(U\to V)$ has endpoints $U,V$ and the original arrow.
   Distributing a tensor through a pushout gives
   $D_YD_{HW}\simeq D_{HY}$ naturally. These identifications work
   in every category of diagrams by pointwise evaluation. Consequently
   the universal calculation yields homotopies in all earlier indices.
4. In $L=J\oplus sQ$, $d(sx)=jx-s(dx)$. For horizontal cofibers
   the coefficient of the second suspended copy is $b-1$ because
   $d(s(jx)+(b-1)s'x)=bkjx-s(jdx)-(b-1)s'dx$.
   Projection of $\operatorname{Cone}(k)$ to $s'Q$ is an equivalence.
   The vertical calculation has coefficient $1-b$ and projects
   $\operatorname{Cone}(bk)$ to $s'Q$. Its kernel is the cone of the
   unit $b$ on $J$. Multiplication on the target by $b$ therefore
   gives the arrow $\ell$ and the cofiber map $(k,b\ell)$.
5. For the triple $x,y,z$, reading the first square as an arrow in
   $x$ between $y$-arrows gives target $B\xrightarrow{bg}C$.
   Identify it by $(1,b^{-1})$ with $HY'$. At $y=0$ the $x$ map of
   $z$-arrows is now $u_{b^{-1}}(Y')$. The next identification at
   $x=1$ only rescales the last corner of the $y,z$ square and leaves
   this middle object unchanged. Hence the second arrow really is
   $u_{b^{-1}}(HY')$ with the compatible source. Their composite is
   null in the category of the other bits by the cofiber calculation.
   Each further expansion is exact in those other indices.

## 2. integral coefficient model

Let $T=\mathbb S[\mathbb Z]$, with generator $t$, put
$p=1+t+t^2$ and $M=\operatorname{cofib}(p:T\to T)$. Multiplication
by the monic Laurent polynomial is injective on $\pi_i T$ for every
$i$ by the highest occupied exponent. The quotient has coefficient
basis $1,t$ over $\pi_i\mathbb S$. Thus the underlying spectrum of
$M$ is a wedge of two spheres, with $\pi_1 M=(\mathbb Z/2)^2$.
The map $p_M$ restricts to zero on the bottom $T$, hence factors
through a map $\Sigma T\to M$. This proves $2p_M=0$ in
$[M,M]_T$. A computation in ordinary homology alone would leave
this possible obstruction unresolved.

The argument with $R=\mathbb S[C_3]$ also works. Take
$a=t-1$, model $R$ by the cofiber of $ap$ on $T$, and use the
squares $(1,a)$ and $(a,1)$ on the corresponding arrows. Choose
the second square's homotopy to be the commutation of $a$ with $p$.
Their composite on $M$ is then $a_M$. Multiplication by $ap$ on
$R$ vanishes as an $R$-module map, whence $a_M^2p_M=0$.
Since $p$ kills $\pi_1 M$, the preceding factorization gives
$p_M^2=0$, and $a^2=p-3t$ gives $3p_M=0$.

For the arrow argument first define the universal square over $T$
with $b=-t$. Only after tensoring it with $M$ impose
$b(1-b)=1$ and $b-1=b^2$. The mapping spectra from $M\otimes Q$
to $M\otimes L$ and from $M\otimes J$ to $\Sigma M\otimes Q$
still vanish by the same endpoint argument. The universal integer
coefficients of the cofiber maps can be computed **before** tensoring,
where the relevant endomorphism group is $\pi_0T$. Then use $p_M=0$
as a map of $T$-modules. The functor $D_L$ transports these
homotopies to arrows $M\otimes L$ with additional diagram indices.
All required arrows retain this form, since rotations, pushouts
and the universal square construction commute with tensor by $M$.
This avoids claiming either that $M$ is a commutative algebra or
that ordinary chains detect every endomorphism of $M$.

## 3. Further review of the planar path retraction theorem

The integral coefficient object and its two square identities are
reviewed above in §§1–2. The all-integral formulation in the path proof
passes the same tests. There are two additional points for the
general sweep. Both orders of the consecutive bits must yield
cofiber sequences, and the choices made for successive path edges
must recover the prescribed path inclusion.

For the other route through a triple, transpose on both $x$ faces
with $v=u_{b^{-1}}$. The first arrow is $v(Y_0)$. The second
arrow is $Hv(Y_0)$ by naturality of transposition. Property 2
identifies it with $b^{-1}v(HY_0)$. Scaling the terminal object by
a unit preserves the cofiber sequence. All further indices retain
this statement by exactness. The formula for taking a fiber in
any one bit follows by taking the zero face of the twice rotated
bit and desuspending. It uses the specified $E_0$ convention when
only one index is left.

The visibility theorem used by the sweep is precisely Theorem 3
on p. 331 of [Tamassia and Tollis (1986)](https://link.springer.com/content/pdf/10.1007/BF02187705.pdf#page=11).
Its weak visibility representation permits the proposed sweep.
At every vertical edge all intermediate bars are absent at that
abscissa, so the endpoints are consecutive even if several
events share an abscissa. Insertion first and removal last treats
the closed endpoints of bars correctly.

The source restricted to the specified path subgraph is natural
under all operations. In particular at a step with the new leaf
unused in this subgraph, it is constant in $y$ and hence is the
left Kan extension of its $y=0$ arrow $U\to V$. This remains true
when there are unrelated edges at that leaf in the full source.
The chosen cofiber sequence $A\to B\to C$ equips the retraction
with the needed homotopy. Its restriction to the smaller source
at $11$ is canonically the map
$\operatorname{cofib}(U\to V)\to\operatorname{cofib}(A\to B)\to C$
for that choice. The identification is an assertion in the
remaining diagram category, by the same left Kan extension.
This verifies (6) with the specified compatibility.

Initially both endpoints of a new path edge are unused by the
smaller source. Using its first leaf as $x$, then evaluating at
$x=1$ and taking the fiber in the center $y$ recovers the source
of the old arrow. This is $\operatorname{fib}(Hg)\simeq
\operatorname{dom}(g)$ for any arrow $g$. At the second path edge,
use the center as $x$. Evaluating at $11$ replaces the old fiber
by its suspension, preserving equivalence. Every forgotten path
vertex has already seen all its path edges and is evaluated at one.
A newly inserted bit is always prescribed zero. Other edges preserve
the restricted map by the retraction property. The total fibers
commute with these operations in the unrelated indices by exactness.
For removal of the extra vertex, each completed path has contributed
three to the count of forgotten or one-fixed vertices, each active
one-edge path contributes one, and no other vertex contributes.
Consequently $s+a=3u+v$. The extra arrow is
$\Sigma^{-v}H^{3(u+v)}Y_*$, an equivalence. This proves the
claimed induction including the case with an extra vertex.

At the end the two underlying copies of the sphere spectrum allow
projection and inclusion of one summand around the inverse composite.
The perfect-matching collapses for even order use distinct free faces,
since the two uncovered vertices specify the unique potential
extending edge. For $m=3,4$ the resulting upper dimension can be
exactly $2(m-1)-1$, within the surjective range of Freudenthal.
A restriction of degree one to the path sphere can be made into the
identity by homotopy extension. In the two smaller cases the direct
arguments with components and integral first cohomology apply.
The general wedge addendum is valid with its stated connectivity
hypothesis. For the cycle extension the selected edge quotients are
homotopy equivalences on the prescribed subgraph because deleting
one edge from the cycle gives the contractible path factor.
The residual graph has the required number of path triples.
The zero-dimensional case $r=1$ with no other factors amounts to a
bijection on two contractible components. The $2\times4$ rectangle
itself needs no other factors, so the rectangular corollary also
covers this endpoint.

## 4. The six-cycle and the cylinder

For the [straight closure](../proofs/four-row-straight-integral.md),
at closure of the six-cycle the last two bits are $b_2,b_1$.
The four ones give $H^4(M\to M)$, i.e. an arrow from
$\Sigma M$ to zero. In the source, allowing only one endpoint
gives the matching complex of $P_5$, a tree. Both routes out of
the cofiber are therefore evaluated by one and the same
equivalence on the suspended $00$ object with coefficients $1,b$.
The square uses the compatible nullhomotopies from the universal
calculation. Taking two arbitrarily chosen nullhomotopies on a
zero diagonal would not suffice. After forgetting the module
the two columns form an integral basis, since $b=-t$.

The intermediate $b_2$ is inserted early to handle the chord
$a_2b_2$, and remains unused by the smaller source until the
last advance. After the six-cycle the sweep forgets only vertices
with no outstanding edges. For $n=4$ there is just one forward
step in the first pair of rows. The retained $b_n,b_1$, then
$c_n,c_1$, permit the nested closing edges. The cycle contributes
six to the count used for the optional isolated vertex, a multiple
of three. The final Freudenthal inequality is sharp at $q=1$.
The rank two assertion depends on the separately checked
[cyclic bottom calculation](../proofs/four-row-cyclic-bottom.md).
The retraction is independent of that rank calculation.
