# What survives an arbitrary attachment?

**[PROVED, internal review]** Fix a three-row strip, a disjoint graph
$H$ and the inclusion of their disjoint union into the graph obtained
by adding joining edges at the last column. The
[23-page paper](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper)
proved an objectwise splitting. The two readers below reviewed the
same frozen [proposal](proposal.md) for improving that theorem,
initially at $\ell\ge10$. They were asked separately to examine
stronger consequences. These are AI reviews and research notes,
without independent human peer review.

* The [first report](arrow/report.md) gives a point-set model for
  all exterior graphs at once. [Its companion](arrow/rows.md) treats
  the seven nonempty masks of permitted rows and a failure of
  naturality when varying the allowed mask.
* The [second report](maps/report.md) checks the quotient arrow and
  an independent compression argument. [Its companion](maps/minimal.md)
  determines the image and kernel for an edgeless exterior graph,
  the minimum number of new vertices, and exactly when the varying
  image admits natural retractions on integral homology.
* See the [separate prior-art review](../../../docs/three-row-audit/attachments.md)
  for general precedents. In particular, the contractible star
  cluster and the underlying gluing lemmas are established tools.

The [next set of reports](../three-exterior) checks the full target
and the uniform integral results for arbitrary fixed attachments.
The [second report above](maps/report.md) links four companion
proofs and their two extra verification scripts.

## The distinction between the two counts

A common summand is natural for inclusions of $H$ and of the joining
set $F$ at a fixed grid length. A choice of sphere coordinates in the
grid is involved. The bound is optimal **for the image under this
inclusion**, allowing $H$ to be padded with isolated vertices.
It does not count new classes. The full image may have no natural
retraction as $F$ varies, even for edgeless $H$ at length eleven.

For example use two new vertices $x,y$. Join the top row to $x$ and
the bottom row to $y$. In the second pattern join the middle row
also to $x$. The following are reduced integral Betti numbers in
ordinary topological dimensions. A term $a z^d$ means rank $a$ in
dimension $d$. The computational check uses matching size $d+1$.

| Length | Joining pattern | Image | Entire target |
|---|---|---|---|
| 10 | Two edges | $2 z^{10}$ | $256 z^{10}$ |
| 10 | Three edges | $2 z^{10}$ | $433 z^{10}$ |
| 11 | Two edges | $10 z^{11}$ | $496 z^{11}$ |
| 11 | Three edges | $10 z^{11}$ | $808 z^{11}$ |
| 12 | Two edges | $z^{11}+30 z^{12}$ | $z^{11}+912 z^{12}$ |
| 12 | Three edges | $30 z^{12}$ | $1449 z^{12}+2 z^{13}$ |

## Three tests

Run `make check-three-attachments-review` with Python 3.9 or later
and the standard library. The methods check different links in the
argument.

1. [Grid to boundary quotient](arrow/check_rows.py) starts from
   the edges of the grid and uses equal-mask unit cancellations.
   It checks the seven formulas over the integers through 24 columns,
   compares to literal binary boundary matrices through seven, and
   computes the obstruction to compatible projections. Its binary
   dimension at length eleven is two.
2. [Terminal extensions](maps/check_images.py) checks 33 states,
   all 512 joining sets at three exterior vertices, and the fields
   of orders 2, 3 and 101. This gives 50,688 matrix and 222,720
   individual cycle checks. It includes reflected states.
3. [Grid with actual joining edges](graph_images.py) uses the first
   program to reduce the grid without state names. It then constructs
   the augmented chains for each exterior matching, with the exterior
   edges ordered first, and compares to the predicted series from the
   two reports. The test uses four exterior vertices. Sorting their
   neighbourhoods leaves 330 cases per length. There are 4,290 exact
   calculations covering 53,248 labelled cases through length 13.
   Only literally equal integer blocks up to a degree shift are
   reused. Patterns differing just by permuting the four exterior
   vertices give isomorphic inclusions.

To see the rank test in step 3, let $U$ be the old complex of chains,
$X$ the enlarged one, and $r_k$ the rank of a differential out of
degree $k$. Write $q$ for matching size. Among old cycles, the
classes killed in the enlarged chain group are the vectors in
$U_q\cap\operatorname{im}\partial_{q+1}^X$. This intersection has
rank $r_{q+1}(X)-r_{q+1}(X/U)$ by projection. Hence the rank of
the homology image is

$$
 \operatorname{rank}U_q-r_q(U)-r_{q+1}(X)+r_{q+1}(X/U).
$$

Every matrix in this last calculation reduces by integral unit
pivots to zero. A residual nonzero block would abort the test. The
new and relative homologies are therefore free in the tested cases.
By exactness the cokernel of the homology inclusion map embeds in the
relative group, which also checks primitivity here. No finite run
establishes the general theorem.

The proposal is archived as reviewed, including the original status
and the weaker statement about the complement. Later arguments and
their scopes are given in the reports. The direct four-column start
is independent of the older three-suspension proof, except for the
labelled chain reductions and realization lemma they share.
