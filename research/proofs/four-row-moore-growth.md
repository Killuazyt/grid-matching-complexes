# Exponential growth of three-torsion at sixteen seams

**[PROVED, computer-assisted]** See [Sections 19–20, pp. 47–54](../../output/pdf/four-row-closures.pdf),
[full proof of the geometric assertion](../../paper/four/moore.tex),
[upper bound](../../paper/four/torsion.tex), [density](../../paper/four/density.tex)
and [review](../reviews/four-row-closures.md).

Take the four-row open grid of length $n\ge3$. A word $\sigma$
lists the rows of the first column joined to rows 1 through 4
of the last. All four joining edges are added. Let $Y_\sigma$
be its ordinary matching complex. The following list has sixteen words.

~~~text
1243 1324 1342 1423 2134 2314 2413 2431
3124 3142 3241 3421 4132 4213 4231 4312
~~~

## One calculation with seven columns

Join a three-column strip to a four-column strip by $\sigma$
at their facing ends. Keep the two other ends open. This is a
graph on 28 vertices with 45 edges. Its matching complex is a
wedge of spheres in dimensions eight and nine, with one extra
$M(3,8)=S^8\cup_3 e^9$ precisely for the sixteen words above.
This is the **complete** criterion for this seven-column test
only. See [the direct calculation](../../experiments/verification/check_four_row_seam_moore.py)
and [the projection calculation](../reviews/seam_moore.py).
The integral group determines this homotopy type by simple
connectivity, Hurewicz and the surjection one degree higher.

## How the example survives

For a strip of even length $2m\ge8$ one can prescribe a maximal
matching with coefficient one up to sign in each basis sphere at
the top. Each matching occupies both end columns, and belongs to
no other basis sphere. The deleted facets therefore have null
attaching maps in a common complement, using the punctured
basis spheres. This yields $F_{m+1}$ simultaneous copies of
$\Sigma^{3m}M(H)$ on adjoining a disjoint graph $H$ and allowing
arbitrary new edges incident to one or both end columns of the
strip. Here $F_0=0,F_1=1$.

For odd $n=2m+1\ge15$ use the seven-column graph as $H$ and the
remaining $2(m-3)$ columns as the strip. This gives at least
$F_{m-2}$ copies of $M(3,3m-1)$. For $n\ge16$ a separate,
simultaneous construction uses eight of the remaining columns
as the two-ended strip, followed by the
[one-sided attachment theorem](four-row-returns.md).
In every size $k=(3n-d)/2$ with $d\ge3$ this supplies
$5c_{n-15,d-3}$ copies of $M(3,k-1)$, using zero if $k$ is
not integral. Summing these counts over $d$ gives growth
asymptotic to $C\lambda^n$ with $C>0$ and
$2.28499<\lambda<2.28501$ by the [return estimate](four-row-growth.md).
The two constructions need not be disjoint.

## The full integral multiplicity

Count only elementary divisors of exact order three. Let $\mu$
denote that count in reduced integral degree $k-1$. At fixed
$d\ge3$ and $n=2m+(d\bmod2)$,
$$
              \mu\sim C_{\sigma,d}\,m^{d-3}\varphi^m,
         \qquad C_{\sigma,d}>0,\quad \varphi=(1+\sqrt5)/2.
$$
The upper estimate uses a separate series for each prime-power
threshold in the integral Künneth formula. Taking the difference
of consecutive thresholds removes higher exponents.

For the wider range $3\le d=o(N^{2/3})$ with $N=(n-d)/2$,
let $\beta$ be the mod-three rank **before** closing the strip.
There is a constant $h_\sigma\ge\varphi^{-2}$ such that
$$
 \frac{\mu}{\beta}\sim h_\sigma
 \frac{d(d-1)(d-2)}{((20+11\sqrt5)N)^3}.
$$
This is unconditional within the stated range. The formula for
$d=o(N)$ also has a term depending on possible order-three
elementary divisors of unmodified four-row strips. The existence
of torsion there remains open. The straight and reversed closures
do not pass the seven-column test, even though the latter has
[other sources of torsion](four-row-nine.md).
