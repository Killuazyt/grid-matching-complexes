# The least planar order for torsion

**[PROVED, computer-assisted]** Let $G$ be a simple planar graph with
at most twelve vertices. Its ordinary matching complex has torsion
in integral homology if and only if $G$ is the graph $I$ of the
icosahedron. For loopless planar multigraphs in this range the
criterion is that the simplification is $I$. In every positive
case the total torsion subgroup is $\mathbb Z/3$ in dimension three.

In the class of simple 3-connected planar cubic graphs the least
order is 16 with a unique extremal graph. In the corresponding
quartic class the least order is 18 with two extremal graphs.
The [four small examples](planar-torsion.md) have independent
checks on all faces, rotation lists and full homotopy types. That
note gives the background in the work of Bayer, Jelić Milutinović
and Vega and in [Xu, Corollary 5.2](https://doi.org/10.5281/zenodo.23437631).
Here we prove minimality and uniqueness claims.

## 1. Exhaustive lists

Use [plantri 5.8](https://users.cecs.anu.edu.au/~bdm/plantri/),
by Gunnar Brinkmann, Heidi Van den Camp and Brendan McKay. The
generation claim uses the coverage of the families in the
distributed guide. We do not assume that distinct plane graphs
have distinct underlying graphs outside the polyhedral classes.
All counts below are stream lengths, with repetitions.

In a vertex-minimal example the graph is connected, has no isolated
vertices and has minimum degree at least two by the join formula and
the leaf argument in [the reduction](planar-reduction.md). At most
three vertices give only discrete or empty complexes. With
`-pc1m2g` the connected simple planar inputs give the following table.

| Order | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tested | 3 | 11 | 68 | 647 | 8,702 | 142,450 | 2,612,178 | 51,286,080 |
| Residual | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Here *residual* means that the integral differential after unit
cancellations is nonzero. With no such differential all the
homology groups are free. This first run excludes every smaller
order by minimality.

At order twelve use the [degree-two reduction](planar-reduction.md).
With `-pc1m3g` generate connected simple plane graphs of minimum
degree at least three on $m$ vertices. For $m<12$, for each choice
of $12-m$ edges keep the edges and add one new common neighbour
at each, using [this combination recursion](../../experiments/verification/add_ears.cpp).
An edge at index $j$ is followed only by indices greater than $j$.
The cutoff is exactly where too few edges remain for a completion.
At $m=4$ even the complete graph has fewer than eight edges.
At $m=12$ test the inputs directly.

| $m$ | Cores | Order-12 tests | Residual |
|---:|---:|---:|---:|
| 5 | 2 | 44 | 0 |
| 6 | 9 | 3,948 | 0 |
| 7 | 48 | 69,091 | 0 |
| 8 | 429 | 669,922 | 0 |
| 9 | 4,794 | 3,750,584 | 0 |
| 10 | 64,968 | 12,435,052 | 0 |
| 11 | 954,362 | 21,371,459 | 0 |
| 12 | 14,791,881 | 14,791,881 | 1 |

The sole residual input has graph6 code `K|fIJCpEG[_^`, exactly
$I$ in the [independent check](../../experiments/certificates/plane-graphs.json).
The calculation there gives $\widetilde H_3=\mathbb Z^{64}\oplus
\mathbb Z/3$, with no other homology. A separate run with `-pg`
on all 6,384,634 simple polyhedra of order twelve has just this
residual input too. Since no decorated core gave torsion, every
simple example must itself be in the minimum-three run. Adding
one parallel edge at a time wedges on suspended matching complexes
on at most ten vertices, all torsion-free by induction on excess
copies. This proves the first paragraph.

## 2. Integral algorithm

The [scanner](../../experiments/verification/planar_scan.cpp)
works with augmented free chains in matching *size*. After exposing a
prefix of a vertex order it stores the chain complex of matchings
in the prefix, up to chain homotopy as described below. A generator
carries the subset of occupied vertices in the prefix still adjacent
to a later vertex. Call it its label. A differential entry can only
decrease the label by inclusion, allowing equality.

**Cancellation.** Pair disjoint basis elements $u_i,v_i$ with
$[d u_i:v_j]=\epsilon_i\delta_{ij}$, $\epsilon_i=\pm1$, and equal
labels within each pair. The code disallows an earlier pivotal row
in a new column and every earlier column support for a new row.
The generators $u_i,d u_i$ span a contractible subcomplex, with a
basis completion by all the survivors. This is a unimodular change
even if a differential involves an upper generator of a different
pair. Pass to the quotient. In each surviving boundary subtract
$[d x:v_i]\epsilon_i\, d u_i$ for each $i$ and keep only survivor
coordinates. These are exactly the integer operations of `reduce`.
The signs in signed 64-bit arithmetic are protected by excluding
the minimum signed value and checking every multiply and subtract
that could overflow. A bound on intermediate chain length causes a
hard error on violation.

For every allowed subset $S$ of the frontier this quotient
restricts to a quasi-isomorphism on the subcomplex of labels
contained in $S$. Indeed either both members of a pair are allowed
or both are absent. The basis completion, subtraction and contraction
on the allowed pairs work unchanged, since boundaries decrease
labels. The quotient maps on these subcomplexes commute with their
inclusions. Forgetting frontier coordinates just replaces $S$ by
its preimage of allowed coordinates.

**Induction.** Start at the single empty face. For a new vertex $j$
keep the old complex and append, for every earlier neighbour $b$, a
shifted copy of the subcomplex omitting $b$ from its labels. Put the
edge $jb$ first, so the differential is
$$
 d(jb\wedge x)=x-jb\wedge dx.
$$
Mark $b,j$ as occupied in this copy and forget coordinates without
later neighbours. This gives all possibilities because two edges at
$j$ cannot coexist. It is the cone of the sum of the inclusions into
the old complex. The previous compatible quasi-isomorphisms induce
a quasi-isomorphism of cones by the long exact sequence. This also
holds after any new restriction. Some entire copies may be disallowed
by $j$ or $b$ and the others carry just old restrictions. Thus one
may cancel after each insertion. When the frontier is empty this
computes ordinary augmented integral homology without any restriction.

For a nonzero residue [the Python verifier](../../experiments/verification/check_census.py)
computes Smith factors and free ranks by [integer Euclidean reduction](../../experiments/verification/plane_faces.py).
The torsion of the cokernel of $d_{k+1}$ is exactly the torsion
of homology in size $k$ since the image of $d_k$ is free.
A residual differential can have only unit Smith factors. The
cubic run below encounters this case.

## 3. Regular polyhedra by degree

Generate the duals of 3-connected simple triangulations with `-dg`
and of 3-connected simple quadrangulations with `-gqd`. Duality
preserves polyhedral graphs. Euler's formula gives output orders
$2m-4$ and $m-2$ respectively for generator argument $m$. In these
families uniqueness of the sphere embedding up to reflection makes
these counts counts of abstract graphs.

| Cubic order | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tested | 1 | 1 | 2 | 5 | 14 | 50 | 233 | 1,249 | 7,595 | 49,566 |
| With torsion | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 7 |

| Quartic order | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tested | 1 | 0 | 1 | 1 | 3 | 3 | 11 | 18 | 58 | 139 | 451 | 1,326 | 4,461 |
| With torsion | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

The first entries with torsion are precisely $D$ and $Q_2,Q_3$
from the four-graph proof. At cubic order 22 eight differentials
remain. Five give $\mathbb Z/2$, two give $(\mathbb Z/2)^2$, all
in dimension six, and the eighth gives free homology.

### Extension to 26 cubic and 22 quartic vertices

| Class and order | Tested | Nonzero residual differential | Torsion |
|---|---:|---:|---:|
| Cubic 24 | 339,722 | 2 | 2 |
| Cubic 26 | 2,406,841 | 1 | 0 |
| Quartic 19 | 14,554 | 0 | 0 |
| Quartic 20 | 49,957 | 0 | 0 |
| Quartic 21 | 171,159 | 588 | 96 |
| Quartic 22 | 598,102 | 12 | 0 |

Both positive cubic graphs of order 24 have one copy of
$\mathbb Z/2$ in degree seven. Among quartic polyhedra the first
occurrences of a summand of order four, five or seven are all
at order 21. The following is the full torsion distribution at
that order. Every nontrivial factor occurs in degree six.
The connectivity column refers to vertex connectivity of the graph.

| Group | Connectivity 3 | Connectivity 4 |
|---|---:|---:|
| $\mathbb Z/2$ | 0 | 45 |
| $(\mathbb Z/2)^2$ | 5 | 0 |
| $\mathbb Z/3$ | 27 | 15 |
| $\mathbb Z/4$ | 0 | 2 |
| $\mathbb Z/5$ | 0 | 1 |
| $\mathbb Z/7$ | 1 | 0 |

For these counts the positive cases are tested for all vertex
cuts of size up to three, with four an upper bound by regularity.
The input family is simple 3-connected planar graphs of degree
four. We make no assertion of minimality for these orders of
torsion over general planar graphs.

### Four homotopy types on 21 vertices

[PROVED, computer-assisted] Each graph below has
$$
  M(G)\simeq\bigvee^b S^6\vee(S^6\cup_a D^7)\vee\bigvee^c S^7.
$$

| Graph | $a$ | $b$ | $c$ | Faces including the empty face |
|---|---:|---:|---:|---:|
| $Q_4$ | 4 | 109 | 97 | 1,024,012 |
| $Q'_4$ | 4 | 114 | 136 | 1,023,262 |
| $Q_5$ | 5 | 103 | 180 | 1,032,949 |
| $Q_7$ | 7 | 108 | 98 | 1,018,366 |

Run `make check-quartic`. The [rotation lists](../../experiments/certificates/quartic-21.json)
and the [all-face verifier](../../experiments/verification/check_quartic21.py)
use the same planarity and matching argument as
[the smaller examples](planar-torsion.md). The numbers of triangular,
quadrilateral and pentagonal faces of the graph embeddings are
$(10,11,2)$ for both order-four factors, $(9,13,1)$ for order
five and $(11,9,3)$ for order seven. Cuts of the indicated sizes
are included and all smaller deletions tested. Each graph satisfies
$21-\alpha(G)\ge9$. For both increasing and decreasing edge orders
the integral check on all matching faces uses unit substitutions
and then Smith reduction. Specifically, a column containing a unit
can solve for its pivot row. Substitute in all other columns and
discard that row and column. This removes one unit Smith factor.
The remaining integer checks agree with the separate vertex-insertion
calculation in all three orders. The two consecutive degrees give
the stated wedge by [Hurewicz and Whitehead](planar-torsion.md#from-homology-to-the-spaces).

## 4. Reproduction

The [manifest](../../experiments/results/planar-census.json) includes
all counts, all residual graph6 inputs, their reduced free ranks
and torsion by dimension. Obtain the generator from the
[authors' site](https://users.cecs.anu.edu.au/~bdm/plantri/)
and build it following their guide. The SHA-256 of the 5.8
`plantri.tar.gz` archive used here is
`e78a944116fec9f2c9f5e484206276cc2b0043bae803e9815f4b2683614629b8`.
Use Python 3.10+ and a C++17 compiler supporting checked arithmetic
builtins. For instance, from the repository root, with `PLANTRI`
set to the executable's path in the shell, run

~~~sh
make check-planar
make check-census PLANTRI="$PLANTRI"
make check-census PLANTRI="$PLANTRI" CENSUS_SUITE=minimal
make check-census PLANTRI="$PLANTRI" CENSUS_SUITE=all
~~~

The default census tests a small sample, compares the decoration
stream with independent Python combinations through $m=7$ and
recomputes every stored residual graph in three vertex orders.
The minimality run processes 107,142,120 inputs. The full run adds
the regular and polyhedral families, for a total of 117,172,278 inputs
in 250 jobs. The 616 residual records represent 615 distinct graph6
strings, as the icosahedron occurs twice. Allow hours for the long
runs. The generator's residue classes partition the large lists.
The Make target uses `--resume`, comparing each completed job with
the manifest before accepting its checkpoint in `tmp/plane/census`.
It fingerprints all three binaries and the driver. Calling the
Python driver without `--resume` forces regeneration. No external
enumerator or copy of its output stream is bundled.

An [optional independent check](../reviews/planar-integers.md)
compares all 9,432 inputs of orders three through eight with signed
matrices on all faces. With python-flint 0.9.0 and assertions enabled,
run `python3 research/reviews/scan_independent.py "$PLANTRI" tmp/plane/scan`.

The dependence on generation, the unit cancellation implementation
and the finite records is explicit. This is an internally checked
computer-assisted proof. The four individual examples remain
verifiable independently of the generator.
