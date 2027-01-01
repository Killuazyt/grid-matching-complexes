# The exact relation count for every onset sequence

The common algebraic input, including the coefficient convention and elementary column bound, is proved in [foundations.md](foundations.md) and [review.md](review.md).

Fix a prime $p$. For a module $W$ with generators and relations in degrees zero and one and finite $p$-primary homogeneous groups, write $s_j$ for the least nonnegative permanent affine starting index of $m\mapsto\log_p |(W/p^jW)_m|$.

**Theorem.** Prescribe any eventually constant sequence $(s_j)_{j\ge1}$ of nonnegative integers and set $S=\max_j s_j$. For $S>0$ the minimum number of degree-one relations among all realizations is exactly $S+1$, with or without allowing shifted generators. The same realization can have all generators in degree zero, exponent $p^E$ where $E$ is the first index of the final constant tail, and
$$
 \ell H^0_{(u,v)}(W/p^jW)_m=(s_j-m)_+
$$
for every $j,m$. The exponent is minimal as well. For $S=0$ the zero module suffices.

**Proof of the lower bound.** At a level where $s_j=S>0$, the elementary reduction in [foundations.md](foundations.md) gives a relation of dimension at least $S+1$ on $C_j/pC_j$. This relation space is a quotient of a subgroup of $Q_j$, the image of the original degree-one columns in $X_j^2\oplus L/p^jL$. Thus at least $S+1$ original degree-one columns are required. A module killed by $p^d$ has constant coefficient profile for $j\ge d$. This proves the exponent bound for $E>1$, and a nonzero module needs $d\ge1$.

**Elementary staircase lemma.** Suppose $d(0)=0$, all successive increments of $d$ are zero or one, and $d$ is eventually constant. There exists a finite abelian $p$-group $X$ and $y\in X$ for which the order of $y$ in $X/p^jX$ is $p^{d(j)}$ for every $j$. Take every endpoint $t$ of a maximal consecutive run of unit increments. For each endpoint take a cyclic generator $x_t$ of order $p^t$, in its own direct summand. Set
$$
 y=\sum_t p^{t-d(t)}x_t .
$$
Its order exponent at $j$ is the maximum of $0$ and the numbers $d(t)-(t-j)_+$. Each is bounded above by $d(j)$. Equality holds by using the end of the run containing $j$ during an increase, or the last preceding run during a constant stretch with $d(j)>0$. A zero function uses the zero group.

**Construction.** Put $\lambda_1=1$ and
$$
 \lambda_{j+1}=\lambda_j+\mathbf1_{s_{j+1}<s_j}.
$$
Use $S+1$ independent groups $X_k$, each with one distinguished element $y_k$, by prescribing the following order exponents modulo $p^j$ for $j\ge1$.
$$
 d_k(j)=\lambda_j-1+\mathbf1_{S-s_j< k\le S},
 \qquad 1\le k\le S+1.
$$
Each $d_k$ starts from $d_k(0)=0$ with unit or zero increments. On a rise of $s_j$, the indicator can only turn on. On a fall, it can only turn off and the increase of $\lambda$ compensates for this. All runs end by $E$. The staircase lemma constructs $X=\bigoplus_k X_k$ killed by $p^E$. Use the generators of $X$ in degree zero, with their diagonal order relations. Set $y_0=0$ and use precisely the $S+1$ pairs
$$
 (y_{k-1},y_k),\qquad 1\le k\le S+1,
$$
so the degree-one columns read $u y_{k-1}-v y_k$.

**Verification.** Work at a fixed $j$ and use the same letters for images modulo $p^j$. Put $c=\lambda_j-1$ and $s=s_j$. The last $s$ among the first $S$ elements have order $p^{c+1}$, and every other $y_k$ for $k\ge1$ has order $p^c$. The elementary subgroup, interpreted as zero if $s=0$,
$$
 U=\langle p^c y_{S-s+1},\ldots,p^c y_S\rangle
$$
has dimension $s$ since the coordinates are independent. Multiplying all pairs by $p^c$ exhibits the standard string on those states. In particular $U$ is contained in the zero-path subgroup $C_j$.

Conversely, if the second coordinate of a linear combination of the pairs belongs to $U$, then each coefficient is divisible by $p^c$. For targets of order $p^c$ the entire target must vanish. For those of order $p^{c+1}$ the target must belong to its subgroup of order $p$. These conditions separate by the direct sum decomposition. Thus the whole pair lies in the indicated standard string, and every path ending at zero stays in $U$ by backward induction. It follows that $C_j=U$ and the restriction is exactly that one string, with no strings when $s=0$. The discrepancy and onset follow. $\square$

**Sharpness in a second direction.** The prescribed array has one unit second difference at the desired onset whenever it is positive. The claim about the number of degree-one relations therefore holds even with this additional profile requirement. The construction makes no assertion of minimizing the number of degree-zero generators. For separated constant nonzero intervals the construction in [intervals.md](intervals.md) simultaneously attains both minima.

**Finite check.** The script [verify_arbitrary.py](verify_arbitrary.py) computes the actual degree matrices modulo every tested power and compares their length second differences with the required single-string profile. It uses the independent Smith calculation in [verify_isolated.py](verify_isolated.py).
