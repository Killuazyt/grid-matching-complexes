# Endpoint ranks on four rows

**Internal review, 31 December 2026.** A second AI agent checked the
proofs and wrote new verification programs. There has been no outside
human review. The [local support audit](four-checks.md) covers the
earlier bounds. Here the two crucial points are preservation of a
given rank for *every* remaining length and the transition from a
finite calculation to an infinite sequence.

| Quantity | Main states | Review states | Largest main / review state | Vector identity |
|---|---:|---:|---:|---|
| [Bottom, one residue](../proofs/four-row-bottom.md) | 54 | 61 | 80 / 81 | $A^5(A^3-I)^3c=0$ |
| [Odd top, double remainder](../proofs/four-row-odd.md) | 47 | 59 | 631 / 617 | $A^2(A^4-I)w=0$ |

The identities hold in each representation, with its own matrix
and output vector. The second calculation uses a different horizontal
order, a heap of unit pivots and the largest extra bit to contract a
strict superlabel. For the upper calculation it starts from all
9,940 faces of the four-column remainder. Its scripts use Python 3.10+
with assertions enabled. They read the data from the proof notes.

~~~sh
make check-four
python3 research/reviews/four_bottom.py
python3 research/reviews/four_odd.py --bases
python3 research/reviews/four_odd.py
~~~

## Why the lower cutoff is safe

In one bit the projection in $H^3C\simeq C[4]$ must kill the
differentials of both sets of removed pairs. In particular the
$s_1l$ and $s_3l$ terms cancel in the image of $d(s_3s_1l)$.
The triangular changes of basis use only smaller or equal labels.
The orientation sign permits iterating the one-bit operation in all
four rows. In $H(DK_S)$ a free row gives a pair of equal zero labels
that cancels, leaving a generator on the occupied label. A blocked
row gives an optional bit. This yields $K_{S^c}$ without a shift.
A competing leaf then forces the entering edge on each row of $S$
in the calculation of the future lower bound. With no columns left
the cube is acyclic unless $S=\varnothing$.

Form the mapping fiber on $Z=D(H^2C)[4]$ before dualizing and
applying $H$. The quotient is $H(DK)[1]$, so the sizes that must
vanish in $T^mH(DK)$ are $k,k-1$, of weights $t,t+3$. This explains
the strict inequality in (3) of the bottom proof. After subtracting
a minimum size $r$ the new target is $t-4+3r$.

There is a real failure mode at the selected label itself. Contracting
strict superlabels cannot certify the coordinate there. In an
exploratory run changing the ordering produced a nonunit entry at
that label and the proposed map failed. The main verifier checks
the square of every raw fiber differential. The second verifier
checks the chain map equation on all 32,910 input columns in 327
nonempty fibers with 1,237 cube terms. Both yield the bottom ranks
$1,6,15,27,43$ at lengths $1,4,7,10,13$. The vector identity gives
vanishing third differences from length five in steps of three,
hence the quadratic beginning at seven. The terminal integral
differentials reduce to zero.

## Upper cutoff and the last four columns

The patterns at the two ends have disjoint four-column supports
as soon as $n\ge8$. A pattern covers the full column facing the
interior. Each section uses only internal edges, preserving the
opposite restriction. In (3) of the odd proof the case $r=h=4$
leaves the entire input $C$, including generators with nonempty
label. The differential cannot increase a label. Deleting even one
endpoint in the first column prevents the reflected four-column
pattern. It leaves the shorter pattern unchanged.

The independent run with `--bases` forbids the patterns directly in
81 five-column and 16 four-column tests. It gives 8,825,918 faces,
4,411,972 acyclic pairs, 1,974 critical faces and 222 further unit
pairs. It also verifies the 81 new weight inequalities by minimax.
The upper mapping fiber has subcomplex $K[-1]$. The needed sizes
in the unshifted cube are now $k,k+1$, of weights $u,u+2$. The
new target is $u+3-2s$ after removing minimum size $s$. At the
last four columns the shifted subtractions preserve the target
since $2\cdot3=3\cdot2$.

The independent transfer checks 583,557 map columns in 1,317
nonempty fibers with 29,876 cube terms. It gives double remainders
$0,82,0,82,0,80,0,82,0$ and ordinary odd top ranks
$1,9,41,160,424$. The vector identity makes the remainders
periodic from index two. One must keep the separate value at $m=4$.
Multiplying the resulting rank series by $(1-z^2)(1-z-z^2)^2$
recovers the polynomial in (1). Universal coefficients exclude
torsion one dimension lower because every field gives the same
dimension at the top.

## Explicit bottom spheres

The [local test](../../experiments/verification/check_four_row_bottom_spheres.py)
now requires the full pairing matrix $-I_3$, including all six
off-diagonal entries. In the link the two indicated vertices
constitute a component and another component remains. Collapsing
the boundary join and mapping the components to the two points of
$S^0$ gives the map to $S^3$ with matching insertion signs.

In the [block argument](../proofs/four-row-bottom-spheres.md),
when the incoming center occurs later, the outgoing center is
at the outer end of a left block with sign $+$ or $-$. Its middle
vertical edge is absent and no seam maps to that vertical. Hence
the map factors through a join with a point. This gives a triangular
zero. The count $2q^2+2q+1$ and the cellular approximation bound
$6q+1<8q$ hold from $q=1$ onward. This particular construction
leaves one bottom class at $q=1$ and two for $q\ge2$.
