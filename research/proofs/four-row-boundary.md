# The worst loss at a boundary

**[PROVED, computer-assisted for the strip formulas]** A general
quotient describes exactly how many homology classes can be killed
by adding edges incident to prescribed vertices. For the top homology
of four-row strips we compute this number over every field. In
particular the lower bound from [geometric returns](four-row-returns.md)
is **optimal** for uniform survival of top classes.

## 1. One graph tests all additions

Let $G$ be a finite graph, $S\subseteq V(G)$ and $C(G)$ the augmented
matching chains, graded by matching size. Let $Q_S$ be their quotient
by matchings leaving at least one vertex of $S$ uncovered. For every
set $A$ of additional edges, each incident to at least one vertex
of $S$, the kernel of
$$
 H_k(C(G))\longrightarrow H_k(C(G+A))
$$
lies in the kernel of $H_k(C(G))\to H_k(Q_S)$. Isolated vertices may
be supplied before the additions. Equality is achieved by giving each
vertex of $S$ a separate new leaf. This works with arbitrary constant
coefficients, simultaneously in all sizes.

Indeed map the larger complex to $Q_S$ by killing all terms using
new edges and applying the quotient on the old terms. If a boundary
deletes the only new edge, its endpoint in $S$ is left uncovered.
Thus the map is a chain map and factors the original projection.
For the leaf choice the map is an equivalence by the
[union rule](../lemmas/union-seam.md), with the isolated vertices
having empty labels. Equivalently filter the kernel by the number
of old edges. For each old matching in the kernel, the optional
leaf edges form a nonempty simplex with acyclic augmented chains.
This also handles $S=\varnothing$ by the identity.

Over a field write $\ell_{G,S,k}$ for the maximum kernel dimension.
A complement to the kernel of the projection injects into every
target. It is a constant direct summand of the diagram on the edge
sets, as is seen by composing the projections to $H_k(Q_S)$ with
a fixed retraction to the image. For a disjoint union with a fixed
graph $H$, with $S$ on the $G$ side, the dimension of this maximal
kernel in size $k$ when fresh leaves are allowed is
$$
 \sum_i \ell_{G,S,i}\dim H_{k-i}(C(H)).
 \tag{1}
$$
This follows by tensoring the projection with the identity.
For just the joining edges into a prescribed $H$ this is an upper
bound. A fixed graph with no available vertices can of course give
a smaller kernel.

## 2. The exact top loss in four rows

Use $G=P_4\square P_n$, $S$ its last column, $k=\lfloor3n/2\rfloor$
and write the loss as $\ell_n$. It is zero for even $n\ge2$ and
$$
 \boxed{\displaystyle
 \sum_{m\ge0}\ell_{2m+1} z^m =
 \frac{1+8z+24z^2+47z^3+27z^4+z^5}{(1-z^2)(1-z-z^2)}.}
 \tag{2}
$$
The first five values are $1,9,35,99,186$. For either parity the
rank of the surviving image under the leaf test is exactly
$c_{n,n\bmod2}$ from the geometric return formula. The same
number of top spheres split off simultaneously for the leaf
example by that theorem. Optimality concerns the original classes
surviving under inclusion. New spheres in the target can also occur.

Put $Q=1-z-z^2$ and $u=z+z^2$. At even length the pattern spheres
already give all classes with full label, proving the claim.
For odd lengths the [diagram splitting](four-row-attachments.md)
gives the upper bound
$$
 \ell_{2m+1}\le [z^m]F_1(z)-c_{2m+1,1}
$$
using the [odd series](four-row-odd.md). To compute it write
$W$ as in [the return count](four-row-growth.md), and set
$$
 L=6z^2+25z^3+13z^4+
 \frac{(10z^2+8z^3)(2z+4z^2+z^3)}{1-z^2}.
$$
A single unit of deficit gives
$\sum_m c_{2m+1,1}z^m=L/Q+uW/Q^2$ by expanding (2) of the return
theorem. The first term spends the unit on the final passage to
$J$, the second on an earlier one. Subtraction from $F_1$ gives
exactly the right side of (2). Call this series $B$. In particular
$$
 QB=1+8z+25z^2+55z^3+\frac{52z^4+56z^5}{1-z^2}.
 \tag{3}
$$

For the reverse bound, we use the first-return branches of the
[top splitting](four-row-top-spheres.md), starting on the **left**.
All operations preserve the right label through the final column.
Hence the projection to the full-label quotient respects the resulting
direct sums. This is true up to chain homotopy since labelled maps
and homotopies also descend to the quotient.

The short cases $n=1,3,5,7,9$ give the five losses above. For either
disc $D_\pm$ of the top splitting, let $e_h^\pm$ be the kernel
dimension at size $(3h+1)/2$ on $T^h D_\pm$, for odd $h$. The same
short check gives $e_3^\pm=4$ and $e_5^\pm=2$. Applying the
four-column disc loop with shift six gives $e_{h+4}^\pm\ge e_h^\pm$.
Thus at odd $h\ge3$ use the common lower bound
$$
 e_h=\begin{cases}4&h\equiv3\pmod4,\\2&h\equiv1\pmod4.\end{cases}
$$
For $n=2m+1\ge11$ take the two pure $J$ branches of lengths two
and four together with the ten disc starts of length four and eight
of length six. The disc shifts are five and eight, respectively.
All the summands are distinct by the branch exclusions in §3 of
the top splitting. Therefore
$$
 \ell_n-\ell_{n-2}-\ell_{n-4}
 \ \ge\ 10e_{n-4}+8e_{n-6}.
$$
For $m$ odd the right side is 56, for $m$ even it is 52. These
are the corresponding entries in (3). Induction proves equality
with the upper bound. The calculation uses the integral labelled
basis changes and holds over every field.

The leaf projection in this top size even has primitive integral
image. Its restriction to the full-label summands above admits a
retraction over the integers, by applying the quotient to their
labelled splitting. All other contributions to the image vanish over
every field. To rule out images invisible over fields one can use
the same lower-bound argument directly. In each short test the
whole, proper and quotient complexes have free integral homology.
Their projection kernels are direct summands. Their propagated
copies split integrally and lie in the kernel. The resulting
projection kernel summand and the surviving full-label summand have
ranks adding to the total. The retraction onto the surviving part
is zero on the kernel, since it factors through the quotient.
The kernel summand is primitive in the original free top group,
so their direct sum exhausts it.

## 3. A finite check

The [verifier](../../experiments/verification/check_four_row_boundary.py)
reads the certified integral states and checks the identities and
the small kernels. For a terminal labelled complex let $h_k,p_k,q_k$
be the dimensions on the whole complex, the proper-label subcomplex
and the full-label quotient. The long exact sequence gives
$$
 \ell_k+\ell_{k-1}=h_k-q_k+p_{k-1}
$$
with losses initially zero below size zero. The verifier reduces
all three complexes by integral units to zero differentials. Thus
these dimensions and losses have the same values over every field.
The check on the individual summands uses the size shifts of the
verified paths.

~~~sh
python3 experiments/verification/check_four_row_boundary.py
~~~
