# The two four-row series one degree below the top

**Internal review, 31 December 2026.** Both proofs use the five ends
$J,D_+,D_-,E_+,E_-$. The finite basis changes and geometric lifting
tools are reviewed [here](four-geometry.md). The conclusions concern
ordinary path products. No priority or human review is claimed.

## End returns and deficit two

In the [even proof](../proofs/four-row-even-second.md), the shift
saved by a state-1 return is measured after moving the full last
column into the gap. The geometric inclusion is tested at the actual
stop, against the whole sublevel. For the two additional returns
from discs the specified coordinate is top-dimensional and has
full label, so its projection is a chain map. Surjectivity of
the map on top homology follows using the equal ranks and freeness
of the two groups one degree lower. This gives an integral section.

An ordinary residual at a disc end can be treated before the last
column by moving that column into the gap. The argument for a zero
gap between a disc exception and an ordinary-grid exception requires
parity. The sum of offsets is odd. The two repeated inputs in a
same-kind exception must also be tested. The ordinary $U-1$ bound
and the later $B-1$ bound are uniform over the subsequent gap by
the 81 local inequalities for each table.

The [additional profile calculation](four_even.py) uses literal
deletions and compatible subsets of leaf edges, then reduces binary
boundary matrices. It agrees on all $99\cdot81=8,019$ terminals
with the integral subquotient calculation. The latter certifies each
profile over every field. The finite induction uses 192 initial
pairs, with a single extra middle column needed at gap thirteen
between disc ends. Its nonzero sphere cases use 94 applications
of Hurewicz, 11 of the ordinary classification and 20 of the end
maps. The last step decreases gap length strictly. The common
suspensions can be chosen separately for each finite induction.

For a second check the scalar recurrence in actual sizes gives the
reported numerator through gap 200. The all-length proof uses the
polynomial identity. On returning to spaces the complement after
removal of the highest spheres has a cofiber model of dimension at
most $4m-1$. The mixed-cell estimate is strict for $m\ge2$ and
$m=1$ has zero rank one degree below the top.

## Deficit three

The [odd proof](../proofs/four-row-odd-second.md) needs the strict
inequality in (7). There are $4-|M|$ forced crossings. The term
$-1$ in (6) also occurs in the improved profile bound (5).
Thus (7) kills cube homology in the indicated size and above.
The fiber sequence preserves all these groups. Every terminal state
is reached from some initial residual. Appending its right delay to
that path gives a valid original pair to which higher vanishing
applies. The terminal alternating count then needs only one boundary
rank. For an odd right-hand side of the size equation no matrix is
used. The delays apply to all later gaps by the full profile
inequality. In particular the 72 vector identities give period
four starting at gap five regardless of the two initial types.

The recurrence check through degree 212 is sufficient because the
difference after cross multiplication has degree at most 212.
The constant terms of both denominators are one. The degree bound
uses the entries of the first adjugate row, whose four rows of
minors have total degree at most 28 even when the row of degree ten
is retained. Terms with different parity vanish identically.

## A second joint equality

The [cofactor check](four_second.py) shares the five-end basis maps,
the return list and the signed residual transfer. It recomputes
the final homology in 10,926 output matrices and 336 short gaps
using the [union quotient](../lemmas/union-seam.md). On these
matrices the new calculation needs up to 52,943 nonzero columns.
All values agree. This count is taken after a different gluing
operation from the one giving 32,589 in the main proof.

The same script reconstructs the forcing polynomial $C'$ from
the actual sizes through length 28. For $d=0,1,2,3$ let $f_d(z)$
be the four proposed series, including $f_0(0)=1$ for the empty
strip. Write $z=x^2$ and

$$
D=(1-z)^5(1+z)^3(1-z-z^2)^4,\qquad
N=D\sum_{d=0}^3 y^d x^{d\bmod2} f_d(z).
$$

This is a polynomial. Write $\Delta=\det A$ and $a$ for the
first row of its adjugate. The program checks in
$\mathbb Z[x,y]/(y^4)$, by exact multiplication,

$$
D\,a C'a^{\mathsf T}=(1-x^4)\Delta^2 N.
$$

Thus the four formulas have a joint check that avoids the degree-212
comparison. It still requires the finite-period and vanishing
arguments in the two proofs. Equality of rational and prime-field
dimensions excludes torsion in the stated degrees by universal
coefficients. No conclusion about still lower degrees follows from
these four series alone.

~~~sh
make check-four-second
python3 research/reviews/four_even.py
python3 research/reviews/four_second.py
~~~
