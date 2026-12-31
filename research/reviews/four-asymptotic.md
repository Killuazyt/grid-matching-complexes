# Audit of the two-term estimate for four rows

**Internal verification, 31 December 2026.** These checks address
the [fixed-deficit proof](../proofs/four-row-asymptotic.md) after
the [two exact second-highest series](four-second.md). They use
the same certified basis data and routines for adding columns and
cancelling units. The [second program](four_asymptotic.py) rebuilds
the first stops, cube fibers, component decomposition and strongly
connected components. It needs Python 3.10+ with assertions and
SymPy, tested with Python 3.12.14 and SymPy 1.14.0.

~~~sh
python3 research/reviews/four_asymptotic.py
~~~

It uses Kosaraju's algorithm and determinants of the components.
The two multigraphs have respectively 331 and 265 states, with
1,576 and 1,465 edges. The sole component with a branching recurrent
choice has determinant $1-x^2-x^4$ for $I-xA$. The two loss
histograms in increasing positive cost are $(18647,12733,5652,6)$
and $(12221,7756,2708)$. These count coordinates across the
construction, including the initial truncations.

The following points were checked separately.

* Equation (7) is an upper bound from an exact sequence. It uses
  the original cube shift and no shift from the mapping fiber.
  The right-side delay applies when the loss is first counted.
  Induction only needs vanishing at negative budget for cube inputs.
* First loss in the residual graph costs at least one. The preceding
  polynomial walk bound and the exponential cube bound save a full
  power of the gap in the convolution. The argument allows different
  transient states before entering the unique branching component.
* All returns have deficit at most their charged length. The five-end
  coefficient at zero gives the auxiliary determinant $(1-z^2)^3$.
  The coefficient at one gives the same $W(z)$ as folding by signs.
  The exact finite test includes the quotient $(A_1-W)/Q$.
* The two raw ordinary series at deficits two and three have one
  extra factor of $z$ relative to the Laurent convention of §4.
  The factor is removed before polynomial comparison and restored when
  extracting the ranks. The pole of the inverse square at degree $l$
  has order at most $l+2$. The convolution with the residual error
  therefore has polynomial degree at most $d-2$.

For the three nontrivial known deficits the check differentiates
the *exact* rank series after removing the leading pole. The resulting
$b_d$ agree with the two-term formula.

| $d$ | $b_d$ |
|---|---|
| 1 | $-56-123\sqrt5/5$ |
| 2 | $-6795/2-14217\sqrt5/10$ |
| 3 | $-408449/2-184469\sqrt5/2$ |

The proof bounds the difference from the two-term model without
assuming the unknown exact series are rational. It does not bound
the error uniformly as the distance from the top grows.
