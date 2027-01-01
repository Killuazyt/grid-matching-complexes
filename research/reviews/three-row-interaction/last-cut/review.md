# Referee check of the periodic cutoff

**Verdict.** I find the bound $15+\lceil8M/19\rceil$ valid for simple joins. The small-slack argument and the exceptional case both survive scrutiny. The two contributions from C in the summation deserve explicit mention.

## Small slack

Write $V=D-F$. Failure of every cut gives $P\ge2(k+1)$ and $V\ge k-4$. The two exterior zero doubles are necessary in the latter count. Under $19k\ge8M$ the budget
$$
\sum E_\tau + 7(P-2k-2) + 5(V-k+4)\le 6
$$
forces $P=2k+2$. The pointwise case analysis is correct, including the distinct singleton exception $A=x=1$ where the exact slack is 10.

There is also a small exhaustive verification. Once $A\ge6$, the four lower bounds for $C=0$, $B=C=1$, $B\ge2,C=1$, and $C\ge2$ are respectively $8$, $\min(10,8A-9)$, $3A-10$, and $-10+6(A-2)$. For the third use $AB-A-2B\ge A-4$. Thus $A\le5$ suffices. Enumerating the seven Venn region sizes subject to these row bounds gives 4,069 possibilities. Direct enumeration of partial injective assignments in `check.py` gives just $(M,P,V,E)=(13,12,4,0)$ once and $(10,8,4,4)$ in three row permutations.

For multiplicities $n,m$ of the two profiles, $m\le1$, $k=6n+4m-1$, and $V-k+4=5-2n\ge0$. Thus $n\le2$. Since $19k-8M=10n-4m-19\ge0$, only $(n,m)=(2,0)$ remains.

## The exception

At $M=26$, the two internal matchings must be the empty matching and a single edge. The latter misses both full endpoints, because eligibility can only decrease. At a missing smaller join, write $A,B,C$ for the fixed-join smaller, larger and relative complexes. Then $A=0$ and $B=C=[\mathbb Z\xrightarrow{1}\mathbb Z]$ up to sign. For inclusion, projection and connecting map the mixed complexes identify respectively with $B_e,B_{a+e},B_a$. All are acyclic, as are the ordinary models. The other summand at that single has at most two generators in each homological degree. At $k=11$ the 25 nodes contain every single four times and each double at least four times. The three available periods therefore suffice at this single. If all joins are shared, each double is marked and two periods suffice. The script checks the occurrence counts for all six oriented phases and 128 smaller edge subsets. Acyclicity follows integrally from the displayed differential.

For clarity, assume in the contradiction argument that the full relation criterion fails at every cut. The coarse counts alone can fail. For example, if the exterior zeros have type $D_{ab}$ and just one join at $c$ is missing, each single has $P_{i|j}=4$ with three periods. The unmarked counts at $ab,ac,bc$ are $4,2,2$ with $4,3,3$ periods. All coarse tests fail, and the argument above uses the sharper single-group bound. This distinction occurs in 24 of the 768 oriented cases.

## A shorter relation proof

The relation estimate also follows by reduction modulo $p$. On $Q=H/R_h$ the induced relation has surjective first projection and reaches exactly $R_{h+n}/R_h$ after $n$ steps, by induction. Reducing further to $Q/pQ$ commutes with taking reachable subgroups at every step. Indeed an input discrepancy $pz$ lifts to a relation pair $p(z,w)$ and can be corrected without changing the output modulo $p$. The resulting ascending chain of subspaces grows strictly until full, as equality persists and eventual reachability is known. Thus $d(Q)$ steps suffice. A subgroup surjecting onto $Q/pQ$ is all of $Q$ since its finite $p$-group quotient equals its own $p$-multiple. Thus $R_{h+d(Q)}=H$, and surjectivity of the first projection gives the full relation.

## Numerator degree

The three multiplier degrees $12,12,11$ refer to distinct terms in the summation. Two of these terms involve C. In fact $Z_{G,\pm}$ contains both $xW_{C,\pm}$ and $xZ_{B,\pm}$. The latter contributes another C term through $Z_{B,\pm}$. With $S=x+x^2$ and $L=(1-x)(1-x^3)$, the multiplier of $L(W_{C,+}+W_{C,-})$ is
$$
x^6SL+2x^7S^2=x^6S(L+2xS).
$$
It has degree 12, because $L$ has degree four. Even if A and B begin earlier, assigning only degree 11 to C would lose the direct term. With $K=\lceil8M/19\rceil\ge1$, the correct maximum is $\max(16,K+3+12)=K+15$.
