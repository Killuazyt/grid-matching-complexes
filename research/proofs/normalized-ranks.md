# The two multiplicity formulas from one recurrence

**[FORMALIZED, for the stated recurrence]** This calculation checks
[Section 5](../../paper/series.tex) and the multiplicities in
[Section 7](../../paper/continuations.tex) of the first paper.
[ThreeRanks.lean](../../formalization/lean/ThreeRanks.lean) starts
from the shifts, multiplicities and terminal groups of
[Proposition 4.1](../../paper/states.tex). It proves the coefficient
identities, uniqueness, support and leading ranks for arbitrary
length. [ThreeEulerCheck.lean](../../formalization/lean/ThreeEulerCheck.lean)
compares the resulting alternating sum with an independent enumeration
from the definition of a matching, for **every** length.

## A degree count with nonnegative increments

Use $J=J_7$, $U=J_3$. A reflected state has the same counts for
either choice of terminal condition below. Each step is a choice of
one summand $Y[h]$ in the corresponding line for $TX$. Multiple
copies count as different choices. Write

$$
 s_k=\left\lfloor\frac{2k+2}3\right\rfloor,\qquad
 b_k=1+s_k,\qquad c_k=\left\lfloor\frac{2k}3\right\rfloor .
$$

The following table includes the acyclic states. The last column
is the least number of steps to the **next** visit to $J$.

| State $X$ | $a(X)$ | Terminal rank | Distance |
|---|---:|---:|---:|
| $J$ | 0 | 1 | 10 |
| $A_k$ | 1 | $b_k$ | 9 at $k=0$, then 8 |
| $U$ | 0 | 1 | 7 |
| $D$ | 1 | 0 | 6 |
| $E$ | 0 | 1 | 5 |
| $G$ | 1 | 1 | 4 |
| $B_k$ | 1 | $b_k$ | 5 at $k=0$, then 4 |
| $C_k$ | 0 | 0 | 3, 2, then 1 |

Each nonzero terminal group lies in degree $a(X)$ in the grading
by matching size. For a single step compute

$$
 h-1+a(Y)-a(X)=[Y=J].
$$

Indeed only the $C_k\to J[2]$ terms on the right sides of the
transitions end at $J$. The identity also holds for the step of
shift zero from $U$ to $D$ and the step of shift two from $D$
to $E$. It telescopes. Starting at $X$ and taking $n$ steps with
$j$ returns gives degree $n+a(X)+j$ after including the terminal
degree. In particular from $J$ the actual sphere dimension is
$n+j-1$. The theorem `normalized` relates the original grading
`raw` and the return grading `count` at every state, also for
negative arguments.

We use two stopping rules.

* **Ranks** takes all terminal ranks in the table.
* **Returns** takes just $J$, with terminal rank one. It counts
  actual $J$ summands on the right after the last step, the copies
  used before installing the extra edges of an attachment.

For both rules the path of zero length at $J$ has weight one.
The second has no other path with zero returns from $J$.
For the first there is such a path of every length by following
the $A_k$ states. For $j>0$ both rules have support precisely
$n\ge10j$ at $J$. The shortest return has the two choices

$$
 J,A_0,A_1,U,D,E,G,C_0,C_1,C_2,J
$$

counting the two reflections at $U$. There can be no earlier return
by the distances in the table. One can spend any surplus steps on
the loop at $U$. For $n=10j$ every return must be shortest. This gives
$2^j$ at both terminals. The Lean proof also handles intermediate
starts. Theorem `vacancies` is an induction on $n$ using the facts that
$s_k$ vanishes exactly at zero and $c_k$ exactly at zero and one.

## Two right sides and one denominator

Give every step weight $x$ and add a factor $t$ at a visit to $J$.
Let $\eta=1$ for ranks and $\eta=0$ for returns. Denote the series
starting at $J$ by $F$. Elsewhere use the state name for the series.
By the degree count all exponents are nonnegative. The transitions give

$$
\begin{aligned}
 F&=1+xA_0, & A_k&=\eta b_k+xA_{k+1}+2xs_kU,\\
 U&=\eta+xU+xD, & D&=xE,\\
 E&=\eta+xU+xG, & G&=\eta+xB_0+xC_0,\\
 B_k&=\eta b_k+xB_{k+1}+2xs_k C_0, &
 C_k&=xC_{k+1}+xtc_kF .
\end{aligned}
$$

Set $L=(1-x)(1-x^3)$, $N=1+x+x^2-x^3$, $S=x^2+x^3$,
$T=x^3+x^4$ and $V=1-x-x^3$. The input sequences $s,c$ increase
by two after three indices. Consequently each family satisfies
$X_{k+4}+X_k=X_{k+3}+X_{k+1}$ coefficientwise in $x$.
This follows for each length from the same statement for the
previous length and the forcing term at the current length.
Unroll four steps. The five equations left are

$$
\begin{aligned}
 F &=1+xA_0,\\
 L A_0&=\eta N+2SU,\\
 VU&=\eta(1+x^2+x^3)+x^4(B_0+C_0),\\
 L B_0&=\eta N+2SC_0,\\
 L C_0&=tTF .
\end{aligned}
$$

For direct elimination move all terms in each line to the left.
Multiply the residuals in order by

$$
 L^3V,\quad xL^2V,\quad 2xSL^2,\quad
 2x^5SL,\quad 2x^5 S(L+2S).
$$

Their sum gives

$$
 (Q-tR)F=(1-\eta)Q+\eta P
$$

with exactly the [three polynomials of Theorem 1.1](../../paper/introduction.tex).
In particular the generating functions for fixed $j$ are respectively

$$
 \frac{P R^j}{Q^{j+1}}\quad\text{and}\quad
 \left(\frac RQ\right)^j .
$$

There is also a direct decomposition of the first return. For a
sequence write $s=\sum_{k\ge0}s_kx^k$ and $c=\sum_{k\ge0}c_kx^k=xs$.
Stop successively at $U$, at $G$, at $C_0$, then at $J$, allowing
reflections throughout. The factors are

$$
 2x^2s,\qquad \frac{x^3}{1-x-x^3},\qquad
 x(1+2xs),\qquad xtc.
$$

The loops at $U$ before reaching $G$ have lengths one and three.
From $G$ one can reach $C_0$ directly or by going through the
$B$ family. The product is $tR/Q$. A path ending at the $j$th
return has exactly $j$ such pieces.

## What the proof assistant checks

Use Lean 4.37.1 and its standard library.

~~~sh
make check-three-ranks-lean
~~~

Multiplication by a polynomial acts on a sequence $f$ of integers
by replacing $x^if$ at $n$ with $f(n-i)$. All negative lengths are
zero. In `ThreeRanks.lean` the theorem `rational` proves the two
equations at every integer $n,j$. It uses the five residuals above.
Theorem `unique` shows that the zero boundary at negative lengths
and the equations determine all coefficients, using the constant
coefficient one of $Q$ and the initial term $2x^{10}$ of $R$.
Theorem `coefficient` identifies them with the original recurrence.
Theorem `raw_diagonal` recovers $2^j$ by the same leading terms.
The kernel evaluates both ranks 273 and 2 and the two returns at ten.
At eleven the size-twelve rank is 12, with 10 paths ending at $J$.
The other two continue from a length-ten return into $A_0$. See
the [independent derivation](../reviews/three-ranks) for a path
calculation retaining the two possible orientations.

The theorems `strip_window` and `attachment_windows` verify the
integer inequalities needed in the [desuspension](../../paper/geometry.tex)
and attachment proofs. They include further simultaneous suspensions,
the case of an edgeless attachment and the strict bound for compression
into a wedge. Theorem `attachment_endpoint` shows that the gap
between the strict threshold and the dimension upper bound equals
one precisely at strip length eleven with even matching number of
the attachment. The realization lemma, Hurewicz, Freudenthal and the
passage from these inequalities to a wedge have ordinary written
proofs. The [terminal groups](terminal-homology.md) are checked in Lean
as additive quotients with the indicated zero-step ranks. The application
of the transitions iteratively to the grid still has a written proof.

### Comparison with the actual signed count

In `ThreeEulerCheck.lean`, `signed` is the alternating sum of the ranks
from $j=0$ through $\lfloor n/10\rfloor$. Summing the coefficient
equations to a finite cutoff, then using the support bound, gives

$$
 (Q+R)\,\mathrm{signed}=P .
$$

On the other side, [GridEuler.lean](../../formalization/lean/GridEuler.lean)
constructs and filters the words of grid edges by their endpoints.
The derived six-state transfer has signed generating function $A$
with $D_0 A=L$, where

$$
 D_0=1-2x-2x^3+4x^4+2x^5+x^6 .
$$

The second file checks six iterates on an arbitrary vector and the
six initial values. It verifies the common-factor identities
$Q+R=D_0 H$ and $P=L H$, and uniqueness then gives the theorem
`ThreeSigns.euler_check`. For every $n\ge0$ this reads

$$
 \sum_{j=0}^{\lfloor n/10\rfloor}(-1)^j \mathrm{raw}(\mathrm{ranks},n,n+j,J)
 =-(-1)^n\widetilde\chi(M_n).
$$

This comparison uses no assumption about homotopy type. It checks
a necessary identity at all lengths. Errors cancelling in adjacent
degrees would be invisible to it. The separate checks of
[the integral chain equivalences](finite-columns.md) are essential
to a derivation of the full list of ranks.
