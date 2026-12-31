# Closing strips with an eight-vertex layer

**[PROVED, computer-assisted]** Use the [local tables](strip-depth.md)
and [two cutting rules](four-row-support.md).
Let $H$ be $Q_3$ or $P_2\square P_4$. For $n\ge3$,
$G=H\square C_n$ satisfies
$$
 |F|+\eta(M(G-V(F)))\ \ge\ \left\lceil(8n-1)/3\right\rceil
 \tag{1}
$$
for every matching $F$. Thus its matching complex has homotopical depth
$\lceil(8n-4)/3\rceil$, connectivity one less, and a spherical integral
class in that degree which stays nonzero under completion. The upper
bound follows from the detection theorem on the spanning open box.

## Opening the last seam

Index $H$ as in the strip certificate. Its two checkerboard colours
are $S$ and $\bar S$, where $S$ has bit mask 105 for $Q_3$ and 153
for the ladder. In the complement of $S$ distinguish position $i=1$
for $Q_3$ and $i=2$ for the ladder. In $S$ distinguish the position
obtained by changing the last binary bit. This bit flip is an automorphism
interchanging colours. All position indices start at zero.

With the closing edges between layers $n$ and 1 removed, let $W$
specify a modification of the first layer by D,R,P as in the strip
proof. At the last layer delete a mask $Z$. Write $w(A)$ for the word
deleting precisely $A$ and $w(A;i)$ for that word with P at $i\notin A$.
The following are the only endpoint estimates needed. Each bounds
$8n-3(|F'|+\eta(\operatorname{lk} F'))$ in the indicated open graph
for every matching $F'$ there.

| First word | Last deletion | Upper bound | Restriction |
|---|---|---:|---|
| $w(A)$ | $A$ | $1+3|A|$ | $A\ne S,\bar S$ |
| $w(S;i)$ | $S$ | 13 | |
| $w(S;i)$ | $S\cup\{i\}$ | 13 | |

The last two lines also hold with the colours interchanged, using
the corresponding distinguished position.

First record all edges of $F$ on the closing seam as marks. Cut
all other closing edges by Rule 0 except at the two distinguished
positions. Record a Rule 0 selection as one further mark, and a
deletion as none. A mark removes the two endpoints and contributes
one unit, either to $|F|$ or as a shift. Skip any edge already lost
to the matching, with no new mark. Thus the non-distinguished positions
have now all been decided.

Unless the three ordinary positions of a single colour are all marked
and the three of the other colour all unmarked, no completion can
produce a full checkerboard colour. In that case finish using Rule 0.
In the exceptional situation, first decide the distinguished position
of the marked colour by Rule 0 if still undecided. Again finish by
Rule 0 unless the marks so far are exactly that whole colour.
If the other distinguished position had already been fixed in $F$,
the mark set would be mixed, so in the remaining case its closing edge
is available for Rule 1, subject to the endpoint convention below.

Rule 1 gives the last two lines of the table, reflecting the open
strip as necessary to put the pendant first. If a remaining matching
edge has already removed an endpoint of this closing edge, orient it
with that absent endpoint first. The branch $(\mathrm P,\mathrm R)$
then gives the unchanged link graph up to an isolated vertex. The
other branch is unnecessary. Ordinary Rule 0 uses only the deletion
branch at such an absent edge. Throughout, the remaining part $F'$ of
$F$ is still a matching of the relevant ambient open graph.
After subtracting three per mark, the bound is one in each case.
The two cutting rules prove (1).

## Finite verification of the table

Write $G_n(W,Z)$ for the open graph just described. For $n=1$ the
two modifications overlap, and deleting the last mask overrides any
first instruction on that vertex. An isolated pendant endpoint has
no effect. Fix a batch $\mathcal B$ of possible last masks. Build an
array $v_n(W)$ bounding
$$
 8n-3\bigl(|F|+\eta(M(G_n(W,Z)-V(F)))\bigr)
 \quad(Z\in\mathcal B)
$$
for every matching $F$ simultaneously. At one layer first compute
an array $a(W)$ using $8-3q(W)$ and all the fixed internal-edge
inequalities, in increasing base-three order. A floor of $-16$ is
harmless. Initialize
$$
 v_1(W)=\max_{Z\in\mathcal B}a(W\text{ with }Z\text{ deleted}).
$$
For each subsequent length use exactly the fixed internal-edge and
seam inequalities of the strip-depth proof with $m=8$, with current
array $v_n$ on the left and $v_{n-1}$ for the suffix. Each entry is
initialized at the largest integer at most $-16$ congruent to $8n$
modulo three. Raise it to satisfy the fixed internal-edge inequalities,
then by steps of three until all required seam tests pass. The cache is
cleared at every length. If a first seam meets the final deletion
mask directly, a fixed crossing there cannot use a deleted vertex.
For a pending crossing with absent right endpoint use the variant of
Rule 1 for a missing right endpoint in the strip-depth proof. This is
the same case as a preoccupied suffix endpoint.

The induction establishing the array bounds is the strip induction
on length and word index. The finite verifier checks all required
start words at each length until two complete arrays in the same
batch, three steps apart, agree. This equality suffices to repeat
the already verified inequalities forever. The values need not be
optimal. The test stops with an error if a passage has not closed by
length 30.

For the first line of the table group last masks by their cardinality,
using only the least representative under the following simultaneous
symmetries of the two ends. For a cube use all binary translations,
and for the ladder use both independent path reversals. Test **every**
start word and last mask in a batch against the common bound.
For the last two lines use singleton batches. The test closes on all
22 batches, reaching length at most 19 for the cube and 18 for the
ladder. A direct second calculation with a separate last mask in each
batch agrees on the endpoint inequalities.

The [eight-vertex verifier](../../experiments/verification/check_closed.cpp)
reuses the strip verification kernel. From the repository root run

~~~sh
make tmp/depth/closed
tmp/depth/closed
~~~

## Partial closures

The same argument works when an arbitrary subset $J$ of the eight
closing edges is present, subject to the following condition. If $J$
contains every position of one colour, it also contains the
distinguished position of the other. Indeed the absent edges contribute
only the unmarked decision. The partial closure still contains the
spanning open box. Permuting by a layer automorphism allows any
prescribed opposite vertex in the cube, and either interior opposite
vertex in the ladder, whenever needed. The condition is sufficient.
