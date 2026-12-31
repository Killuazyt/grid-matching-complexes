# Integral audit of the labelled transitions

**[COMPUTATIONAL]** This is a finite check of the uniform arguments in the
[graded calculation](../proofs/graded-series.md). It checks the labelled
chain complexes themselves, including the signs of the entries that come
from deleting two horizontal edges.

Run both scripts with Python 3.9 or newer from the project root.

~~~sh
python3 experiments/verification/check_transitions.py --through 45
python3 experiments/verification/check_graded_series.py
~~~

The first command checks 143 transitions on a total of 60,709 raw
generators. These are the five exceptional transitions and the three
families for every index from 0 through 45. Reflection follows by
permuting the labels. An extended run through 100 on CPython 3.12.14 checked 308 transitions
on 288,721 generators. The default upper index of 18 checks 62 transitions
on 10,768 generators. The second command compares all ranks through
length 150 with the [integral chain table](../../experiments/results/component-ranks.csv).
Both scripts use exact integer arithmetic and only the standard library.

## What a transition check establishes

The [chain checker](../../experiments/verification/check_transitions.py)
constructs the unreduced left side $T(X)$ directly. It indexes a basis
element by the horizontal mask $H$, the vertical choice $V$ and the old
basis index. All old terms, horizontal deletions and vertical deletions
occur before any reductions. The checker separately constructs the
proposed direct sum $Z$ on the right, using the model definitions.

It constructs a square change of basis in $T(X)$. One set of columns
consists of pairs $u,du$ for the chosen lifts in each horizontal copy,
including the vertical copies. The two columns have the same label.
The rest are lifts of the proposed generators of $Z$. The program
requires a unit pivot of the same label for every column and computes
the quotient projection $Q$ by exact triangular substitution. It
checks the image of every column, verifies that the lifts and projection
respect labels, and compares

$$
Q\,d_{T(X)}=d_Z\,Q
$$

on every raw generator. It also computes the quotient differential by
applying $Q$ to the boundary of each lifted generator and compares every
coefficient with $d_Z$. The kernel is precisely the span of the displayed
contractible pairs. This proves a labelled chain homotopy equivalence in
each checked case by the splitting argument of §1 of the graded calculation.

For surplus pairs in the transitions from $B_k$ and $G$, the checker
first computes a preliminary quotient. Write $K$ for the retained
$B$ summand, and write $d u=y+z$ with $z\in K$ and $y$ of label $S$.
The checker inverts the differential of the two-term quotient $K/K(S)$
over the integers. This gives $w$ in $K$ such that $z-dw$ has labels
contained in $S$. It replaces $u,y$ by $u-w,y+z-dw$. The square
basis and quotient checks then run again with these corrected lifts.

The program requires $d^2=0$ in each raw input, raw extension and output.
It checks the claimed ordinary homology ranks of each input, strict
label decrease in the models and the maximal width of the output.
Whenever the width is two, it checks the full label on every top cell
and verifies the vanishing of bottom homology by integral unit pivots.

## Series check

The [series checker](../../experiments/verification/check_graded_series.py)
clears the denominators in the identities for $P$ and $R$ and verifies
coefficient equality as integer polynomials. It expands $P/(Q_0-tR)$
one coefficient of $x$ at a time, retaining every degree of $t$.
Separately, it iterates the direct sums with their shifts and multiplicities,
keeping the family index of each state. It compares these expansions
and the integral chain table degree by degree. No truncation in the
excess or assumption about support enters this test.
