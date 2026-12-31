# Propagation of any primary cyclic summand in four rows

**[PROVED, conditional implication]** This is an optional strengthening of §6 of
[Exact denominators at every fixed four-row deficit](four-row-denominator.md). Its notation,
including $Q=1-z-z^2$, $\Gamma$, $\Psi$ and the blocks numbered
$0,1,2$, is used below. The argument does not assert the existence
of any torsion.

Fix a prime power $p^a$ and write $M_d(z)$ for the generating
function of multiplicities of this **exact** elementary divisor
in the reduced integral homology of the ordinary strip at deficit $d$.
Thus $[z^m]M_d$ refers to $n=2m+\epsilon_d$, where
$\epsilon_d=d\bmod2$ is zero or one, and to size $(3n-d)/2$.
Suppose some $M_d$ is nonzero, and put
$$
 D=\min\{d:M_d\ne0\}.
$$
Then $D\ge6$ by the known three highest free integral groups.

**Proposition.** For every $t\ge0$ the reduced denominator of
$M_{D+t}$ has the form
$$
 Q^{t+2}(1-z)^\alpha(1+z)^\beta,\qquad
 0\le\alpha\le 2t+4,\qquad 0\le\beta\le t+2.
 \tag{1}
$$
In particular the exponent at $Q$ is exact. For each fixed $t$,
$$
 [z^m]M_{D+t}\ \sim\ c_t m^{t+1}\varphi^m
$$
with $c_t>0$ and $\varphi=(1+\sqrt5)/2$. The conditional conclusions
hold for each prime power separately. Unconditionally, for $d\ge6$
the reduced denominator divides
$$
 Q^{d-4}(1-z)^{2d-8}(1+z)^{d-4}.
 \tag{2}
$$

## 1. A marked passage in the inverse matrix expansion

Let subscripts $A,B$ denote the counts $[p^a],[p^{a+1}]$ of
the uniform proof. Both give the normalized matrices and Laurent
inverse assertions of the denominator proof. Write
$\Delta\Gamma=\Gamma_A-\Gamma_B$ and similarly for $\Psi$. Put
$L=D-2\ge4$. The entry at $J,J$ satisfies
$$
 [u^{2b}]\Delta\Gamma_{JJ}=
 x^{\epsilon_b}\big(M_b(x^2)+M_{b+2}(x^2)\big).
 \tag{3}
$$
It vanishes for $b<L$.

We claim the $(i,j)$ block of $\Delta\Gamma$ has order in $u$
at least $2L-i-j$. Indeed any pair of ends of types $J,D_\pm,E_\pm$
can be used as an integral direct summand of an ordinary strip
by adjoining fixed exterior columns. Use the following genuine
returns on the two sides, omitting the step for $J$.
$$
\begin{array}{c|r|r|r}
\text{return from }J& h&s& 6h-4s-2p(\text{end})\\ \hline
D_\pm&4&5&1\\
E_\pm&6&8&2
\end{array}
$$
The returns occur in the certified first-return lists, with
multiplicities five and two for each respective sign. They are
stops at the indicated lengths. Thus each positive difference of
counts for the pair contributes to an ordinary difference at the
exponent increased by $i+j$. There is no cancellation since the
difference counts elementary divisors in two neighboring sizes
and is additive on direct sums. This proves the claim for the five
ends. The end $C$ follows from the gap difference in §1 of the
denominator proof, which preserves the exponent. Restriction to
the sign-invariant subspace preserves the same bounds.

For either matrix $\Gamma^{-1}$ the block $(i,j)$ has order at
least $|i-j|$. This follows from the parity rule and the block
diagonal constant term. Hence
$$
 \Delta\Psi=\Gamma_A^{-1}\Delta\Gamma\,\Gamma_B^{-1}
$$
also has order at least $2L-i-j$ in that block. In fact
$|i-i'|-i'\ge-i$ and likewise on the right. Its coefficients
are Laurent polynomials.

Now expand
$$
 \Delta\Gamma=\Gamma_A\,\Delta\Psi\,\Gamma_B
$$
by (11) of the denominator proof on each side. Each path has
one marked step from $\Delta\Psi$, with all other steps as in
that proof. Consider the $J,J$ entry of degree $2(L+t)$.

* One passage between consecutive visits to block 0 contains
  the marked step. If that step has endpoints $i,j$, reaching
  $i$ from 0 costs at least $i$, and returning from $j$ at least
  $j$. This passage costs at least $2L$. Every other passage
  between visits to 0 costs at least two. Thus at most $t+2$
  visits to block 0 occur.
* Between successive visits to block 1, the passage with the
  marked step costs at least $2L-2$ if it is internal. The
  initial and final segments cost at least one each, increasing
  to $2L-1$ for a segment containing the marked step. All other
  internal passages cost at least two. For $r\ge1$ visits the
  total is therefore at least $2r+2L-4$, so $r\le t+2$.
* At $z=1$ count visits to blocks 1 and 2 together. The marked
  step alone costs at least $2L-4$. Every other step costs at
  least one. Removing the initial and final visits to block 0
  leaves at most $2t+4$ singular visits.

This proves the upper bounds in (1) first for $M_{D+t}+M_{D+t-2}$
by (3), and then for $M_{D+t}$ by induction on $t$. Here series
with subscript below $D$ vanish by definition. Since $D\ge6$,
the unconditional bound (2) follows.

## 2. Positivity forces the full Fibonacci pole

Put $R_b(x)=x^{\epsilon_b}M_b(x^2)$.
At either end of four ordinary columns the two pure $J$ returns
of lengths two and four split off together, with shifts three
and six. Use these decompositions on disjoint ends whenever
$n\ge8$. The two decompositions can be made simultaneously
since they act on separate blocks. Inclusion-exclusion gives
$$
 [x^n]Q(x^2)^2 R_b(x)\ \ge\ 0 .
 \tag{4}
$$
Indeed the left side counts the multiplicities with both ends
in the corresponding complements. A shift of $3h/2$ preserves
the ordinary deficit. This identity concerns direct summands over
the integers, so no dimension inequality for an exact sequence
of torsion groups is required. The same inequality holds below
length eight since the short integral computations there have
no torsion.

At $b=D$, the series in (4) is nonzero because $R_D\ne0$.
Its coefficients are nonnegative. By §1 its product expression
$Q^2R_D$ is regular at the positive point $x=\sqrt{\rho}$,
$\rho=\varphi^{-1}$, and its power series there converges since
the other possible denominator roots have modulus one. Its
value there is strictly positive. This proves exact order two
at $\rho$ for $M_D$.

For a short proof of propagation, take the full one-sided return
decomposition at ten columns. Besides the two pure $J$ returns
it includes ten copies of the return to $J$ of length five and
shift seven. For $n\ge10$ this gives
$$
 [x^n]Q(x^2)R_{b}(x)\ \ge\
  10[x^{n-5}]R_{b-1}(x).
 \tag{5}
$$
At the positive root, approach from below. The finitely many
exceptional coefficients contribute a bounded polynomial.
Every lower bound of positive pole order in (5) therefore
increases the order at the next deficit by one. Induction and
the upper bound prove exact order $t+2$. Irreducibility of $Q$
over the rationals gives the same order at the conjugate root.
The positive asymptotic follows by partial fractions.

## 3. Optional leading term identity

For either root $r$ of $Q$ there is a more precise formula,
$$
 \lim_{z\to r}Q^{t+2}M_{D+t}(z)
 =
 (t+1) r^{\lfloor(t+\epsilon_D)/2\rfloor}
 \left(\lim_{z\to r} Q^2F_1(z)\right)^t
 \lim_{z\to r}Q^2M_D(z).
 \tag{6}
$$
To attain $t+2$ visits to block 0 in §1, one marked passage
between consecutive visits must cost exactly $2L$. The other
$t$ passages must each cost two. All cost-two passages have the
same matrix on both sides of the marked one since
$\operatorname{ord}_u\Delta\Psi\ge2L-4\ge4$. The marked passages
of cost $2L$ form a fixed matrix regular at $x^2=r$, since
intermediate vertices are in blocks 1 or 2. The same is true of
the cost-two passage matrix.

At each visit to block 0 insert the rank-one matrix
$N=(QH_0)|_{z=r}$, as in §4 of the denominator proof. With $e$
the $J$ coordinate, $e^{\mathsf T}Ne=1$. Hence the contribution
factors as the product of the individual passage scalars.
The passage of cost two gives $x\lim Q^2F_1$. The passage of
cost $2L$ with one marked step gives
$x^{\epsilon_D}\lim Q^2M_D$ by (3) at $b=L$. There are $t+1$
locations for this passage. The term $M_{D+t-2}$ in (3) has
strictly smaller pole order. Removing $x^{\epsilon_{D+t}}$
therefore gives (6).
