# Internal review of the four-row trace and boundary proofs

This review covers the [trace theorem](../proofs/four-row-trace.md),
the [optimal boundary loss](../proofs/four-row-boundary.md),
the input lemmas on pairs, exterior products, first returns and their
denominators, and the two corresponding verification scripts. The
review found no unresolved gap.

## The trace calculation

* The linear support bound in the length variable holds uniformly.
  For the inverse of the truncated phase matrix at degree $a$,
  a product has at most $a$ positive-degree factors with total
  degree $a$. The constant inverses have fixed Laurent support.
  Summing the length bounds gives $O(a+1)$, including negative
  powers. This is sufficient even if the untruncated inverse has
  infinitely many negative powers over all degrees.
* For the all-complement term, filtering by exterior size leaves
  individual pairs of endpoint masks with boundedly many possibilities.
  Any exterior size shift is $O(b+1)$ uniformly in the labels and the
  field. When one outside generator has two labels, the two seams use
  distinct external columns. Their compatibility is precisely the
  product of the individual tests. The negative linear correction on
  the central string dominates the possible exterior shifts. Thus the
  uniform affine coefficient range used in (4) holds for open pairs
  and for both closures, even for negative closure exponents.
* Reflection in the rows on just one side of an exterior gap is
  allowed on the level of pair dimensions. For an end $C$ the
  identity $T^2J=J[3]\oplus C[1]$ computes its pairing by a gap
  difference with $J$ on that end. The difference is unchanged by
  row reversal, works with zero gap and can be applied twice.
  There is no need for a chosen reflection-equivariant splitting.
  The same argument uses additive threshold counts.
* For a selected exterior product of length $l$ and shift $s$,
  the weight identity $3l-2s=p(U)+p(V)$ supplies precisely the two
  powers missing from its neighboring gaps. The matrix of middle
  pairings in (5) works on an interval and in a trace. The outside
  gap in the latter runs from the rightmost output back to the
  leftmost input. Moving the twist to this gap gives exactly the
  multiplication by $P_\sigma$. Only the gap matrices and their
  inverse need commute with this permutation.
* In (4) the $x$-derivative gives $n-t$. Subtracting $m_0-1$
  times the coefficient of $\Gamma S=I$ leaves $b+1-t$.
  For $|t|<b$ this counts the nonnegative pairs $i+j=b-t$ and
  all have $i+j<2b$. In (6) the single truncations have degrees
  below $r$ or $l$ by the inverse identities. When both are
  present the largest possible exponent is
  $(r-1)+(b-1)+(l-1)<b+r+l$. This proves (4) in the indicated
  truncation with no assumption about the residue of $n$.
* Taking the eigenspaces of the permutation on integer count
  matrices over $\mathbb Q$ works also for counts over fields of
  characteristic two. At degree zero the two unit-root terms of
  (8) together contribute
  $4(1+\chi)\mathbf1_{2\mid m}+2+2\chi(-1)^m$ at positive even
  length $2m$. This gives (1) with both unit roots present.
  The change $u\mapsto\mathrm i u$ negates $x$ and introduces
  diagonal endpoint factors in $\Gamma$. They are inverted for
  $S$ and cancel in the trace. The length parity therefore holds
  for the entire rational expression of each degree.
* At either Fibonacci root, each maximal closed walk has exactly
  $d$ marked visits to block zero. Summing the $j$ choices of
  starting position with trace cyclicity changes $1/j$ to $1/d$
  also for a periodic walk. The collapsed two-cost passages give
  $\operatorname{tr}((NA)^d)/d$, with $N$ of rank one and
  $\operatorname{tr}(NA)=x\lim Q^2F_1\ne0$. The derivative has
  leading order $d+1$ because the two roots are simple and nonzero.
* At either unit root order $2d$ before the derivative requires
  every step to have cost one and every visited factor to be
  singular. Only one eigenspace admits the required alternating
  $D,E$ cycle at that root. From the two short pairing lists the
  sum has coefficients $2,4,6,8,10,12$ and the difference has
  $-2,2,-4,4,-6,6$. The double residual vanishes in lengths
  at least eleven at this cost. Single positive-cost returns
  contribute only to the numerator, since the opposite pure
  difference cancels its block denominator. Thus (10) follows
  with the stated signs. The loops equal $8$ at $x=1$ and
  $-2\mathrm i$ at $x=\mathrm i$. Both remain nonzero under the
  twist. This confirms (2), including the exact orders and the
  recurrence order.
* The threshold argument requires finitely many short pairings at
  each fixed deficit. Inverting coefficientwise uses finite Laurent
  constant inverses and nonnegative original gap lengths. Thus every
  required inverse coefficient depends on finitely many original
  coefficients. Additivity, the tensor rule and the uniform field
  vanishing all apply to the thresholds. Alternating differences
  isolate individual cyclic multiplicities. For the two highest
  groups, the endpoint padding adds at most four to the exponent,
  so through exponent two the open-strip input needs at most
  deficit three. Uniform equality of dimensions at the highest
  size over all fields forces integral freeness in that size and
  one below it by universal coefficients.

## The boundary calculation

* The projection kills any matching containing an added edge.
  Deleting its only added edge necessarily leaves its chosen
  endpoint in $S$ uncovered, proving compatibility with the
  differential. For separate leaves the associated kernel at a
  fixed old matching leaving a vertex uncovered is a contractible
  augmented simplex. The image complement over fields splits
  naturally by this same projection. Tensoring the initial
  projection by the second graph gives the convolution in (1).
* The $y$-linear term of the genuine-terminal return series has
  only a final unit-cost passage or one earlier such passage.
  The zero-cost $J\to D$ and $D\to D$ terms account for the
  displayed correction in $L$. A zero-cost visit to $E$ cannot
  reach a terminal using only one more unit. Subtraction of the
  two contributions from the odd top series gives (2).
  The coefficients of $QB$ start with $1,8,25,55$, followed
  by the alternating tail $52,56$.
* The pure branches and the disc starts are disjoint by their
  checked path exclusions. At odd $m$ the lower bound for the
  recurrence difference is $10\cdot4+8\cdot2=56$, and at even
  $m$ it is $10\cdot2+8\cdot4=52$. The five initial values
  cover the recursion. The disc shifts are exactly the ones
  that reduce top size to $(3h+1)/2$.
* The integral conclusion follows from the two actual summands.
  The propagated kernel is primitive. Retraction onto the surviving
  summand factors through the quotient and vanishes on the propagated
  kernel. Equality of ranks then forces that kernel to be the
  full complementary summand over the integers. This step avoids
  inferring primitivity from field ranks alone.

## Independent finite checks

The two manuscript verifiers passed, as did a direct calculation in
[four_trace.py](four_trace.py). The latter uses reversed edge order,
the union quotient on two directly built halves, and just two labels
for the boundary test. After internal unit cancellation, the only
possible differential between the labels goes from full to proper.
Restricting to full size $k+1$ and proper size $k$ computes the
kernel as the cokernel of this differential. All units exhausted
the required matrices over the integers. The test used no certified
state file, return matrix or transfer paths.

~~~sh
python3 -B research/reviews/four_trace.py .
~~~

The independent calculation reproduced all 24 $D,E$ entries in
(10), the four small disc losses and the five strip losses. It took
0.81 seconds and 46,891,008 bytes peak resident memory on the review
machine with Python 3.12.14.
