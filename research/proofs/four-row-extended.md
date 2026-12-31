# Integral ranks through twenty-five columns

**[PROVED, computer-assisted]** The reduced integral homology of
$X_n=M(P_4\square P_n)$ is free for every $1\le n\le25$.
Moreover, $X_n$ is homotopy equivalent to a wedge of spheres for
$1\le n\le23$ and for $n=25$. In this statement the case $n=24$
is a homology calculation only.

Here is the extension of [the earlier table](four-row-pairs.md).
The columns list Betti numbers starting at the lowest dimension
$l_n-1$, where $l_n=\lfloor(4n+1)/3\rfloor$. All other reduced
groups vanish. See also the [complete table](../../experiments/results/four-row-extended.csv).

| $n$ | First dimension | First rank | Second | Third | Fourth | Fifth |
|---|---:|---:|---:|---:|---:|---:|
| 21 | 27 | 12,123 | 25,205,225 | 25,844,507 | 30,086 | 0 |
| 22 | 28 | 115 | 6,943,475 | 149,834,904 | 2,795,055 | 144 |
| 23 | 30 | 656,915 | 255,038,821 | 82,041,464 | 55,055 | 0 |
| 24 | 31 | 22,400 | 129,881,150 | 732,170,656 | 6,143,519 | 233 |
| 25 | 32 | 147 | 22,325,320 | 2,007,095,720 | 235,821,093 | 99,419 |

## 1. Chains of each half

Use the signed integral [pair certificate](../../experiments/certificates/four-row-pairs.json)
and the 121 identities verified in §1 of the earlier calculation.
After ten columns allow three further applications of the column
transfer $T$. Whenever the current state has a certified expansion
use it, checking the two inverse chain maps as before. Otherwise
apply $T$ by adding each new edge in order and cancelling only
unit entries at equal labels. Form the components of the undirected
graph of nonzero differential entries. They give a labelled
**chain** direct sum. Translate each component so its smallest
size is zero. Reuse an additional state only if the whole translated
labelled matrix agrees, including coefficients and ordering.

The [Python driver](../../experiments/verification/check_four_row_extended.py)
obtains 163, 205 and 254 distinct pairs of state and translation
at lengths 11, 12 and 13. Record their multiplicities. Pairing halves
of lengths $\lfloor n/2\rfloor,\lceil n/2\rceil$ through $n=25$
uses 25,816 unordered pairs of untranslated states. By
[the gluing rule](four-row-pairs.md) the shifts add, the copy
counts multiply, and on each pair one may choose either end
for the crossing edges. These identities precede any rank calculation.

## 2. Integral elimination in batches

For each pair of chain complexes $A,B$ perform the horizontal
transfer on $A$ and keep the tensors with disjoint labels in
$H(A)\otimes B$. The driver supplies the signed differentials,
labels and sizes of every state and its horizontal transfer to the
[C++17 checker](../../experiments/verification/four_row_batch.cpp).
Order the ends to minimize the number of allowed tensor pairs.
In this order the largest chain complex has 2,952,534 generators.
The total over untranslated pairs is 122,406,468.

Use the usual signed tensor differential, separately in every
size. Let $D$ be one such matrix. Select a submatrix of the form
$P=\operatorname{diag}(\pm1,\ldots,\pm1)$ greedily. A new column
must avoid the already selected rows, and its chosen unit entry
must avoid the rows met by any previously selected column.
The row and column indices then give a block decomposition
$$
D=\begin{pmatrix} P&U\\ V&W \end{pmatrix}.
$$
Since $P^{-1}=P$, unimodular row and column operations give the
block sum of $P$ and $W-VPU$. Continue with the latter block,
discarding zero columns. When no nonzero matrix is left, the number
of pivots is the rank and the image is primitive. Each multiplication
and signed accumulation in the block reduction uses checked integer
arithmetic. Input indices, degrees, labels and nonzero coefficients
are checked in the driver and the reader. A failed order gives no
rank. In that event the checker switches the ends and starts again
on that pair. A second failure aborts the proof.

Every matrix in every pair is certified this way. Primitivity
of $\operatorname{im}d_{k+1}$ in $C_k$ implies that
$\ker d_k/\operatorname{im}d_{k+1}$ embeds in a free abelian group,
so it too is free. Its rank is
$\dim C_k-\operatorname{rank}d_k-\operatorname{rank}d_{k+1}$.
This argument allows unrelated changes of basis in the separate
matrix calculations. Finally add the shifts and multiplicities
of §1 and convert size $k$ to dimension $k-1$.

**Cross-check.** The program also runs on the
[full-union quotient](../lemmas/union-seam.md) of $A\otimes B$.
In this version omit all crossing generators and drop terms in
the differential whose union is proper. In the first presentation
the order $(197,187)$ left a nonzero matrix without a unit.
The reverse order reduced it, with ranks 3,150 and 4,566 in
sizes three and four. The quotient version solved all pairs at
the first attempt. Both presentations give identical ranks in
every size of all 25,816 pairs. They share the elimination code.
The earlier [second integer algorithm](../reviews/four_pairs.py)
gives a separate comparison through length twenty.

At all twenty-five lengths the driver checks the signed sum against
a separate column enumeration of matchings, the degrees against
[the support theorem](four-row-support.md), and the lowest ranks
at lengths one modulo three against [the quadratic formula](four-row-bottom.md).

## 3. Homotopy consequences

The [geometric pair calculation](four-row-geometric-pairs.md)
covers all lengths through twenty. At 21 and 23 there are four
dimensions. Split off the highest two by the
[odd splitting theorem](four-row-odd-second-spheres.md).
The complement is simply connected, being a retract up to homotopy
of a simply connected space. It has free homology in two adjacent
dimensions, hence is a wedge of spheres by the
[two-degree argument](four-row-short.md).

At 22 and 25 there are five dimensions, starting at $b=l_n-1$.
The [bottom splitting](four-row-bottom-lift.md) gives
$X_n\simeq W_b\vee Y$, with $W_b$ a wedge of all the bottom
spheres and $Y$ simply connected with zero reduced homology
through $b$. Hurewicz in dimension $b+1$ and surjectivity in
dimension $b+2$ give spherical generators of the next two
groups in $Y$. The latter surjectivity is proved by the relative
argument in §1 of [the top splitting](four-row-top-spheres.md).
Use the inclusion of $Y$ to take these classes into $X_n$.
The [even](four-row-even-second.md) and
[odd](four-row-odd-second-spheres.md) top two-layer theorems give
sphere representatives of the last two groups directly in $X_n$.
All five bases together give a map from a wedge inducing an
integral homology isomorphism, hence a homotopy equivalence.
No compatibility of independently obtained retractions is needed.

The same reasoning at 24 supplies the bottom two dimensions by
Hurewicz and the highest two by splitting. It leaves dimension 33
to be treated separately. $\square$

## Reproduction

~~~sh
make check-four-extended
make check-four-extended-compare
~~~

The first command checks the disjoint-label calculation. The
second repeats it and checks the full-union calculation against
it on every pair. Both compare with the saved CSV. Use Python 3.9+
and a C++17 compiler supporting checked arithmetic builtins.
On arm64 with Python 3.12.14 and Apple Clang 21 the comparison
took about 98 seconds single-threaded with a peak resident set of
about 1.9 GiB. Both commands can restart from the public basis file.
