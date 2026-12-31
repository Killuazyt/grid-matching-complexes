# Integral four-row ranks through twenty columns

**[PROVED, computer-assisted]** The reduced integral homology
of $M(P_4\square P_n)$ is free for $1\le n\le20$. The
[rank table](../../experiments/results/four-row-pair-ranks.csv) lists
the multiplicities by dimension. The computation cuts each grid into
two nearly equal halves. A certificate of integral basis changes on
the two halves keeps the size of the largest joined chain complex
below 55,000 generators in this calculation.

## 1. Labelled summands

Use integral chains graded by matching size, with the four occupancy
bits and transfer $T$ of the [bottom-rank proof](four-row-bottom.md).
Only its elementary labelled chain rules in §1 are used. Let $H$ be
the horizontal transfer, which introduces a fresh column of four
endpoints, adds the four crossing edges and then forgets the previous
four labels. Both $T$ and $H$ commute with direct sums and translations
up to labelled chain isomorphism, and preserve labelled chain homotopy
equivalences.

The [basis certificate](../../experiments/certificates/four-row-pairs.json)
lists 145 finite labelled complexes $C_i$ in the array
`states`. Each entry of a complex is a size, a label and the
boundary written as a flat sequence of row and coefficient pairs.
State $C_0=J_{\rm all}$ has size zero and all four rows blocked.
Its first transfer therefore starts an ordinary strip. Applying $T$
to the states, with the same ordered unit contractions as in the
bottom-rank calculation, yields the 121 identities needed through
length ten. Each identity has the form

$$
T C_i\ \cong\ \bigoplus_{\nu} C_{j_\nu}[r_\nu].
$$

Here the isomorphism applies after the indicated equal-label
contractions in the transfer. Translations leave the written
differential unchanged, which is isomorphic by degree signs to
the conventional signed shift. Each entry of the certificate's
`transitions` object records the list of $(r_\nu,j_\nu)$ in order,
the columns of a matrix $U$ from that direct sum to the transferred
basis, and the rows of the inverse $V$. Entries in each column or
row are again flat index and coefficient pairs. All indices are
zero-based. Boundary entry order in a state is preserved when
loading the certificate since it affects which unit is used first.

The [verifier](../../experiments/verification/check_four_row_pairs.py)
independently constructs every left side. It tests the grading and
label conditions for every entry of both maps, verifies
$UV=VU=I$ over $\mathbb Z$ and tests both chain identities column
by column. It also checks every differential, including its square.
The matrices were found by simplifying integer bases and looking for
idempotents in the linear space of labelled chain endomorphisms. The
verification needs only the displayed matrices. There is no claim
that the listed states are indecomposable or closed for longer lengths.

Induction now decomposes the chains of a half-strip of each length
through ten into a direct sum of these states and translations, up
to labelled chain homotopy. The checker keeps the multiplicity of
each pair of state and translation.

## 2. Gluing at the middle cut

Put the two strips in opposite orders, so their labelled ends face
each other. For a pair of summands $A,B$ apply $H$ to $A$. Take the
subcomplex of $H(A)\otimes B$ on pairs of generators $x,y$ whose
labels are disjoint. Its differential is

$$
d(x\otimes y)=dx\otimes y+(-1)^{|x|}x\otimes dy.
$$

For the unreduced matching chains this is the matching complex of the
joined graph. The new endpoints in $H(A)$ are the boundary vertices
of the right half. The condition on labels is precisely the additional
matching condition at those vertices. Order all left and crossing
edges before all right edges for the displayed signs.

The restriction to disjoint labels preserves labelled homotopy
equivalences in both factors. Indeed any map and homotopy in one
factor sends each generator to terms with labels contained in its
own. Tensoring with the other factor respects the restriction,
including the usual graded sign for a homotopy in the second factor.
The formula is additive in each argument, and the two translations
add. It also gives the same unlabelled homotopy type in the reverse
order for arbitrary labelled $A,B$. To see this directly before
reducing $H(A)$, write the basis in the order crossing edges, $x$
and $y$. A subset of crossing edges is permitted if both labels avoid
its rows. Interchanging $x,y$ with the graded sign therefore gives the
other construction.

## 3. Finite verification

For each $1\le n\le20$ pair the decompositions for lengths
$\lfloor n/2\rfloor$ and $\lceil n/2\rceil$. The empty half uses $C_0$,
which forbids fictitious seam edges. Compute each unordered pair only
once. Cancel integral units in the glued matrix. If a nonzero
differential remains, try the symmetric construction, which can change
the pivot order. The verifier **requires a zero terminal differential**
for every pair before counting the remaining generators. Since only
unit pairs were removed, this establishes freeness, including outside
the displayed dimensions. Finally multiply the ranks by the two
multiplicities, apply the summed shift and subtract one to convert
sizes to dimensions.

~~~sh
python3 experiments/verification/check_four_row_pairs.py
~~~

All 10,585 different pairs pass. The largest glued matrix has 54,704
generators. The computed signed sums agree with a separate enumeration
of matchings by crossing masks, and the nonzero degrees agree with
the [support theorem](four-row-support.md). The first thirteen rows
of grid lengths also agree with the
[one-sided calculation](../../experiments/results/four-row-ranks.csv).

A [second description](../lemmas/union-seam.md) collapses the star
cluster on the seam and uses only tensors with full label union.
A separate integer calculation with this description agrees on every
pair. Run `make check-four-compare` to compare the individual results.

## 4. Fourteen columns

In particular at $n=14$ the ranks in degrees $18,19,20$ are
$25664,61817,21$. The [even-block splitting](four-row-splitting.md)
exhibits 21 spheres of dimension 20, accounting for the entire highest
group. The complement is simply connected and has free homology in
degrees 18 and 19 only. The two-degree argument of
[the short-strip proof](four-row-short.md) gives

$$
X_{14}\simeq
\left(\bigvee^{25664}S^{18}\right)\vee
\left(\bigvee^{61817}S^{19}\right)\vee
\left(\bigvee^{21}S^{20}\right).
$$

The rank computation alone gives no wedge assertion in the remaining
lengths. $\square$
