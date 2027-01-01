# Independent check of the labelled column transitions

**Finding.** The fifteen books give the labelled integral chain equivalences in Proposition 4.1 of `states.tex`. I found no mismatch of basis, sign, index, mask or multiplicity. The Lean conclusion `Verified` concerns the typing and signed sums of integer tables. The identification of those tables with the complexes, the passage through the vertical cones and the calculation of ordinary homology are mathematical steps given below. The topological realization is a separate question.

## Reproducible comparison

Run `python3 check_columns.py .` with `ThreeColumnData.lean` and `maps.txt` in the working directory, or supply their directory as the argument. The script uses Python 3.9 or later and the standard library. It reads the literal layers and evaluates both branches of every decision in each `book` over the entire range of 375 possible codes. It constructs the complexes independently from the state definitions and the two formulas in `chains.tex`. It compares the full live bases and signed differentials, checks the types of all arrows and multiplies sparse integer matrices directly. It also checks the printed type and pattern legends.

| Cases | Length instances | Ordered position pairs | Distinct layers by book | Live basis cells | Differential entries |
|---|---:|---:|---:|---:|---:|
| Six singletons | 6 | 6 | 6 | 134 | 188 |
| A | 46 | 5,344 | 178 | 15,607 | 21,930 |
| B | 46 | 5,344 | 178 | 20,125 | 32,056 |
| C | 28 | 8,554 | 274 | 6,318 | 7,079 |
| Total | 126 | 19,248 | 636 | 42,184 | 61,253 |

Counts of cells and entries include repeated uses of a layer. Every named layer is reached. The 551 lines in `maps.txt` expand to exactly the 3,837 signed witness entries for the nine parameter books, counting each pattern once. The singleton witnesses are read from Lean. These results come from the independent computation. This review did not run a second full Lean build.

## Matrix semantics

For fixed length $N$, the basis of object $o$ consists of the pairs $(i,c)$ with $0\le i<N$ and $c$ listed on the diagonal layer at $(i,i)$. Write
$$
 c=10000o+100t+10q+S.
$$
The objects in order are $X,Y,Z,W,B$. The predicates `goodCell` and `strictly` bound $o,t,q,S$ by $0\le o<5, 1\le t<100, 0\le q<4, 0\le S<8$ and make the pair $(o,t)$ unique at one position. Mask zero is a genuine label. The same type at different positions gives different cells. An absent coordinate contributes zero, including to the identity. Extending the identity matrix of the live basis by zero gives the projection onto those live coordinates in a larger array.

On layer $(i,j)$, an arrow has source $(j,\mathrm{col})$ and target $(i,\mathrm{row})$. The two membership checks in `valid` refer to exactly those diagonal bases. The bit test requires target mask intersected with source mask to equal target mask. The degree test uses integers, so a differential out of degree zero cannot pass by truncated subtraction. The differentials lower degree by one, $K:Y\to Y$ raises degree by one, and the following four maps have degree zero.
$$
 J:Z\to Y,\qquad Q:Y\to Z,\qquad M:B\to W,\qquad I:W\to B .
$$

An arrow with flag `true` has coefficient $-1$. In `pairs` the right arrow acts first. Its row must equal the left arrow's column in **all** digits at the same intermediate position. Exclusive-or multiplies signs, and its negation reverses the sign. The signed path sum counts multiplicities. In the supplied data each matrix coordinate occurs at most once for a given role. The cancellation lemma removes one opposite term at a time with the same test, row and column, preserving integer sums. Each identity test also contributes $-1$ at every live diagonal entry of its object. Thus `residual = 0` has precisely the following meaning, writing the differential of object $U$ as $d_U$.

| Lean test | Equation |
|---|---|
| `xx`, `yy`, `zz`, `ww`, `bb` | $d_U^2=0$ for $U=X,Y,Z,W,B$, respectively |
| `dJ`, `dQ` | $d_YJ=Jd_Z,\quad d_ZQ=Qd_Y$ |
| `idZ`, `kj` | $QJ=1_Z,\quad KJ=0$ |
| `idY` | $JQ+d_YK+Kd_Y=1_Y$ |
| `qk`, `kk` | $QK=0,\quad K^2=0$ |
| `dM`, `idB` | $d_WM=Md_B,\quad IM=1_B$ |
| `dI`, `idW` | $d_BI=I\,d_W,\quad MI=1_W$ |

In particular $J,Q,K$ give a contraction of $Y$ onto $Z$, and $M,I$ give a chain isomorphism between $B$ and $W$. The letter $B$ for the output object applies to all three families.

## From the state formulas to the layers

The type names follow the printed legends. Within each object and book their one-based numbers are the lexicographic ranks of the names that occur over the admitted sizes. Positions start at zero. No translation changes matrix signs.

**Families A and B.** Write $k=3h+r$. The three values of $p$ in residue order are $2h,2h+1,2h+1$. The input $X$ has length parameter $N=p+2$. The books allow every $N\ge2$ for residue zero and every $N\ge3$ otherwise, which includes the required parities. The next parameters are $r'=(r+1)\bmod 3$ and $p'=p+\mathbf 1_{r\ne1}$.

Put $v_i,\alpha_i,\beta_i,r_i$ at $i$ and $\gamma_{i+1}$ at $i$. Thus $d r_i$ uses $a,b$ at $i$ and $g$ at $i-1$, with signs $+,-,+$. In A put $\mu,\nu$ at $p$. In B put $L,r_L$ at $l=\mathbf 1_{r=1}$ and $R,r_R$ at $p$. Both ends can occupy one position. For residue one, A has a vertex of mask 2 at zero. B omits that vertex, takes $d\alpha_1=v_1$, and keeps $\gamma_1$ as a mask-5 cycle at zero. Only residue two includes $\beta_0$. These conventions include $p=0$ in residue zero and $p=1$ in residue one. For residue one the last position $N-1$ is unused in all five objects.

The object $Z$ is the next state translated by one, with $\mu,\nu$ omitted in A or $L,R,r_L,r_R$ omitted in B. The output $B$ restores these ends. List the translated mask-zero vertices of $Z$ in order, now in degree one. They number $p+1+\mathbf 1_{r=2}$. In A add a degree-two cycle of each mask 3 and 6 at every listed vertex except the last. In B add a pair $u^V\mapsto y^V$ in degrees 3 and 2 with masks 7 and $V$ and coefficient $+1$. Use every listed vertex except the last for $V=3$, and every listed vertex except the first for $V=6$. These give $s_k=p+\mathbf 1_{r=2}$ copies of each prescribed summand.

**Family C.** For $k\ge1$, $N=k+1$ and $N\equiv r+1\pmod 3$. The old path occupies positions $0,\ldots,k-1$. At position $i\ge1$ put the edge with boundary $v_i-v_{i-1}$. The colours start at $4,1,2$ for lengths congruent to $1,2,0$, then cycle $1,2,4$. Attach the mask-7 generator at the first vertex of colour different from 2. This is position 0 or 1. The object $Z$ is the length-$N$ path translated by one with this generator omitted. The output restores it and puts one degree-two mask-7 cycle at every other vertex of colour different from 2. There are $N-\lceil k/3\rceil-1=\lfloor2k/3\rfloor$ such cycles. At $k=1$ the new word is $12$, with no extra cycle. Book `C0` starts at $k=3$. The input $C_0$ has its own singleton book.

**Column operations.** In each parameter book, $Y$ uses all horizontal masks $H$ disjoint from the input label. At the same position its type is prefixed by $H$, its label is $H$, and its degree is $q+\#H$. Keep the old boundary in the copy and delete bit number $t$ in increasing order with coefficient $(-1)^{q+t}$, numbering from zero. Let $V(U)$ add the two vertical cones to $U$. Prefix a cone type by $v=3,6$ precisely for $v\cap S=\varnothing$, raise degree by one, use label $v\cup S$, and set $d(c_v x)=x-c_v d x$. Then $W=V(Z)$.

**Singletons.** At $N=1$ every cell is at position zero. Here $Y=T X$ already includes both vertical cones, and $W,B$ have empty bases. The equality tests on those empty objects are vacuous. The actual output is $Z$.

| Input $X$ | Output $Z$ |
|---|---|
| $J_7$ | $A_0$ |
| $J_3$ | $D\oplus J_6[1]$ |
| $D$ | $E[2]$ |
| $E$ | $G\oplus J_3[1]$ |
| $G$ | $B_0[1]\oplus C_0[2]$ |
| $C_0$ | $C_1[1]$ |

For $J_7$ only the empty horizontal choice occurs. The two verticals give the literal identification with $A_0$ on naming the generators.

## Why the comparison covers unbounded length

There are two distinct finite arguments.

**Basis and differential entries.** Fix the order of two marks and consider the blank lengths before, between and after them, omitting the middle length for coincident marks. Replace each length $g\ge2$ by $2+((g-2)\bmod d)$, with $d=1$ in A and B and $d=3$ in C. Write the resulting lengths as $L,D,R$, setting $D=0$ for coincident marks. The layer code is $125o+25L+5D+R$ with order digit $o=0,1,2$ for equal, increasing and decreasing marks. The three base-five digits are all below five. Shortening preserves equality, adjacency, and whether each mark is at distance 0, 1 or at least 2 from either end. In C it also preserves the residues of both positions and of $N$ modulo three.

The placement rules above use only these data. For A and B the vertex interval ends at $N-2$ or $N-1$ and starts at 0 or 1. The ranges for edges, relations and surplus summands use inequalities at these endpoints and at 0 or 1. For instance $i<N-2$ means distance at least 2 from the right end. The only boundary terms at a different position go to the preceding index. For C the colours depend only on the preserved residues and the anchor is among the first two positions. Horizontal deletion and the cone base stay at the same position. The other terms copy existing incidences, with signs and eligibility determined by the local degrees and masks. This proves invariance for the named cells and every differential entry, including zeros, before assigning numeric type codes.

The shortened size is at most $2+3(d+1)$ for two distinct marks and $1+2(d+1)$ for one. If shortened at all, there are at least two blanks and one mark left, so the lower bounds still hold. Thus sizes through 8 in A and B and through 14 in C already cover every model pattern. In particular no additional type can first appear at a larger size. The finite comparison therefore identifies all five objects at every admissible length.

**Products.** A product sums over an intermediate position and needs the stronger cutoff in `MarkedGap.lean`. In a blank interval of length four starting at $a$, insert $d$ positions at $a+2$. Each old summand survives. For an old intermediate position left of the cut use the two free places on the right, and for one at or right of the cut use the two on the left. The only increment is the sum over the inserted positions. On the next stretch this increment is unchanged, since two free places remain to the right of the inserted block. Thus every entry has vanishing second difference under successive stretches. The argument applies to an arbitrary integer function of the two layers, as in `convolution`. The identity term and typing check depend only on the pair pattern and the two diagonal patterns.

If $N>11+6d$, some blank interval has length at least $4+2d$, since otherwise at most $2+3(3+2d)$ positions are possible. Removing one and two periods preserves admissibility and leaves at least four blanks in this interval. Induction and the vanishing second difference extend the zero tests from $N\le17$ and $N\le29$, respectively. The proof terms emitted by `lean_proof.py` specify precisely these inclusive cutoffs and residue conditions.

## Passage to Proposition 4.1

Lift a homogeneous labelled map $f$ of degree $a$ through the vertical cones by $\widehat f(c_v x)=(-1)^a c_v f(x)$, acting by $f$ on the base. Containment of labels guarantees that the indicated copy exists. In particular the lift of $K$ has a minus sign on both cones. The two base terms in $(d\widehat K+\widehat Kd)(c_v x)$ cancel, leaving $c_v(dK+Kd)x$. The lifted chain maps and homotopy therefore give the equivalence
$$
 B \xrightarrow{\widehat J M} V(Y)=T X,
 \qquad
 T X \xrightarrow{I\widehat Q} B .
$$
Their composite on $B$ is the identity, and on $T X$ the identity minus the composite is $d\widehat K+\widehat Kd$. For singletons use $J,Q,K$ directly. The maps restrict to each allowed sublevel. Reflection exchanges bits 1 and 4 with the orientation sign for reordering horizontal edges.

Finally, after forgetting labels, eliminate $\beta_i$ for $i\ge1$ using $d r_i$, and in B eliminate $L,R$ using the two end relations. These are distinct unit pivots. The A generators $\alpha_i,\mu$ and the B generators $\alpha_l,\ldots,\alpha_p$ map by unimodular matrices to their respective vertex groups. Each family thus has free homology only in degree one of rank $p+1+\mathbf 1_{r=2}=b_k$. A path's edge differences together with the chosen vertex form an integral basis, so every positive-length C is acyclic, as is the defining pair for $C_0$. D is acyclic because its two edges fill the vertex and the top generator kills their primitive difference. In G one primitive difference among the three edges is killed, leaving one degree-one class. E leaves one degree-zero class, as does each $J_S$. This supplies the ordinary homology assertions.
