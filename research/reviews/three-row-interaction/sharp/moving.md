# A cyclic variant of the arbitrary-onset construction

This appendix sharpens the generator count *within a specified construction*. A separate [three-level theorem](valley.md) gives an unrestricted minimum for a family of adjacent changes.

## The staircase for one element is already minimal

Suppose $d(0)=0$, all increments are zero or one, and $d$ is eventually constant. In a finite abelian $p$-group let the order of $y$ modulo $p^j X$ be $p^{d(j)}$. A cyclic coordinate of order $p^n$ and valuation $v$ contributes the exponent $(\min(n,j)-v)_+$, and $d(j)$ is the maximum of these numbers. If $d(t-1)<d(t)=d(t+1)$, a coordinate attaining the maximum at $t$ must have $n\ge t$ by the first inequality and $n\le t$ by the equality. Thus every endpoint of a run of unit increments forces a distinct cyclic factor of that exact order. The construction in the original staircase lemma takes precisely one such factor per endpoint, with $v=t-d(t)$. The minimum number of generators of $X$ for this one-element problem is exactly the number of runs.

## A circle of independent elements

Let $S=\max_j s_j>0$, $K=S+1$, $s_0=0$, and $c_j=\#\{1\le t\le j:s_t<s_{t-1}\}$. On the directed circle of $K$ sites choose an arc $A_j$ of $s_j$ consecutive sites. Start empty. On a rise enlarge the arc, on a fall shrink it, and on a plateau preserve it. Thus consecutive sets are nested in the appropriate order. Put
$$
 d_i(j)=c_j+\mathbf1_{i\in A_j}.
$$
These order exponents have increments zero or one. Use the staircase construction for one distinguished element $y_i$ in each of $K$ independent groups, and take the pairs
$$
 (y_i,y_{i+1})\qquad(i\in\mathbb Z/K\mathbb Z).
$$
At a fixed level, multiplication by $p^{c_j}$ exhibits a standard string on the active arc. At least one site is inactive. If a combination of the pairs has second component in the elementary span of the active states, the coefficient of each pair must be divisible by $p^{c_j}$ because the targets lie in independent groups. Backward induction proves that the displayed string is the full restriction to states on zero-return paths. When the arc is empty the relation has injective second projection. More generally, if the active set is a proper union of disjoint arcs, the same construction gives one elementary string for each maximal active arc.

Thus a single arc realizes the same one-string array, the same minimum $S+1$ columns and the same minimum exponent as the original note. All order increments end by the first index of the final constant tail.

## The best placement under these rules

At a rise add sites at the right end, and at a fall delete sites at the left end. When an arc becomes empty keep the position where the next rightward addition would occur. This prescription minimizes the number of degree-zero generators under the preceding two-order rule and the independent-coordinate hypothesis.

Indeed, let $I_j$ be the set of sites whose order exponents increase at step $j$, with $I_0=\varnothing$. The optimal generator count for the chosen sets is
$$
 \sum_{j\ge1}\bigl(|I_j|-|I_j\cap I_{j-1}|\bigr).
$$
This follows from the one-element minimum applied separately to every coordinate. At a rise $I_j$ is the set added, at a fall it is the complement of the deleted set, and at a plateau it is empty. Hence the cardinalities $|I_j|$ are fixed. Consecutive rises give disjoint sets. For consecutive falls the deleted sets are disjoint, so the overlap is fixed as well.

For a rise of size $b$ followed by a fall ending at $s_j$, the overlap is at most $\min(b,s_j)$. Deleting the oldest sites first attains this bound. For a fall followed by a rise of size $b$, the overlap is at most $\min(b,K-s_{j-2})$. Only sites outside the arc before the fall can contribute. Adding at the right visits these sites before any just deleted at the left, attaining this bound too. These local maxima hold simultaneously, even across an empty intermediate arc. They prove the claimed optimization. The same upper bounds on each overlap apply without the contiguity requirement.

The fixed suffix used in [the original construction](../profiles/arbitrary.md) is one admissible schedule for the order exponents. The moving arc therefore never uses more degree-zero generators. The cyclic treatment can save generators, for example at $s=(2,1,2,2,\ldots)$ it uses three in place of four. No unrestricted generator optimum for arbitrary profiles follows from this comparison.

The [program](check.py) checks the cyclic rule on 1,132 inputs. A separate dynamic program in the same file minimizes the run count over all consecutive nested subsets, including disconnected ones, and compares the result with the arc schedule. The finite subgroup test also checks the resulting full second differences.
