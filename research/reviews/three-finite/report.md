# Independent check of the multiplicities for the open three-row grid

## Finding and scope

The two coefficient formulas admit finite sums of nonnegative integer terms with four variable indices. A common sum gives all the return counts and six fixed shifts of it give all the sphere counts. The formulas work at zero excess, at the lower length boundary and on every diagonal of fixed distance from that boundary. I found no discrepancy in the counting argument.

This review uses only the introduction, state transitions, rank series and continuation theorem of the supplied edition. It checks the passage from the displayed transitions to the counts, as well as the expansion of the stated rational functions. It takes the chain equivalences and the topological realization of the transitions as hypotheses. Neither a homotopy equivalence nor its priority follows from a coefficient calculation.

## 1. A finite answer

Let $n,j$ be nonnegative integers and put $r=n-10j$. Write

$$
H(a,v)=
\begin{cases}
\binom{a+v-1}{v} & a\ge1,\ v\ge0,\\
1 & a=v=0,\\
0 & a=0,\ v>0 .
\end{cases}
$$

Only nonnegative arguments occur. For integers $h,q,c\ge0$, let $T_{j;h,q,c}(r)=0$ if $r<0$. Otherwise use

$$
\begin{aligned}
T_{j;h,q,c}(r)
&=\sum_{\substack{0\le i\le j,\ k,u,v\ge0\\
                   u\le 2j+i+h\\2i+4k+u+3v\le r}}
  2^i\binom ji H(j+c,k)\binom{2j+i+h}{u}
  H(m,v)H(m,w),\\
m&=3j+q+c+i+k,\qquad w=r-2i-4k-u-3v.
\end{aligned}
$$

All four indices are integers. The two desired formulas are

$$
\boxed{d_{n,j}=2^jT_{j;0,0,0}(r)}
$$

and

$$
\boxed{\displaystyle
b_{n,j}=2^j\sum_{e\in\{0,2\}}\left(
 T_{j;0,1,0}(r-e)
 +2T_{j;1,1,1}(r-e-3)
 +2T_{j;1,2,1}(r-e-6)\right).}
$$

No coefficient extraction, recurrence, cancellation or previous value of $b$ or $d$ is required. The two choices of $e$ are fixed for every length. I make no minimality claim about the four varying indices.

## 2. Algebraic proof for all parameters

Use $U=1+x$, $V=1+x^2$, $D=1-x-x^3$, and $L=(1-x)(1-x^3)=D+x^4$. Define $K=R/(2x^{10}Q)$ and $E=P/Q$. Here $D,E$ denote series or polynomials, separate from the two states with the same letters. The essential positive decompositions are

$$
K=\frac{U^2}{L^2 D}\left(1+\frac{2x^2U}{L}\right),\qquad
E=\frac{V}{L}\left(1+\frac{2x^3U}{D}
                         +\frac{2x^6U}{LD}\right).
$$

For direct checks against the original polynomials, $Q=L^3D$ and

$$
\begin{aligned}
U^2(L+2x^2U)&=1+x+x^2+4x^3+5x^4+3x^5+x^6,\\
LD+2x^3U(L+x^3)&=1-2x+x^2+3x^4-3x^5+x^6+x^7+2x^8.
\end{aligned}
$$

The first line is $R/(2x^{10})$ and the second is $P/(LV)$. All divisions below are formal expansions about zero. The binomial expansions and $D=L-x^4$ give

$$
\frac{U^h}{L^q D^c} K^j
=\sum_{i=0}^{j}\sum_{k\ge0}
 2^i\binom ji H(j+c,k)\,
 x^{2i+4k}\frac{U^{2j+i+h}}{L^{3j+q+c+i+k}}.
$$

Indeed $(1-x^4/L)^{-(j+c)}$ produces $H(j+c,k)$, including its constant-only case $j+c=0$. In the last fraction, the powers supplied by $U^{2j+i+h}$, $(1-x^3)^{-m}$ and $(1-x)^{-m}$ are $u,3v,w$, respectively. Their contributions are exactly the other three binomial factors in $T$. Thus $T_{j;h,q,c}(r)$ is the degree-$r$ coefficient on the left. Multiplying by $2^jx^{10j}$ gives the return series when $(h,q,c)=(0,0,0)$. Multiplying also by $E$ gives precisely the six displayed shifts for the sphere series.

## 3. Separate derivation from transition paths

Merge reflections for counting while retaining their multiplicities. Assign $a=1$ to states $A_k,B_k,D,G$ and $a=0$ to all the rest. The displayed transitions $X\to Y[h]$ satisfy $h-1+a(Y)-a(X)=\mathbf{1}_{Y=J_7}$. This can be checked by the three shift values. A zero shift goes from $a=0$ to $a=1$, a shift of one preserves $a$, and a shift of two goes from $a=1$ to $a=0$ except on $C_k\to J_7[2]$, where both values are zero. On every nonacyclic endpoint $a$ is its unshifted homology degree. Consequently the excess above $n-1$ is the number of positive-time visits to $J_7$.

Write $s=\sum s_kx^k=xU/L$, $\gamma=\sum c_kx^k=xs$, and $\beta=\sum b_kx^k=s+1/(1-x)$. These follow from the three residue classes in the state ranks. In particular $1+x\beta=V/L$. Starting at $J_7$, the first return consists of the four successive segments ending at $J_3$ up to reflection, $G$, $C_0$ up to reflection and $J_7$. Their product is

$$
(2x^2s)\frac{x^3}{D}\,x(1+2xs)\,(x\gamma)
   =2x^{10}K .
$$

At $J_3$ each first-return loop avoiding $G$ has length one or three, giving $1/D$. The shortest segment lengths are $3,3,1,3$, with exactly two choices for the first and one for each other segment. In particular the shortest complete return has length ten and multiplicity two.

After the final return, allow an endpoint of nonzero homology and weight it by its rank. The empty suffix contributes $1$ and stopping in $A_k$ contributes $x\beta$ after summation. On reaching $J_3$ and taking any loops, one may stop in $J_3$, $E$, $G$ or some $B_k$, giving $1+x^2+x^3+x^4\beta$. The acyclic states $D,C_k$ contribute nothing at an endpoint. Thus the suffix series is

$$
1+x\beta+\frac{2x^2s}{D}(1+x^2+x^3+x^4\beta)
=\frac{V}{L}+\frac{2x^2s}{D}\left(V+x^3\frac{V}{L}\right)=E .
$$

Every contributing path splits uniquely into $j$ complete first returns and a suffix with no return. The paths ending at $J_7$ have empty suffix. This proves the two series directly from the state rules for all lengths, without solving the coupled equations of the rank-series section.

## 4. Boundaries and strict inequalities

* For $j=0$ the return series is $1$. Hence $d_{0,0}=1$ and $d_{n,0}=0$ for $n>0$. The continuation theorem only uses $j\ge1$. The sphere count satisfies $b_{n,0}\ge1$ for all $n\ge0$ by the term $V/L$ in $E$. The value $b_{0,0}=1$ is the artificial empty term. The grid theorem starts at $n=1$.
* For $j\ge1$ both counts vanish if $n<10j$. At $n=10j$ they are both $2^j$. For $n>10j$ both are positive, since the $i=k=u=v=0$ term of $T_{j;0,0,0}(r)$ is $H(3j,r)>0$. Every count is divisible by $2^j$.
* More precisely, $b_{n,j}=\sum_{a=0}^{r} b_{a,0}d_{n-a,j}$ when $r\ge0$. For $j\ge1$ and $r>0$, the term $a=r$ already makes $b_{n,j}>d_{n,j}$. This difference counts nonempty suffixes. It explains why the universal attachment statement cannot be read off by simply replacing its $d$ with $b$.
* No negative excess occurs. At lengths $1,2,9,10,11$, the lists of nonzero $b$ in increasing excess are $(1),(2),(163),(273,2),(444,12)$. In particular $d_{10,1}=2$ and $d_{11,1}=10$. At $n=20$ the list is $(21394,68696,4)$.

## 5. Formulas near the highest dimension

For every fixed $r\ge0$, both $2^{-j}d_{10j+r,j}$ and $2^{-j}b_{10j+r,j}$ are polynomials in $j$ of degree $r$ with leading coefficient $5^r/r!$. Their coefficients in the binomial basis are nonnegative integers. Indeed $K=1+5x+15x^2+\cdots$ and $E=1+x+2x^2+\cdots$. Expand $K^j=(1+(K-1))^j$. The coefficient of $\binom jk$ in either polynomial is the degree-$r$ coefficient of $(K-1)^k$ or $E(K-1)^k$, respectively. It vanishes for $k>r$ and equals $5^r$ at $k=r$. For $r\ge1$ the difference of the two normalized counts, in the order $b-d$, has degree $r-1$ and leading coefficient $5^{r-1}/(r-1)!$ by the same argument with the factor $E-1$.

In particular, at $r=1$ the normalized counts are $5j$ and $1+5j$. At $r=2$ they are $15j+25\binom j2$ and $2+20j+25\binom j2$. For $n=10j+r$ with $0\le r\le9$ the following gives all highest-dimensional multiplicities without any series operations. Read a row $r$ with entries $a_0,\ldots,a_r$ as $2^j\sum_{k=0}^r a_k\binom jk$, with $\binom jk=0$ for $k>j$.

```text
d / 2^j, Newton coefficients in increasing order
0 1
1 0 5
2 0 15 25
3 0 42 150 125
4 0 107 645 1125 625
5 0 240 2330 6525 7500 3125
6 0 501 7374 30300 54750 46875 15625
7 0 992 21198 120960 310000 412500 281250 78125
8 0 1860 56559 432000 1483725 2753125 2896875 1640625 390625
9 0 3349 141804 1414533 6277800 15320625 22256250 19359375 9375000 1953125
b / 2^j, Newton coefficients in increasing order
0 1
1 1 5
2 2 20 25
3 5 67 175 125
4 9 204 845 1250 625
5 16 551 3400 7900 8125 3125
6 31 1380 11969 39700 63500 50000 15625
7 55 3281 38207 171060 382875 465625 296875 78125
8 94 7429 113135 658310 1946350 3275000 3209375 1718750 390625
9 163 16167 314944 2320553 8732775 19161250 25793750 21156250 9765625 1953125
```

For a fixed distance $p$ below the highest dimension, write $n=10q+s$ with $0\le s\le9$ and take $j=q-p\ge0$, $r=10p+s$ in the polynomial statement. Thus each such family has a fixed polynomial on every residue class.

## 6. What this establishes about Question 20

The question attributed to Goyal, Shukla and Singh in their retracted 2021 paper asks for a closed formula for the homotopy type of $M(\Gamma_{3,n})$. For the open Cartesian grid identified in the supplied introduction, the asserted equivalence is

$$
M(P_3\square P_n)\simeq
\bigvee_{j=0}^{\lfloor n/10\rfloor}\bigvee^{b_{n,j}}S^{n+j-1},
\qquad n\ge1 .
$$

Section 1 gives every multiplicity by a finite sum with explicit limits. Under the usual interpretation allowing such sums, the equivalence with these multiplicities answers Question 20. The rational expression already determines all multiplicities, and the finite sum removes any need to interpret a coefficient operator as a closed form. A stricter requirement of a bounded number of elementary operations independent of the indices would be a different standard. The top-dimensional rows above do have bounded degree on each residue class.

The essential mathematical input is the uniform classification, in particular the proof that the free ranks correspond to an actual wedge and that the specified returns survive attachment. The finite expansion and diagonal polynomials are consequences of the two rational functions. They do not certify that topology, settle higher-row rectangles or give a separate proof of the first counterexample. The account supplied for review already credits earlier work for the mod-two obstruction at ten. The retraction of a previous paper does not establish priority for any replacement. This local audit makes no claim of first discovery, independent authorship of the classification, or absence of equivalent formulas elsewhere.

## 7. Reproducible checks

Run `python3 verify.py` with Python 3.8 or later. The default run compares every pair $0\le n\le120$, $0\le j\le13$, including the zero range, by three exact calculations. It evaluates the finite sums, divides the polynomials as printed in the introduction and counts the state walks using shifts and return visits tracked separately. It also checks the ten rows for each count against the finite sums. All checks passed, including an extended run with `python3 verify.py 180` covering $0\le n\le180$ and $0\le j\le19$.

The program uses only the standard library. Its state count is independent of the rational-function arithmetic but uses the stated transitions. These finite checks supplement the formal proof above and do not test the underlying chain or geometric constructions.
