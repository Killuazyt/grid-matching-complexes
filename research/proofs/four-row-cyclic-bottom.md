# Bottom torsion for four-row strips with a permutation seam

**[PROVED, computer-assisted]** Let $X_n^\sigma$ be the
matching complex of the $4\times n$ grid with the four additional
edges $(i,n)(\sigma(i),1)$, where $\sigma$ is **any** permutation
of the rows $1,2,3,4$. The straight and half-twisted strips correspond
to the identity and row reversal respectively.

**Theorem.** Let $n=3q+1$ with $q\ge1$. All 24 complexes are exactly
$(4q-1)$-connected. Write
$$
 \mathcal E=\{\sigma:\sigma(\{2,3\})=\{1,4\}\}.
$$
For $q\ge2$, the first nonzero homotopy and reduced integral
homology groups are
$$
 \boxed{\displaystyle
 \pi_{4q}(X_n^\sigma)\cong
 \widetilde H_{4q}(X_n^\sigma;\mathbb Z)\cong
 \begin{cases}
   \mathbb Z^2 & \sigma=\mathrm{id},\\
   \mathbb Z\oplus\mathbb Z/3 & \sigma\in\mathcal E,\\
   \mathbb Z/3 & \text{otherwise}.
 \end{cases}}
 \tag{1}
$$
For $q=1$ the same table applies except that $(12)(34)$ and
$(13)(24)$ both give $\mathbb Z^2$.

In particular, the straight and half-twisted closures have bottom
groups $\mathbb Z^2$ and $\mathbb Z/3$ respectively for **every**
$q\ge1$. In each case with torsion there is a nonzero mod-three
Bockstein from dimension $4q+1$ to $4q$. The proof keeps both
ends of the strip and allows every permutation at the final step.
The [Moore space argument](four-row-moore.md) splits off the
order-three term geometrically and proves its persistence under all
further edge additions. The calculation here reduces all lengths in
this progression from seven onwards to the same 53 labelled
chain complexes. Just two contribute in the bottom size.

## 1. Eight labels and permutation closures

Use augmented integral chains graded by matching size $k$, thus
homology dimension $k-1$. Use the operations of the
[bottom-rank proof](four-row-bottom.md), now with two sets of four
bits each. A label is a pair $(L,R)$ of occupied row sets in the
first and last columns. A differential or labelled map may only
decrease both sets by inclusion. Translation by $r$ is written $[r]$
and uses the same differential, up to the usual sign isomorphism.
Write $T_R$ for appending one column at the right. Write $H_R,H_L$
for the horizontal operations at the two ends. The dual $D$
transposes the differential, negates sizes and complements all
eight bits. All operations on distinct ends commute up to the
permutation signs of the new edges. The one-bit identity of that
proof gives
$$
 H_L^3\simeq[4],\qquad H_R^3\simeq[4].
$$
These equivalences respect the other four bits throughout.

For closure let $P_\sigma$ retain the quotient on generators with
$$
 R\cup\sigma^{-1}(L)=\{1,2,3,4\}.
 \tag{2}
$$
All others span a subcomplex. This quotient computes addition of
the four last edges followed by forgetting labels. Indeed before
taking the quotient, the generators failing (2), together with
**all** their copies using new edges, form a subcomplex when (2)
is tested on the old labels. Filter it by initial size. The
associated pieces for a fixed initial generator are contractible
cubes on the nonempty set of available new edges. The quotient
leaves precisely (2), where no new edge is available. This is the
[union argument](../lemmas/union-seam.md) with both ends on the
same complex. Both the quotient and the operations of appending
edges preserve labelled chain homotopy equivalences and sequences
split as labelled graded groups.

For a dual state $Z$ put
$$
 Y(Z)=H_LH_R D Z .
$$
For a target $t$ we ask for all integral homology of
$P_\sigma T_R^hY(Z)$ in sizes $k$ satisfying
$$
 4h-3k\ \ge\ t \qquad (h\ge0).
 \tag{3}
$$
For the ordinary two-column labelled chains $C_2$ we start with
$Z=D(H_R^2 H_L^2 C_2)[8]$ and $t=-7$. Thus $Y(Z)\simeq C_2$,
and (3) says $4n-3k\ge1$ at $n=2+h$. For a step replace
$$
 Z\ \longmapsto\ D(H_R^2 T_R H_R D Z)[4],\qquad t\longmapsto t-4 .
 \tag{4}
$$
Applying $Y$ to the new state gives $T_RY(Z)$ up to equivalence,
using $H_R^3\simeq[4]$ and commutation with the left end. A direct
summand $Z_j[r]$ in the dual state has associated target $t-3r$,
since $Y(Z_j[r])\simeq Y(Z_j)[-r]$.

## 2. Bounds for two-ended cubes

Use $K_a$ for the four-bit cube with bottom label $a$. Its basis
has labels $a\cup U$ for $U\subseteq a^c$ and sizes $|U|$ with
alternating deletion boundary. Use the same notation for eight bits
when the index is a pair. Thus the eight-bit cube is the exterior
tensor product of its two factors, up to choice of bit order.
The identity $H(DK_s)\simeq K_{s^c}$ of the bottom-rank proof shows
that $Y(K_S)$ has right cube $K_a$ and left cube $K_b$ for
$$
 S=(S_L,S_R),\qquad a=S_R^c,\quad b=S_L^c .
$$

We describe a finite bound on $4h-3k$ for the homology of
$P_\sigma T_R^hY(K_S)$. After relabelling the left end by
$\sigma^{-1}$, the two cubes meet across $h$ new columns. First assume
$h\ge1$. The rows outside $a$ have available old right endpoints,
each carrying a pendant edge and competing with exactly one crossing
edge into the first new column. The other rows on this side are
blocked. The same description at the opposite side uses $\sigma^{-1}(b)$.
This realizes the exterior cube product, with independent pendant
edges. By the leaf rule each available old endpoint forces the
crossing edge and deletes its new endpoint at size cost one. If
$h=1$ and two required edges conflict, after the first choice the
other pendant edge is isolated and the result has zero homology.
In every remaining case we obtain a strip of $h$ columns with the
first column restricted to rows $a$, the last restricted to rows
$\sigma^{-1}(b)$, and size shift $8-|a|-|b|$.

Let $W_a$ be the four-letter word with R on $a$ and D elsewhere.
The [certificate](../../experiments/certificates/four-row-cyclic-bottom.json)
contains integers $V_b(w)$ for all 16 sets $b$ and all 81 words
$w$ over R,D,P. As in the
[support proof](four-row-support.md), a P adds a pendant edge.
For the $h$-column strip with first word $w$ and last word $W_b$,
$$
 H_k\ne0\quad\Longrightarrow\quad4h-3k\le V_b(w).
 \tag{5}
$$
For $h=1$ both modifications act on the one column, with deletions
taking precedence. The verifier checks this forest by the exact
leaf rule. For the induction step it cuts off the first column.
Across each active row it uses Rule 0 or Rule 1 of the support proof,
allowing Rule 1 with the two sides exchanged. If a complete branch
has first-column size $s$, total crossing shift $j$ and new left
word $v$ in the suffix, the required inequality is
$$
 4-3(s+j)+V_b(v)\le V_b(w).
$$
Both branches of each choice must succeed. The choice may depend
on all earlier outcomes. If $w=W_a$, a second permitted proof is
the same direct test after reversing the columns, with
$V_a(W_b)\le V_b(W_a)$. This test still uses the induction hypothesis
only on **shorter** strips. If $h=2$ and the far end has deleted
a suffix vertex, the choices still work. Rule 0 allows the branch
without the edge. A branch with a pendant at the missing vertex has
no such pendant in the resulting word. In the orientation of Rule 1
with the first branch deleting the missing vertex, its other branch
already gives the original graph. In the other orientation the
cofiber argument of the support proof applies. This proves (5) over
each field. The integral vanishing follows from finite generation
and universal coefficients.

At $h=0$, use the union quotient directly. For one bit, two fixed
occupied labels give size zero. A fixed label and an optional bit
give an acyclic pair. Two optional bits give a rank-one group in
size one, by retaining every pair except the empty pair. Tensoring
over the rows, nonzero homology requires $a=\sigma^{-1}(b)$ and then
has size $4-|a|$.

Consequently define $p(a,b)$ as $V_b(W_a)-3(8-|a|-|b|)$,
taking its maximum with $-3(4-|a|)$ if $a=b$. The common bound is
$$
 p_S=\max_{b':\,|b'|=|b|}p(a,b').
 \tag{6}
$$
This applies to every permutation, including an empty future gap.
The permutation acts on a cube of independent pendant edges here,
so it need not preserve the vertical edges of a physical column.

## 3. Truncation and the period-three calculation

At a dual state $(Z,t)$ consider a labelled chain map from $Z$ to
a sum $K$ of terms $K_S[d]$ satisfying
$$
 p_S+3d<t.
 \tag{7}
$$
Replace $Z$ by its mapping fiber $Z'=Z\oplus K[-1]$, whose
differential is $(z,u)\mapsto(d_Z z,fz-d_Ku)$. As in the
bottom-rank proof, dualizing and applying both horizontal operations
gives a graded-split exact sequence with terms
$$
 Y(Z),\qquad Y(Z'),\qquad Y(K)[1].
$$
For each future gap $h$, apply $P_\sigma T_R^h$. The term
$Y(K_S[d])\simeq Y(K_S)[-d]$ can only give homology at
$4h-3k\le p_S+3d$. Thus $P_\sigma T_R^h Y(K)$ has zero homology in
sizes $k,k-1$ whenever (3) holds. The exact sequence proves that
the entire range (3) is preserved by the replacement.

For the calculation use nine successive collections of cubes, one
for each cardinality $0,\ldots,8$ of $S$. At a given cardinality
use a term for each generator with this label size satisfying (7),
where $d$ is its chain size. The chosen generator maps to the
bottom cell of its own cube. At strictly larger labels, the component
for $S$ is obtained inductively on chain size by applying the map
to the boundary, then inserting the first available bit of the
larger label outside $S$. A repeated bit gives zero. All other
values are zero. The verifier checks the complete fiber differential
for grading, labels and square zero over the integers. This verifies
the map identities including those at the selected labels.

We perform this truncation initially and after each step (4).
Between operations use unit cancellations and integral changes of
basis within one size and label, as in the
[lower chain calculation](four-row-lower.md). The verifier may
leave nonunit entries within a label. It does not infer vanishing
of any of those entries. All later operations use the resulting
signed matrices and every raw fiber must pass its square-zero test.

After five steps the seven-column model has 777 generators at
target $-27$. The certificate gives a decomposition into translates
of members of a list of 53 states $(Z_i,t_i)$, indexed from zero.
For each state it also provides the decomposition after three more
steps, at target $t_i-12$. Each decomposition gives explicit inverse
integral basis maps checked on every generator in both directions
for size, labels, differentials and inverses. Every occurrence of
$Z_j[r]$ at target $t$ satisfies $t_j=t-3r$.

The two distinguished states $Z_{36}$ and $Z_{34}$ have 340 and
16 basis generators respectively, both at target zero. The
verified transitions have the following properties.

* In the seven-column model each distinguished state occurs
  once, translated by $-9$.
* After three columns from $Z_{36}$ the entire output is
  $Z_{36}[-4]$. After three columns from $Z_{34}$ the output
  contains one $Z_{34}[-4]$ and no $Z_{36}$.
* No other state produces either distinguished state.

Thus at every length $7+3s$, $s\ge0$, both occur once, translated
by $-9-4s$. In physical chains this raises size by $9+4s$.

For the terminal calculation apply $P_\sigma Y$ to each state.
All $t_i$ are multiples of three. After integral unit cancellations
no state has a generator below size $-t_i/3$. At that size the
checker finds the following presentations.

| State | Permutation | Bottom generators | Incoming boundary image |
|---|---|---:|---|
| $Z_{36}$ | Identity | 2 | Zero |
| $Z_{36}$ | Any nonidentity | 1 | $3\mathbb Z$ |
| $Z_{34}$ | $\sigma\in\mathcal E$ | 1 | Zero |
| $Z_{34}$ | $\sigma\notin\mathcal E$ | 0 | Zero |
| Others | All | 0 | Zero |

The four-column case is computed directly by adding two columns
to $C_2$. There is nothing below size five. At that size there
are two generators for $\sigma\in\mathcal E$ or the identity,
and one for every other permutation. The incoming matrix is zero
for the identity and the two exceptional permutations listed
after (1). In all other cases it has rank one with entries of
greatest common divisor three. The checker uses the vanishing
of every two-row minor whenever there are two generators.

This proves the homology assertions of (1). The Bockstein statement
follows from the coefficient exact sequence. The image of the
integral connecting map contains the summand of order three, and
reduction on that summand is injective.

## 4. Connectivity

Each of the underlying graphs contains a matching $M$ of $2n\ge8$
vertical edges. Fix $v\in M$. Each graph edge is disjoint from
some member of $M$ other than $v$, so the matching complex is
connected. To contract an edge loop with consecutive vertices
$e_i$, choose $w_i\in M$ distinct from $v$ and disjoint from $e_i$.
For each $i$ the loop
$$
 v,\ w_i,\ e_i,\ e_{i+1},\ w_{i+1},\ v
$$
lies in a cone. Indeed the five listed graph edges meet at most
$1+1+2+2+1=7$ members of $M$. An untouched member cones off
this loop in the matching complex. The paths from $v$ through
$w_i$ to $e_i$ cancel in consecutive contractions, proving simple
connectivity by simplicial approximation. Hurewicz now gives
(1) and the exact connectivity. $\square$

## Reproduction

Use the standard library of Python 3.9+ from the repository root.

~~~sh
python3 experiments/verification/check_four_row_cyclic_bottom.py
~~~

The [verifier](../../experiments/verification/check_four_row_cyclic_bottom.py)
checks the two-ended bounds, all raw fibers, all 54 decompositions
and the terminal presentations for every permutation. Deterministic ordering of incident
columns makes the signed bases reproducible across interpreter
versions. On the review machine it took 20.71 seconds with Python
3.12.14 or 34.77 seconds with Python 3.9.6, using less than 210 MiB
peak resident memory.
