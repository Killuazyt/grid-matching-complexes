# A clipped square tube and a family of three-dimensional boxes

**[PROVED, computer-assisted]** Write $D(G)=\min_F(|F|+\eta(M(G-V(F))))$ over all matchings $F$,
where $\eta=2+\operatorname{conn}$, with the empty realization assigned
zero and a contractible space assigned infinity. We use the two cuts and
the join estimate in [§1 of the four-row support proof](four-row-support.md).
For the conversion to depth and sharpness see [the layer theorem](strip-depth.md)
and [the detection argument](detection.md#consequence-for-rectangular-boxes).

**Tube lemma, computer-assisted.** Put $Q_n=P_2\square P_2\square P_n$.
If $S$ is an arbitrary subset of one fixed $P_2\square P_n$ face, then
$$
 8n-6D(Q_n-S)-3|S|\le 2. \tag{1}
$$

**Corollary.** For every $a\ge0$ and $n\ge1$, the box
$P_2\square P_{3a+2}\square P_n$ on $N=2(3a+2)n$ vertices satisfies
$D\ge\lceil(N-1)/3\rceil$. This estimate persists if **any** subset of
the edges between the last two layers and the preceding $3a$ layers
is omitted. For the unaltered box the detection theorem supplies the
sharp upper bound and the first nonzero reduced integral homology.

To see this, let $J$ be any finite simple graph of order $m$. In
$P_{3a}\square J$ delete $t$ arbitrary vertices of its last layer.
The remaining graph $Y$ satisfies
$$
 2D(Y)+t\ge 2am . \tag{2}
$$
Indeed, in the divisible-side partition of Jonsson, all deletions
affect only ends of triples. Ask the edges between centres. When
two centres are removed, take the two parallel pairs of ends,
omitting deleted vertices. An intact centre and its surviving
ends form one part. The cost is at most $am$ parts. The partition
lemma for the rectangle now gives
$D(Y)\ge\lceil(3am-t-am)/2\rceil$. This argument also allows
deletions at both extreme layers.

For $a>0$ cut the interface between the $3a$ layers and $Q_n$ by
Rule 0. Preselect fixed matching edges there, then cut the remaining
edges in the link. Skip any edge absent due to the fixed matching.
If $t$ edges are selected in total, their endpoints delete $t$ vertices
on either side. In particular the tube loses a set $S$ of the specified
form with $|S|=t$. Apply (1), (2) with $m=2n$ and the join inequality.
The lower bound on the original quantity is at least
$$
 t+(2an-t/2)+(8n-2-3t)/6=(N-1)/3.
$$
This includes the cost of the fixed crossing edges. For $a=0$ simply
take $S=\varnothing$ in (1).

## The transfers used for (1)

The tube is read from a square end, possibly reversing the long
direction. Number each square by two binary digits $i=0,1,2,3$.
The exposed face consists of positions 0 and 1 in each square.
Write a clipping pattern as a word of masks $t\in\{0,1,2,3\}$,
one per square, marking the deleted exposed vertices. For an initial
square word $W\in\{\mathrm D,\mathrm R,\mathrm P\}^4$ use the ordinary
strip conventions of deletion, retention and retention with a new leaf.
A clip overrides either other instruction, with isolated leaves ignored.
A table $v$ bounds $8n-6D-3|S|$ for the corresponding graph if its
entry $v(W)$ bounds that expression at every $W$.

For a front modification $W$, write $W-t$ for setting the positions
in $t$ to D, and define $C_t v(W)=v(W-t)-3|t|$. This incorporates
a clip into an as yet unclipped first square.

We give the entire transfer specification. A new block has $b=1$ or
2 squares. Its unmodified graph is a square or the three-cube,
respectively. Its front square has the word $W$. If $b=2$, allow
each back vertex independently to be deleted or retained. Initially
no back vertex has an extra leaf for $b=2$. A block instruction $P$
specifies this data. Its graph is denoted $G(P)$.

For a local graph $C$ use exactly the lower bound $q(C)$ on its
matching-complex index in the strip-depth proof. For clarity, with
an added leaf, choose the largest numbered vertex carrying one and
take the minimum of $1+q$ on deleting the two ends of each competitor
of that leaf edge. With no added leaves use zero on the edgeless
graph, infinity on a graph with a single-edge component, and otherwise
the maximum over all edges of the Rule 0 lower estimates.
Replacing any infinite value by 40 is harmless.

In increasing order of instructions, compute an upper estimate $x(P)$
for the score before the back clip fee. Always take the maximum of
the following entries.

* A harmless floor $-70$.
* $x(P')-6$ for every fixed internal edge, including a leaf edge.
  Form $P'$ by deleting its endpoints in the block. The radix-three
  word and the back live mask only decrease.
* If there is no suffix, take $8b-6q(G(P))$. Otherwise use the following
  seam estimates.

For each subset $T$ of live back positions, first delete those
positions on both sides of the seam, starting the suffix at R in
the other positions. For each pending choice use Rule 0 or Rule 1
as in the strip-depth proof. At a terminal node of the cut tree take
$v(Z)-6q(C)$ for the prescribed suffix table $v$, suffix word $Z$
and remaining block $C$. At each earlier node take the minimum over
choice of position and rule of the maximum of its two children,
subtracting six from the Rule 0 selection child. If the resulting
root value is $z_T$, include $8b-6|T|+z_T$ in the maximum defining
$x(P)$.

The transfer is valid by the same induction on block instruction as
in the strip-depth proof. Fixed internal matching edges are removed
first. The remaining fixed matching uses precisely some seam set $T$
and a suffix matching. If a suffix endpoint is already occupied by
that matching, or is missing due to a clip, use just the deletion
branch of Rule 0. Rule 1 is valid by its missing-endpoint case.
The added leaf at a deleted suffix vertex disappears up to an isolated
vertex. Larger sets of tested fixed seams than are actually possible
only weaken the bound. The terminal block has no fixed internal
edge left, so $q$ is used for its index. No exact local homology
calculation is required.

For $b=1$ let $A(v)(W)=x(P)$, and for $b=2$ let
$B_t(v)(W)=x(P)-3|t|$ when the back deletion mask is $t$. Write
$A_0,B^0_t$ for the corresponding transfers with no suffix.
Thus $B_t$ charges a clip on its **second** square. In both cases
the first square remains unclipped until a $C_t$ is applied.

## Finite closure

Use states $(X,(Y_t)_t)$ and an additive offset $h$. After a fixed
suffix has been read, $X+h$ is valid for adding one unclipped
square in front of it. Each $Y_t+h$ is valid for adding two squares
in front, the second clipped by $t$. Initially use $A_0,(B^0_t)_t$
and $h=0$.

To read $t$, first set $z=C_t X$ and $g=z(\mathrm R^4)$.
Require $h+g\le2$. This is precisely the check for terminating the
pattern here. For any table write $[v]_a=\max(-24,v-a)$ entrywise.
Set $v=[z]_g$, then compute
$$
 U=\min\big(A(v),Y_t-g\big),\qquad r=U(\mathrm R^4).
$$
The successor state and offset are
$$
 \big([U]_r,([B_s(v)]_r)_s\big),\qquad h+g+r .
$$
Indeed $v+h+g$ bounds the clipped suffix just read. The one-square
transfer of this bound and the previous two-square estimate for
mask $t$ bound the same graph with the same clip fees. Their
pointwise minimum remains valid. The new two-square bounds are
obtained directly from $v$. Flooring is always an increase of an
upper estimate. The transfers use the normalized input and carry
the common offset through every seam inequality, including those
for fixed edges. The floor $-70$ only enlarges the maximum in such
a transfer. Thus it need not commute with translation.

For each exact state retain the largest offset reached. All smaller
ones are dominated, since the successor state and the increment
are independent of the offset. Equivalently, a terminating computation
exhibits a finite set of upper offsets closed under all four transitions,
each meeting the stopping test. Every pattern of every positive length
is therefore covered.

The [standalone C++17 verifier](../../experiments/verification/check_two_layer_cycle.cpp)
builds the two transfers and checks these inequalities. There are
4,096 and 104,976 rows in the two seam recursions. At far mask zero
the computation closes after 23 rounds, with 646 states retained
in the dominance table. No precomputed data are read.

## Periodic and twisted long directions

The clipped tube estimate (1) also holds for
$P_2\square P_2\square C_n$, $n\ge3$. It continues to hold if
the four closing edges instead use the flip $i\mapsto i\oplus1$
on one end. This is the same as taking the product of $P_2$ with
a two-row strip whose ends are joined by a half twist. Consequently
the box corollary holds with the long path replaced by a cycle, or
with $J=P_2\square P_n$ replaced by this twisted strip on $2n$
vertices. In each case the spanning open box supplies sharpness.

Here is the additional verification. On the open tube allow a
deletion mask $B$ on the far square, in addition to arbitrary clips
on the exposed face. The far mask has no clip fee of its own.
In $A_0$ set its letters to D. In $B_t^0$ use $B\cup t$ as the
back deletion mask and subtract $3|t|$ as before. For $n\ge3$
record the maximum, denoted $p_B(W)$, of $h+(C_t X)(W)$ in the
stopping test. Do not use dominance between the first two rounds
and subsequent rounds. The combined checker
`check_two_layer_cycle.cpp` verifies the following inequalities for $w(A)$
deleting exactly $A$, and $w(A;i)$ replacing R by P at $i\notin A$.

* $p_A(w(A))\le2+6|A|$ unless $A=4,6,8,9$, with masks in decimal.
* For $A=4,6$ take $i=0$, and for $A=8,9$ take $i=1$. Then both
  $p_A(w(A;i))$ and $p_{A\cup\{i\}}(w(A;i))$ are at most $1+6|A|$ in the output. The test only requires $2+6|A|$.

The checker takes all 16 masks with no symmetry reduction and closes
in at most 30 rounds. There are 947 distinct normalized inputs to
the transfers across all runs.

First consider untwisted closure. Preselect closing edges in the fixed
matching, then cut the remaining closing edges in the link. Each
marked position, whether fixed or selected by Rule 0, costs one
unit and deletes its two endpoints. Resolve positions 2 and 3 by
Rule 0. If both or neither are marked, all completions satisfy the
first estimate, so finish by Rule 0. If exactly one is marked, leave
the low position $i$ with the same parity as that mark to the end,
resolving the other low position by Rule 0. A preselected $i$ already
ensures the first estimate. Otherwise use Rule 1 there, obtaining the
two estimates of the second item after reversing the strip as needed.
If an endpoint is already missing due to clipping or the fixed matching,
orient the added pendant at that endpoint in the branch keeping both
vertices, which then gives the unchanged link up to an isolated vertex.
When using Rule 0 at an absent edge take only the deletion branch.
Subtracting six per mark gives (1).

For the flip, the one-end masks become $A$ and $\pi A$, where
$\pi(i)=i\oplus1$. To see that the same estimates apply one needs
the mixed endpoint tests, since applying the flip simultaneously at
both ends alone does not identify the two graphs. For each mask use
the better of the two orientations for Rule 0. In the four exceptional
cases verify the two pendant-on-one-end estimates separately and at
least one of the Rule 1 estimates with the additional deletion on
the opposite end. These are the extra tests in the combined checker.
The same decision tree applies, with the far position $\pi(i)$
corresponding to $i$.

Either proof also permits an arbitrary subset of the four closing
edges, provided the presence of position 2 implies that of 0 and
the presence of 3 implies that of 1. Positions refer to the near
square before any flip. This condition supplies the edge for Rule 1
whenever both endpoints are present.
