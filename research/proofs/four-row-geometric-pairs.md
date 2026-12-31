# Homotopy types of four-row strips through twenty columns

**[PROVED, computer-assisted]** For $1\le n\le20$, the
matching complex $X_n=M(P_4\square P_n)$ is homotopy equivalent to
$$
\bigvee_{j}\ \bigvee^{\beta_{n,j}} S^j ,
$$
where the multiplicities $\beta_{n,j}$ are those of the
[integral pair calculation](../../experiments/results/four-row-pair-ranks.csv).
In particular the four nonzero ranks at $n=20$ are

| Dimension | 26 | 27 | 28 | 29 |
|---|---:|---:|---:|---:|
| Rank | 257,916 | 25,485,879 | 1,212,899 | 89 |

We give a geometric use of the basis certificate of the
[pair calculation](four-row-pairs.md). A sublevel connectivity test
applied to **each transition** allows sphere representatives to be
built inside much smaller spaces. The additional
[bottom projection](four-row-bottom-lift.md) is needed only at $n=19$.

## 1. A labelled realization criterion

Use finite based CW complexes labelled by subsets of the four rows.
Each closed cell of label $L$ lies in the subcomplex $Y(L)$ of cells
with labels contained in $L$, together with the basepoint. All maps
and homotopies preserve the sublevels. All homology is reduced with
integral coefficients. Use the reduced cellular chains. We take enough
common suspensions that all non-basepoint cells have dimension at
least three.

Let $C$ be a finite free chain complex with labelled basis, differential
decreasing labels by inclusion, and $C(L)$ the associated subcomplex.
Suppose for each generator $x$ of dimension $p$ and label $L$ that
$$
H_i(C(L))=0\quad(i<p-1).
\tag{1}
$$
Then $C$ is realized by a based labelled CW complex with these
cellular chains. To prove this, attach cells in increasing dimension.
When attaching $x$, the $(p-1)$-skeleton at level $L$ has vanishing
homology below $p-1$ by (1), since the higher cells do not affect
those groups. It is simply connected. By Hurewicz the $(p-1)$-cycle
$dx$ is represented by a map of $S^{p-1}$ into this skeleton. Its
cellular chain is exactly $dx$, since the skeleton has no boundaries
in dimension $p-1$. Attach the cell by this map.

Now let $Z$ be any such realization, and let $Y$ be a based labelled
complex satisfying, for each of the same source cells,
$$
\widetilde H_i(Y(L))=0\quad(i<p-1).
\tag{2}
$$
Every labelled chain map $a:C\to\widetilde C(Y)$ is realized up to
labelled chain homotopy by a cellular map $Z\to Y$.

Indeed induct over the source skeleton, maintaining a labelled chain
homotopy $h$ with $f_\#-a=dh+hd$ for the constructed cellular map $f$.
For a cell $x$ the image of its attaching sphere in $Y(L)$ represents
the cycle
$$
f_\#(dx)=d(a(x)+h(dx)).
$$
This sphere is null by injectivity of Hurewicz in degree $p-1$.
Extend over the cell and apply cellular approximation relative to
its boundary. The difference between the cellular image of the
extended cell and $a(x)+h(dx)$ is a $p$-cycle in $Y(L)$. Its negative
class is represented by a sphere in $Y(L)$ by surjectivity in degree
$p$, as in [the top splitting, §1](four-row-top-spheres.md).
Pinch this sphere into the interior of the extension and make the map
cellular again. The new difference is $dh(x)$ for a chain $h(x)$ in
$Y(L)$, completing the induction. Attaching spheres may be based by
paths in this sublevel, which is simply connected.

In particular, suppose that up to labelled chain homotopy the chains
of $Y$ decompose as a direct sum of translated complexes $C_j[s]$.
If (2) holds for every translated generator in the sum, then (1)
holds for each translated summand. Indeed restriction to a sublevel
preserves the direct sum and all labelled chain equivalences.
We obtain spaces for the summands and labelled maps into $Y$ realizing
the prescribed chain inclusions up to labelled chain homotopy.
This construction does not require a geometric implementation of
the basis changes or unit cancellations.

## 2. The geometric cuts

Use the states $C_i$ and the integral basis certificate of the pair
calculation. In particular $C_0$ consists of one generator of size
zero and label $15$. Use the geometric column operation $T$ and gluing
$G_0$ of [the top splitting, §2](four-row-top-spheres.md). These
operations realize the corresponding chain operations, preserve labelled
chain homotopies on chains and commute with common suspension up to the
usual degree signs.

At an input state $i$ and a remaining length $m$ use the following
rules.

* If $m=0$, stop with the current state.
* If $m=1$ and $i$ is $31$ or $97$, keep the **whole** space $T C_i$,
  meaning $T$ applied to the chosen geometric model. Stop at this point.
* Otherwise use a step of length $h=2$ at $i=31$ and $h=1$ elsewhere.
  Expand $T^h C_i$ using the algebraic basis certificate for $h$ columns.
  Apply §1 to the composite expansion. Continue separately on the
  output states with remaining length $m-h$, accumulating all shifts.

The two-step case uses the criterion only at the end of two columns.
The intervening direct sum is purely algebraic. In each tested
expansion write the outputs with multiplicity as $(s,j)$ representing
$C_j[s]$. For each label $L$ that occurs, the finite test is
$$
\min_{(s,j)}\Big(s+\min\{k:H_k(C_j(L))\ne0\}\Big)
\ \ge\
\max_{(s,j),\ x\in C_j,\ {\rm label}(x)=L}
       (s+\deg x)-1,
\tag{3}
$$
where $x$ ranges over basis elements and a missing minimum is
$+\infty$. The left side is the lowest homology size of the **entire**
target at level $L$ by the certified labelled chain equivalences.
Thus (3) is exactly (2) after restoring the common suspension.
Every sublevel calculation uses integral unit elimination and
requires the remaining differential to vanish.

Start with a sphere of label $15$ in dimension three. At each step
the preceding model gives the target after applying $T^h$. Its
cellular chains agree with the required target up to labelled chain
homotopy equivalence. The output models and maps of §1 give the next
steps. The checker requires every
raw size and every shift used here to be nonnegative. Hence, at a half-length
$m\le10$, we have maps of all final spaces into the $m$-column
model whose induced chain maps together are a labelled chain
homotopy equivalence from their direct sum. Indeed one may apply $T$
to the previous maps before composing with the new inclusions, since
the chain operation preserves sums and homotopies. Repeated copies
are included as separate summands.

## 3. Final pairs

For $m=\lfloor n/2\rfloor$ and $n-m=\lceil n/2\rceil$ use the two
families of maps just constructed. Apply $G_0$ to every pair of
final spaces and their maps, with the two ends facing one another.
The target is $\Sigma^7 X_n$ by the cone description of the top
splitting, using initial spheres in dimension three on each side.
On reduced chains the sum of all these maps is a chain homotopy
equivalence by the disjoint-label tensor construction. All resulting
spaces are simply connected because their non-basepoint cells have
dimension at least six.

For the homology of a final space left as $T C_i$, use the ordinary
one-step decomposition **on chains only**. The homology of a joined
pair is computed by summing the contributions of its constituent
algebraic pairs, with the prescribed shifts. The width of a nonzero
homology support is its largest degree minus its smallest. The
[geometric checker](../../experiments/verification/check_four_row_geometric_pairs.py)
verifies (3) for 118 one-step expansions and one two-step expansion,
computes all 10,585 underlying integral pairs, and recovers the
rank table. The counts below include multiplicities and omit acyclic
pairs.

| Length | Width zero | Width one | Wider |
|---|---:|---:|---:|
| 16 | 196,164 | 8,517 | 0 |
| 17 | 549,621 | 8,984 | 0 |
| 18 | 1,270,364 | 32,744 | 0 |
| 19 | 2,933,605 | 92,596 | 1 |
| 20 | 7,749,531 | 161,190 | 0 |

~~~sh
python3 experiments/verification/check_four_row_geometric_pairs.py
~~~

Through length 15 there are no wider pairs either. The only exception
is one copy of $(C_{97},T C_{97})$ at length 19, contributing ranks
$2,4336,496$ to dimensions $24,25,26$ of the original grid.

For $n\ne19$ all pairs therefore have free homology in at most two
adjacent dimensions. Their homology is spherical by §1 or the
[two-degree argument](four-row-short.md). Composing with the maps
above gives sphere representatives of a basis of the homology of
$\Sigma^7 X_n$.

At $n=19$ write $E$ for the exceptional pair and $p=24+7$.
Compose its map to $\Sigma^7 X_{19}$ with the suspended
[bottom projection](four-row-bottom-lift.md). This gives a split
injection on bottom homology, since all pair maps together give an
isomorphism and the bottom projection is an isomorphism there.
Postcompose with a map of sphere wedges inducing an integral left
inverse on the rank-two summand. The resulting map
$E\to S^p\vee S^p$ is an isomorphism on $H_p$. Its cofiber is simply
connected with free homology concentrated at $p+2,p+3$, so all its
homology is spherical. The cofiber connecting map to $\Sigma E$
is an isomorphism in both those dimensions by the homology sequence.
It therefore supplies sphere representatives for both higher groups
of $\Sigma E$, and Hurewicz supplies its bottom representatives.
This proves sphericity for the whole grid after one further common
suspension in this case.

Finally, for $n\ge2$ put $l_n=\lfloor(4n+1)/3\rfloor$. The
[connectivity theorem](four-row-support.md) makes $X_n$
$(l_n-2)$-connected. Each homology dimension is at most
$\lfloor3n/2\rfloor-1\le 2(l_n-2)+1$ for $n\ge2$. Thus the homotopy
groups in these dimensions map surjectively under each successive
suspension by [Freudenthal, Hatcher Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369).
The sphere representatives desuspend to representatives on $X_n$
by compatibility with Hurewicz. Their wedge is a homology equivalence
of simply connected CW complexes and hence a homotopy equivalence.
At $n=1$ one has an edge and an isolated point. $\square$
