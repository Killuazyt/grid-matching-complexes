# Four-row homotopy types through twelve columns

**[PARTIAL, computer-assisted]** For $1\le n\le12$ the ordinary
four-row complex $X_n$ is a wedge of spheres with multiplicities in
the [integral table](../../experiments/results/four-row-ranks.csv).
The argument below uses a geometric splitting in addition to the
table. The entry for $n=13$ is a homology calculation only.

**Two consecutive dimensions.** Let $Z$ be a simply connected CW
complex with free reduced integral homology in dimensions $r,r+1$
only, where $r\ge2$ and the ranks are finite. Hurewicz implies
$(r-1)$-connectivity, so homology in degree $r$ is represented by a
map $f:B\to Z$ from a wedge of $r$-spheres inducing an isomorphism
in that degree. Take the mapping cylinder pair $(D_f,B)$. Its
integral homology sequence gives vanishing through $r$ and an
isomorphism $H_{r+1}(D_f)\to H_{r+1}(D_f,B)$. Both spaces are simply
connected. Relative Hurewicz therefore gives $r$-connectivity of
the pair and an isomorphism in degree $r+1$ from relative homotopy
to relative homology. The boundary into $\pi_r(B)$ vanishes since
$\pi_r(B)\to\pi_r(D_f)$ is an isomorphism by absolute Hurewicz.
Thus every class in $H_{r+1}(Z)$ also has a sphere representative.
Choose bases and take the wedge of both sets of maps. Homological
Whitehead gives a homotopy equivalence. This proof includes the
cases of zero ranks. See [Hatcher, §4.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

**Application.** For $n=1$ the complex of the path on four vertices
is an edge and an isolated point. For $n\ge2$ the
[link estimate](four-row-support.md) implies simple connectivity.
The [direct integer calculation](../../experiments/verification/check_four_row_table.py)
certifies freeness in the indicated range of lengths. At
$n=2,3,4,5,6,7,8,9,11$ the support has at most two consecutive
dimensions and the preceding argument applies immediately.

At $n=10,12$ there are three dimensions. Apply Corollary 2 of the
[geometric splitting](four-row-splitting.md) with edgeless tail.
The $8$ and $13$ spheres split off there have dimensions $14$ and
$17$ respectively. They account for the whole top group by the
[even top-rank theorem](four-row-top.md). The remaining summand is
simply connected since it is a homotopy retract, and has free homology
in the two lower dimensions. Apply the same argument to it. $\square$

Length 13 requires additional information. We now have both
[the top sphere maps](four-row-top-spheres.md) and a separate
[Steenrod square test](four-row-sq2.md) there. The
[geometric pair argument](four-row-geometric-pairs.md) extends
the classification to twenty columns.
