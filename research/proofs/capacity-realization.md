# Torsion with growing capacity in a single prescribed degree

**[PROVED, internal review]** Use $p=i+1$ and $L$ as in the
[upper bound](annihilator-lex.md). Capacities here are all equal
to the positive integer $d$. In the following limits the constants
are independent of both integers.
$$
\begin{aligned}
 L(b_{i,d}^{\mathrm{pl}})&=\Theta(p/d)
                    &&\text{as }p/d\to\infty,\\
 L(b_{i,d}^{\mathrm{sp}})&=\Theta(p/d^2)
                    &&\text{as }p/d^2\to\infty.
\end{aligned}
$$
The first line allows planar multigraphs, the second requires simple
planar graphs. The lower bounds hold with **one** bipartite graph
per pair $p,d$, without loops and with bounded pathwidth. Even the
largest order of one torsion element has the asserted double
logarithmic growth. For simple bipartite graphs without a planarity
condition we obtain a lower bound $\Omega(p/d)$ for $p\ge C d^2$
and $p/d$ sufficiently large, with an absolute $C$.

## 1. Specifying a suspended matching complex

Start from a graph $H$ with an edge. Add auxiliary vertices and
edges so that

* each old vertex receives $d-1$ additional incidences from the
  auxiliary vertices,
* each auxiliary vertex has degree $d$ counting these edges, edges
  between auxiliary vertices, and any additional ordinary leaf
  edges used to fill the degree,
* finally one further designated leaf is added at each auxiliary
  vertex.

Let $s$ count all edges added before the designated ones. Every
one of those $s$ edges must meet an auxiliary vertex. Then
$$
                    M_d(G)\simeq\Sigma^s M_1(H).
                    \tag{1}
$$
In fact collapse the union of closed stars of the designated
edges. Their restrictions at different auxiliary vertices are
independent, so intersections are the stars of the corresponding
sets. As in [the saturation argument](annihilator-lex.md#3-forcing-saturation-and-removing-multiplicities),
outside that contractible union all auxiliary vertices are
saturated without using designated edges. This forces all $s$
edges and leaves exactly capacity one at every old vertex.
The quotient is the join of their simplex with $M_1(H)$ with the
boundary-simplex join collapsed, giving (1). In the absence of
auxiliary vertices use the identity. With no original vertices
and $s>0$ the same argument gives $S^{s-1}$.

Here are three choices for an $m$-vertex $H$.

1. **Planar with parallel edges.** For each old vertex use a
   separate auxiliary vertex joined by $d-1$ parallel edges and
   give it one ordinary leaf before the designated leaf. Then
   $s=dm$.
2. **Simple planar.** For each old vertex use $d-1$ separate
   auxiliary neighbours, each completed by $d-1$ ordinary leaves.
   Then $s=d(d-1)m$.
3. **Simple bipartite.** Split each shore into groups of size at
   most $d$, using at most $m/d+2$ groups in total. Give each group
   $d-1$ new common auxiliary neighbours, filling each auxiliary
   degree to $d$ with ordinary leaves. Here
   $s\le(d-1)m+2d(d-1)$.

The original graph is assumed to have the indicated properties in
each case. All additions in the first two cases preserve bipartiteness
and allow a planar embedding locally at each old vertex. A path
decomposition of the original graph can be enlarged by a constant
number of places, by keeping a bag containing the old vertex
while processing one new neighbour and one of its leaves at a
time. The same bound need not hold for the third construction.

## 2. All residues

Taking a disjoint union with a graph whose complex is $S^{a-1}$
adds $a$ to the homological size, because the operation on
complexes is join. A star of degree $d+1$ contributes $d$.
Two auxiliary vertices joined by $t$ parallel edges, $0\le t\le d$,
completed to $d$ with ordinary leaves and then given one designated
leaf each, contribute $2d-t$ by (1) with empty input. These are
loopless bipartite planar graphs of bounded pathwidth.

Thus in the multigraph class we can add any size at least $d$.
In the simple class we can add any size at least $2d^2$ using
just $d$ and $2d-1$. Indeed to add $a$ choose $0\le j<d$ with
$j\equiv-a\bmod d$ and use $j$ copies contributing $2d-1$.
The remaining size is nonnegative and divisible by $d$. For
$d=1$ the star alone works.

## 3. Lower bounds

Use the [simultaneous construction](simultaneous.md#4-double-exponential-order-in-a-single-group).
For every large integer $u$ it gives a simple planar bipartite
graph of bounded pathwidth on $m\le K u$ vertices and an
ordinary matching size $p_0\le K u$ at which there is a Moore
wedge summand with order at least $2^{2^{u-1}}$. Here $K\ge1$
is absolute. For the first, second and third constructions
respectively take
$$
 u=\left\lfloor\frac{p}{8Kd}\right\rfloor,\qquad
 u=\left\lfloor\frac{p}{8Kd^2}\right\rfloor,\qquad
 u=\left\lfloor\frac{p}{8Kd}\right\rfloor .
$$
In the first two cases $p_0+s\le p/4$. In the third case
$p_0+s\le p/4+2d^2$. For the first case assume $p/d$ large.
For the second assume $p/d^2$ large. For the third take
$p\ge8d^2$ and $p/d$ large. These hypotheses suffice respectively
for the required padding to size $p$. Suspension preserves the
Moore summand with its degree shifted. This proves all the lower
bounds. The matching planar upper bounds are [purely algebraic
estimates](annihilator-lex.md).

The word “size” here always means one more than homological
degree. There is no bound independent of $p,d$ on the number
of graph edges or vertices required.
