# How many classes survive adding joining edges?

**[PROVED, computer-assisted]** Fix a four-row strip of length $n\ge1$
and a disjoint finite simple graph $H$. For a set $A$ of edges from
the last column into $H$, let $G_A$ denote the resulting graph.
In particular $G_\varnothing$ is the disjoint union. Use the size
grading $h_k(G;R)=\widetilde H_{k-1}(M(G);R)$, with $h_0$ equal to $R$
for an edgeless graph and zero otherwise.

There is a common direct summand of the **diagram** on all the edge
sets $A$, over every commutative coefficient ring $R$ with unit. In size $k$ it is
the constant diagram with value
$$
 \bigoplus_{d\ge0}
 h_{k-(3n-d)/2}(H;R)^{\oplus c_{n,d}},
\tag{1}
$$
using only positive coefficients of the [return series](four-row-returns.md).
All maps in this summand are identities. In particular the same
classes survive every choice of joining edges, including adding
them one at a time in any order.

**Proof.** Use the common suspended labelled equivalence before
installing any joining edge in §§4–5 of the return proof. This
splits off the indicated full-label spheres before considering $H$.
Order *all* possible joining edges once, then the edges of $H$.
For each $A$ omit the cone steps outside $A$. Keep all endpoint bits
needed for later steps, forgetting them at the same positions in
every diagram.

The resulting construction is functorial for $A\subseteq A'$.
Inductively a sublevel inclusion of partial matching models induces
one on both the complex and the subcomplex avoiding the next two
endpoints. When both graphs add the edge, use the induced map of
reduced cones. When only the larger graph adds it, include the old
complex into that cone. A labelled map on the initial strip commutes
with all these operations. The [comparison from suspended simplicial
complexes](homotopy-type.md) is natural here as well. At a step with
the new edge present, collapse the arc from its vertex to the basepoint.
For a step where it is absent, the comparison restricts to the
previous model, as the arc meets it only in the basepoint. Thus the
inclusion on matching complexes is the one in this cone diagram
under the common suspension isomorphisms.

The cone operation preserves the wedge decomposition on the model.
A full-label sphere has no new non-basepoint cell from **any**
joining edge. The subsequent internal edges of $H$ give identical
complexes on this factor for every $A$. Thus the equivalences
give a summand with value (1) and identity maps on homology.
This uses only stable naturality, without choosing compatible
unstable desuspensions.

One can equally well work in augmented chains. Give all edges the
chosen common order and put the newly added edge first in the
orientation. At each step take the chain cone on the compatible
subcomplex. Its new generators satisfy $d(ez)=z-e\,dz$. The
inclusion on generators commutes strictly with the maps induced
on cones by the labelled chain equivalence, including at skipped
edges. Labelled chain homotopies extend with negative sign on
the new copy. The direct sum of full-label factors therefore
also gives (1) directly at the level of chain diagrams. $\square$

## Uniform survival at the top of the disjoint union

Let $K$ be a field, suppose $h_*(H;K)\ne0$, and let
$t=\max\{s:h_s(H;K)\ne0\}$. For fixed $j\ge0$ put
$u=\lfloor3n/2\rfloor$ and $k=u+t-j$. There is a constant $C_j$
independent of $K,H,n,A$ with
$$
 \dim_K \ker\big(h_k(G_\varnothing;K)\longrightarrow h_k(G_A;K)\big)
 \ \le\ \frac{C_j}{n}\dim_K h_k(G_\varnothing;K).
\tag{2}
$$
The same estimate holds for the dimension of the **sum** of all
these kernels inside the common domain. In particular $H$ is allowed
to vary with $n$. When $H$ has zero reduced homology the source is
zero in every degree.

**Proof.** Write $\epsilon=n\bmod 2$, $b_s=\dim_K h_s(H;K)$, and
$\beta_{n,d}$ as in the [two-term expansion](four-row-asymptotic.md).
The matching complex of the disjoint union is the simplicial join.
Its augmented chain complex is the tensor product in size grading.
The field Künneth formula and the upper degree bounds give
$$
 \dim_K h_k(G_\varnothing;K)
    =\sum_{i=0}^j \beta_{n,2i+\epsilon}(K)\, b_{t-j+i}.
$$
The dimension of (1) is the same sum with $c_{n,2i+\epsilon}$ in
place of $\beta_{n,2i+\epsilon}(K)$. By the [growth calculation](four-row-growth.md)
and the two-term expansion,
$$
 0\le\beta_{n,2i+\epsilon}(K)-c_{n,2i+\epsilon}
 \le (C_j/n)\,\beta_{n,2i+\epsilon}(K)
 \qquad(0\le i\le j)
$$
for all sufficiently large $n$, uniformly over fields. Take the
largest constant for the finitely many $i$ and both parities, then
increase it to cover the finitely many small $n$ by the trivial
bound. Every kernel lies in the same complement of (1), proving
the assertion. Equivalently, their sum is the kernel for the full set of
joining edges, since the map to that last object factors through
every intermediate object and the last object is among the indices. $\square$

The estimate concerns the part coming from the disjoint union.
New classes in $G_A$ can occur above or beyond these summands.
