# An explicit answer to the three-row formula question

**[PROVED, internal review]** [Goyal, Shukla and Singh, Question 20, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)
ask for a closed formula for the homotopy type of the matching complex
of the three-row grid. The [journal record](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16)
marks the paper as retracted. Its proof is not an input here.
We use the question as stated on that page. Conjecture 21 on the
same page quantifies over both side lengths and remains outside
this result.

For $n\ge1$ the [classification](../../paper/introduction.tex) gives

$$
 \mathcal M(P_3\square P_n)\simeq
 \bigvee_{j=0}^{\lfloor n/10\rfloor}\bigvee^{b_{n,j}} S^{n+j-1}.
$$

Here are two finite, nonnegative integer sums with explicit limits
for $b_{n,j}$. Both also give the multiplicities $d_{n,j}$ of returns
to the fully occupied state. Neither requires coefficients of an
earlier length. We use “closed formula” in the sense allowing finite
sums of elementary terms and binomial coefficients. The classification
of the space itself requires the topological proof. Arithmetic alone
cannot rule out torsion or nontrivial attaching maps.

## First expansion

Set $L=(1-x)(1-x^3)$, $D=1-x-x^3$, $U=1+x$. Write
$K=R/(2x^{10}Q)$ and $E=P/Q$ with the [polynomials of Theorem 1.1](../../paper/introduction.tex).
The identities

$$
 K=\frac{U^2}{L^2D}\left(1+\frac{2x^2U}{L}\right),
 \qquad E=\frac{1+x^2}{L}
 \left(1+\frac{2x^3 U}{D}+\frac{2x^6 U}{LD}\right)
$$

follow by multiplication. The [first formula](../reviews/three-finite/report.md#1-a-finite-answer)
uses $D=L-x^4$ and expands $E K^j$ into six shifted copies of a
single positive sum. The [derivation from paths](../reviews/three-finite/report.md#3-separate-derivation-from-transition-paths)
checks both series by counting first returns followed by a final
segment with no return. It bypasses the elimination in §5.

## Second expansion

Put $\eta=1$ for $b$ and $\eta=0$ for $d$. If $j=\eta=0$, use
$d_{n,0}=\mathbf1_{n=0}$. Otherwise take the following triples $(a,e,w)$.

* For $\eta=0$ use just $(0,0,1)$.
* For $\eta=1$ start from $(0,2,1),(4,1,3),(6,0,1),(7,0,1),(8,0,2)$.
  Use both each triple and the same triple with its first entry
  increased by two. Retain multiplicities.

For every such triple take $0\le p\le j$, $0\le i\le 2j+p$ and
integers $u,v\ge0$ satisfying

$$
 m=n-10j-a-2p-i-3u-3v\ge0.
$$

Set $g=2j+p+2\eta$, $h=j+\eta$. Sum the following terms over the
triples and the four indices.

$$
 w 2^{j+p}\binom jp\binom{2j+p}i
 \binom{h+u-1}u\binom{g+v-1}v
 \binom{g-e+h+u+m-1}m .
$$

**Proof.** Write $A=1-x$. The polynomial $(P/L)^\eta$ is
$\sum w x^a A^e$ by the triple list. For either requested count
the series in $n$ is

$$
 2^j x^{10j}
 \frac{(P/L)^\eta (1+x)^{2j}\big(L+2x^2(1+x)\big)^j}
 {L^{3j+2\eta}D^{j+\eta}} .
$$

Choose the second term in $p$ factors of the indicated power. This
leaves $L^{-g}$, $(1+x)^{2j+p}$ and $D^{-h}$ in addition to the
monomial factors. Expand $D^{-h}=A^{-h}(1-x^3/A)^{-h}$, indexing
the expansion by $u$. Take degree $i$ in $(1+x)^{2j+p}$ and degree
$3v$ in $(1-x^3)^{-g}$. The remaining degree $m$ in
$A^{-(g-e+h+u)}$ supplies the last binomial. Its exponent parameter
is positive since $g\ge e$ and $h>0$. This proves the formula.

## Near the upper end

Let $r=n-10j\ge0$ be fixed. The numbers
$2^{-j}b_{10j+r,j}$ and $2^{-j}d_{10j+r,j}$ are polynomials in
$j$ of degree $r$ with common leading coefficient $5^r/r!$.
They have nonnegative integer coefficients in the basis
$\binom jk$. Indeed they extract the coefficient of $x^r$ in
$E K^j$ and $K^j$, and $K-1=5x+O(x^2)$, $E-1=x+O(x^2)$
have nonnegative integer coefficients. Expand $(1+(K-1))^j$.
For $r\ge1$ the difference in the stated order has degree $r-1$
and leading coefficient $5^{r-1}/(r-1)!$. In particular

$$
 \frac{d_{10j+r,j}}{b_{10j+r,j}}
 =1-\frac r{5j}+O_r(j^{-2})\qquad (j\to\infty).
$$

At $r=0$ both multiplicities are exactly $2^j$. At $r=1$ they are
$2^j(1+5j)$ and $2^j5j$ respectively. At eleven columns this gives
12 and 10. The [table of all ten leading diagonals](../reviews/three-finite/report.md#5-formulas-near-the-highest-dimension)
supplies the top rank for every length. See [the independent checks](../reviews/three-finite)
for the finite tests of both formulas.

This answers the three-row formula question on the stated interpretation.
See the [priority audit](../../docs/three-row-audit) for why the first
failure of the later single-dimension conjecture is credited to earlier
work. The search so far has not located an earlier correct uniform
classification. It cannot certify priority.
