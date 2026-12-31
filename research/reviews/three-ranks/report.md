# Independent review of the three-row rank and return formulas

**Verdict.** I find no mathematical error in the passage from the stated transitions of Proposition 4.1 to the two multiplicity formulas, the support and threshold claims, or the dimension inequalities in Sections 6 and 7. The supplied Lean file checks the arithmetic it encodes. I recommend minor clarifications of the formalization boundary and two comments in the source.

I treated the labelled transitions and their terminal homology groups as hypotheses. I checked the dimension and shift calculations in the geometric argument, including the low-length cases. This review does not certify the construction of the labelled equivalences, the full geometric realization argument, or external references. The eight supplied files agreed with their SHA-256 manifest. The reviewed `ThreeRanks.lean` has digest `2b9d89d58926041e757f34f24fddc458444759e9750ec2a625a7a0b263aacccf`.

## 1. Independent path derivation

Use $J=J_7$ and let $U$ represent either $J_3$ or $J_6$. The two orientations of a state have identical future ranks and counts of visits to $J$. Reflection fixes $J$, interchanges the two $U$ states and preserves shifts. Thus exits from $A_k$ to $U$ and from $B_k$ to $C_0$ each have total multiplicity $2s_k$. The step $U\to U$ has multiplicity **one** and reverses orientation. The exit from $C_k$ to $J$ has multiplicity $c_k$.

Assign the potential $p=1$ to $A_k,B_k,D,G$ and $p=0$ to all other states. It agrees with the terminal homology degree wherever a class exists. The values at $D$ and $C_k$ serve only for bookkeeping. For every summand $X\to Y[u]$ the transition list gives

$$
u+p(Y)-p(X)=1+\mathbf 1_{Y=J}.
$$

Indeed the shifts from $J,A,U,D,E,G,B,C$, listing alternatives in the order of Proposition 4.1, are respectively $0$, $(1,2)$, $(0,1)$, $2$, $(0,1)$, $(1,2)$, $(1,2)$ and $(1,2)$. Only the last exit reaches $J$. Along a path starting at $J$ of length $n$ with $j$ positive-time visits to $J$, the final shift plus terminal degree is $n+j$. For a path ending at $J$ the shift itself is $n+j$. This explains both the reduced homology index $n+j-1$ and the suspension index in Theorem 7.1. No negative excess can occur.

Write $W=1-x-x^3$, $L=(1-x)(1-x^3)$, and let $s,b,c$ be ordinary generating functions of the one-index sequences. Their values are

$$
s=\frac{x+x^2}{L},\qquad
b=\frac{1+x+x^2-x^3}{L},\qquad c=xs.
$$

The differences of $s_k$ starting at $k=1$ repeat $1,1,0$. Also $c_0=0$ and $c_{k+1}=s_k$. In particular $s_0=0$, $s_1=1$, $c_0=c_1=0$, $c_2=1$. At any fixed length there are finitely many choices and state indices.

### First return

Factor a first return into four successive segments. The factors count length and multiplicity with the excess tracked afterwards.

| Segment | Series | Reason |
|---|---|---|
| $J$ to the first $U$ | $2x^2s$ | Enter $A_0$, continue inside the family, then exit. |
| $U$ to the first $G$ | $x^3/W$ | At $U$ repeat either the one-step loop or the three-step loop through $D,E$, then take $U,D,E,G$. |
| $G$ to the first $C_0$ | $x(1+2xs)$ | Go directly or through the $B$ family. |
| $C_0$ to $J$ | $xc$ | Continue inside $C$ until the final exit. |

This decomposition is unique, with each weighted branch counted separately. The product is

$$
K=\frac{2x^7sc(1+2xs)}{W}
  =\frac{2x^8s^2(1+2xs)}{W}
  =\frac{R}{Q},\qquad Q=L^3 W .
$$

In fact $R=2x^{10}(1+x)^2(L+2x^2(1+x))$, which expands to the printed numerator. The shortest segments have lengths $3,3,1,3$. Only the first segment has a choice at these lengths, giving two paths, with shifts summing to $11$ on each one. Adding any number of one-step loops at $U$ gives positive coefficients at every length at least ten. The fact that a loop flips orientation does not alter the available terminal $J$.

### Paths with no positive-time return

The empty path contributes $1$ and paths terminating in the $A$ family contribute $xb$. After reaching $U$, allow an arbitrary word of the two loops. The final part can terminate at $U$, $E$, $G$ or a $B$ state, contributing $1,x^2,x^3,x^4 b$ respectively. Stopping at $D$ or a $C$ state contributes zero. The resulting terminal rank series is

$$
H_0=1+xb+\frac{2x^2s}{W}(1+x^2+x^3+x^4b)=\frac{P}{Q}.
$$

To check the numerator let $S=x+x^2$ and $B=1+x+x^2-x^3$. Clearing denominators gives

$$
QH_0=L\big[LW(L+xB)+2x^2S((1+x^2+x^3)L+x^4B)\big].
$$

The bracket factors as $(1+x^2)(1-2x+x^2+3x^4-3x^5+x^6+x^7+2x^8)$. This accounts for the factor $L$ in $P$. A common denominator for both path calculations is convenient even though $H_0$ alone admits cancellation.

### Coefficients and support

Cutting at each successive return gives $j$ first-return paths followed by a path counted by $H_0$. For a terminal copy of $J$ the last part must be empty. Thus the rank series and the series for paths ending at $J$ including the empty path are

$$
F=\frac{H_0}{1-tK}=\frac{P}{Q-tR},\qquad
D_{\rm ret}=\frac1{1-tK}=\frac{Q}{Q-tR}.
$$

All expansions are valid in $\mathbb Z[t][[x]]$ since $Q(0)=1$ and $K$ has order ten. This also justifies specialization at $t=0$ after starting in the Laurent coefficient ring in `series.tex`. For $j\ge0$ the coefficient series are $H_0 K^j$ and $K^j$. Every coefficient of $H_0$ is positive by $1+xb$ and the nonnegative remaining contribution. Consequently

- $b_{n,j}>0$ exactly for $j\ge0$ and $n\ge10j$.
- $d_{n,j}>0$ exactly for $(n,j)=(0,0)$ or $j\ge1$ and $n\ge10j$.
- Both series have coefficient $2^j$ at $(10j,j)$, including the formal constant $1$. The $n=0$ convention makes no assertion about a geometric grid at zero columns.
- The leading term of $K$ gives $b_{m+10,j+1}\ge 2b_{m,j}$. The dimension changes from $m+j-1$ to $m+j+10$, as required by the two copies of $\Sigma^{11}M_m$.

More generally, at $n=10k+r$, $0\le r<10$, write $V=K/(2x^{10})=1+5x+15x^2+\cdots$. The highest rank and terminal count are $2^k[x^r]H_0V^k$ and $2^k[x^r]V^k$. At $r=1$ this gives $2^k(1+5k)$ and $2^k(5k)$. A useful test separating the two notions of multiplicity is $b_{11,1}=12$ versus $d_{11,1}=10$. The two additional classes come from a length-ten return followed by one step to $A_0$. At twelve columns $b_{12,1}=44$ and $d_{12,1}=30$. First returns through the $B$ family start at length twelve. These counts refer to the chosen decomposition. They carry no maximality claim for the number of equivalent wedge factors after attachment, which can even be contractible.

## 2. Geometric dimensions

**Width and grading.** In the order $J,A,U,D,E,G,B,C$ the output degree intervals before the common shift are $[0,1]$, $[1,3]$, $[0,2]$, $[2,3]$, $[0,2]$, $[1,3]$, $[1,3]$, $[1,2]$. The outputs for $A,G,B$ have zero homology in their bottom degree one. For $U,E$ the same holds in degree zero. In each width-two case the highest generators have label $7$, including those in shifted copies of $C_0$. These checks apply to each output separately as required in `geometry.tex`, lines 178–227. The initial two-sphere gives the common shift $+2$, and no transition decreases it. A class of matching size $q$ gives a sphere of dimension $q+2$ in the comparison model and $q-1$ after three desuspensions.

**Open strip.** For a specified matching of size $q\ge3$, replacing $q$ by $q-2$ lowers the connectivity bound $\lfloor(q-1)/2\rfloor-1$ by one. The snake path gives a matching of size $\lfloor 3n/2\rfloor$, at least six for $n\ge4$. I recomputed all eight lists for $n=3$ in the specified column order. Their lengths are $2,4,3,5,4,5,7,8$ and all eight disjointness graphs are connected. For $n=2$ there are seven graph edges, eleven two-edge matchings and three perfect matchings. Removing a free side with each triangle leaves a connected graph of rank $8-7+1=2$. For $n=1$ the result is $S^0$.

For $n\ge3$ simple connectivity and the homology vanishing give $(n-2)$-connectivity. With $q$ now denoting a matching size and $t\ge0$ a suspension count, the relevant inequality is

$$
q-1+t\le \lfloor3n/2\rfloor-1+t\le 2(n-2+t)+1 .
$$

Freudenthal surjectivity includes equality, for example $n=3$, $q=4$, $t=0$. The proof only needs $t=0,1,2$.

**Attachment shifts.** A returned copy gives a labelled sphere of dimension $\ell+j+2$. Every added joining edge meets its occupied boundary. After forgetting the grid bits, installing the edges of $H$ on this sphere gives $\Sigma^{\ell+j}\mathcal S\mathcal M(H)$. For $H$ with an edge this is the triple suspension of the displayed summand. For edgeless $H$, $\mathcal S\{\varnothing\}=S^2$, and desuspending gives $S^{\ell+j-1}$. The $K_7$ example uses $1+11=12$ for its homology degree, conditional on the cited input for $K_7$.

**Attachment windows.** Use $m,h,a,c,r$ as in `continuations.tex`, lines 70–91. A matching using $s$ joining edges satisfies

$$
s+\lfloor(3\ell-s)/2\rfloor+r
=\lfloor(3\ell+s)/2\rfloor+r\le h+r
\quad(0\le s\le 3).
$$

Disjoint matchings in the two original graphs give the lower bound $m+r$. For $r\ge1$ the connectivity of $\mathcal M(H)$ increases by at least $\ell+1$ on suspension, yielding $a$. For $r=0$ the smallest sphere has dimension $\ell$, giving $a=\ell-1$ since $\lfloor-1/2\rfloor=-1$. If $D_A=\ell+r+\lfloor\ell/10\rfloor-1$ and $D_X=h+r-1$ are the two dimension bounds, then

$$
2c+1\ge m+r-3\ge D_A,\qquad
2a+1\ge 2\ell+r-1\ge D_X.
$$

Each inequality gains one unit of slack under each simultaneous suspension. For the final compression the strict inequality can be checked exactly by parity. The gap is

$$
a+c+2-D_X
=\lceil\ell/4\rceil-2
 +\mathbf 1_{\ell\ \mathrm{even}}
 +\mathbf 1_{m\ \mathrm{even},\ r\ \mathrm{odd}} .
$$

Indeed $h=m+2-\mathbf 1_{\ell\ \mathrm{even}}$ and $a+c+2=\ell+r+\lfloor(m-1)/2\rfloor+\mathbf 1_{m\ \mathrm{even},\ r\ \mathrm{odd}}$. The paper's identity $\ell+\lfloor(m-1)/2\rfloor-m-2=\lceil\ell/4\rceil-3$ holds in all four residue classes. Thus the gap is positive throughout and equals one precisely at $\ell=11$ with even $r$. For $(\ell,r)=(11,0)$ the bounds are $D_X=17$, $a=10$, $c=6$. Joining three isolated vertices individually to the last column realizes the upper matching bound, using a perfect matching in the preceding ten columns. This tests the strict endpoint. Relative homology and then relative homotopy vanish **below** $a+c+2$, exactly the range used in the compression argument.

## 3. Lean correspondence and trust boundary

I ran the unmodified file with Lean 4.37.1, release commit `6be762c4573d467cf3159beda61a8e74cc269a36`, using `lean -DwarningAsError=true ThreeRanks.lean`. It exited successfully. I also checked every declared theorem by appending `#print axioms` commands in memory. All 33 theorem reports use subsets of `propext`, `Classical.choice`, `Quot.sound`. The ten-column computation uses `decide +kernel`. I found no added axiom, placeholder proof, native evaluation oracle or unchecked numerical premise. The trust base includes Lean's kernel and the imported core and Std environment.

| Lean lines | Correspondence and checks |
|---|---|
| 1–41 | The eight state constructors already combine reflections. The floors, terminal ranks, zero ranks at $C,D$, and the two terminal conventions agree with the hypothesis. The assigned degrees implement $p$ above. |
| 42–53 | `raw` uses signed integer indices for matching size. Its eight positive-length branches subtract the listed shifts from the target size. In particular the $U$ branch reverses the order of the two summands harmlessly and the $G$ branch has a single direct exit to $C_0$. |
| 54–73 | `count` decreases $j$ only on the exit $C_k\to J$. Its base case forces $j=0$. The theorem `normalized` proves the potential identity for both modes and all starting states by induction. |
| 75–121 | The distances are $10$ at $J$, $9,8$ at $A_0,A_{k>0}$, $7,6,5,4$ at $U,D,E,G$, $5,4$ at $B_0,B_{k>0}$, and $3,2,1$ at $C_0,C_1,C_{k\ge2}$. Any shortest route can be prolonged in the last $C$ family before exiting. With zero returns a path starting at $C$ never contributes terminal rank. One starting at $D$ contributes exactly when the length is positive. Every other starting state can contribute at any length. In return mode only the empty path starting at $J$ qualifies. `vacancies`, `support` and `raw_support` quantify over integer indices, including negative values. |
| 122–161 | `z` tests $n<0$ before converting to a natural length. `unitSeries` is supported at $(j,n)=(0,0)$. `seed` is zero in return mode since it accounts for non-$J$ terminal sources. `step_eq` handles negative, zero and positive lengths separately. |
| 163–221 | The operator $L$ is the stated backshift. The recurrence in the family index is $(E-1)(E^3-1)h=0$ with $Eh_k=h_{k+1}$. It propagates from the forcing terms by induction on length. Expanding the recurrence from $n,n-1,n-3$ in `eliminate` cancels the remaining tail at $n-4$. The increments $s_{k+3}-s_k=c_{k+3}-c_k=2$ suffice for `fourth_linear`. |
| 223–264 | `numerB`, `shiftS`, `shiftC` correspond to $B$, $x^2+x^3$, $x^3+x^4$. The family equations use the correct seeds and the previous return index only for $C$. |
| 266–282 | `start` keeps the empty path in both modes. `through_U` uses $W$, with terminal terms at lengths $0,2,3$ and both outgoing family terms at length $4$. |
| 284–325 | $P,Q,R$ have the stated coefficients and shift signs. The zero-preservation lemmas justify the elimination. The increased heartbeat limit only changes the resource allowance. |
| 327–372 | The numerator operator is $P$ or $Q$ according to the mode. `rational` is the cleared equation for every integer pair. `z_support` includes precisely the exceptional empty path in return mode at $j=0$. |
| 374–438 | `initialQ` and `initialR` give the first nonzero delays and coefficients $(0,1)$ and $(10,2)$. In `unique` strong induction on length generalizes over all $j$. The term with $j-1$ uses strictly smaller lengths, so zero extension below length zero suffices. No unproved boundary condition at negative $j$ is needed. |
| 440–487 | `diagonal_step` uses support below $10j$ and the leading coefficient of $R$. Both modes start at one. `raw_diagonal` gives size $11k$ at length $10k$ including $k=0$. `at_ten` checks $273,2,2$ in the correct sizes and modes. |
| 489–496 | `coefficient` identifies any zero-extended integer array satisfying the cleared equation with the raw count at size $n+j$. All variables are quantified and the hypotheses are explicit. |
| 498–524 | `strip_window` and `attachment_windows` prove the numerical statements for every nonnegative suspension count. The attachment theorem uses integer division, the upper bound for $0\le s\le3$, both directions of the suspension inequality and the strict unsuspended compression bound. |
| 525–536 | The ten built-in axiom reports are consistent with the extended audit of all 33 theorems. |

For an explicit audit of `combine`, let $S_*=x^2+x^3$ and $C_*=x^3+x^4$. At a fixed $j$ denote the series of $J,A_0,B_0,U,C_0$ by $f,a,b,u,v$, the unit source by $l$, the non-$J$ source by $e$, and the preceding $J$ series by $g$. The five residuals in order are

$$
f-l-xa,\quad La-Be-2S_*u,\quad Lb-Be-2S_*v,\quad
Wu-(1+x^2+x^3)e-x^4(b+v),\quad Lv-C_*g .
$$

Multiplying them respectively by $Q,xL^2W,2x^5S_*L,2xS_*L^2,2x^5S_*(L+2S_*)$ gives a sum of $Qf-Ql-(P-Q)e-Rg$. In the proof this is $w_0+w_1+2w_2+2w_3+2w_4+4w_5$. This also checks the source $Ql$ when $e=0$.

Verifying the correspondence from Proposition 4.1 to `raw` requires a separate check of the transcription, outside the proof assistant. The review above includes that comparison. The file formalizes two recursively defined count systems, their support, coefficient equations, uniqueness, diagonal values, and numerical windows. The passage from coefficient equations to formal quotients uses the coefficient rule for products and invertibility of $Q-tR$ as a power series in $x$. The file contains neither a model of the labelled chain complexes nor a formal proof of the CW, connectivity, suspension or splitting theorems. In particular the inequality hypotheses become applicable to the intended spaces through the geometric arguments.

## 4. Reproducible checks and suggested edits

Run `python3 -B check_series.py` with Python 3.8 or newer and assertions enabled. The companion script is self-contained. Its polynomial tests evaluate differences of degree at most twenty at 21 distinct integer points, which proves those identities exactly. This includes the printed signed specialization $P(x)\,(1-2x-2x^3+4x^4+2x^5+x^6)=L(x)\,(Q(x)+R(x))$.

The remaining tests are finite falsification attempts. For lengths zero through 100 the script propagates the original shifts with orientations kept separate, records positive-time visits independently, and checks the two recurrences, support, diagonal entries and the introduction table. An independent eight-mask count directly sums signed matchings with sign $(-1)^{n+|M|}$, matching $F(x,-1)$. For lengths zero through six it also enumerates matching faces and reduces the augmented boundary matrices over $\mathbb F_2$, yielding ranks $1,1,2,5,9,16,31$ at size $n$ and zero elsewhere. A field computation alone cannot certify freeness over the integers. The script also recomputes the eight link lists at $n=3$ and tests the parity formula for the compression gap at $10\le\ell\le100$ and $0\le r\le3$.

| $n$ | Rank coefficients from $j=0$ | Terminal $J$ counts from $j=0$ |
|---|---|---|
| 0 | 1 | 1 |
| 10 | 273, 2 | 0, 2 |
| 11 | 444, 12 | 0, 10 |
| 12 | 717, 44 | 0, 30 |
| 17 | 6352, 6672 | 0, 1984 |
| 20 | 21394, 68696, 4 | 0, 11690, 4 |

**Recommended minor revisions**

1. Add the one-line potential identity of Section 1 above near the start of the proof in `continuations.tex`. It shows directly why each return changes the excess by one and explains the degrees assigned to the two acyclic states in Lean.
2. State the terminal-$J$ generating series $D_{\rm ret}=Q/(Q-tR)$ including the formal empty path. The length-eleven example makes the distinction between $d_{\ell,j}$ and $b_{\ell,j}$ easy to check. Specify $n\ge1$ in the statement of Theorem 5.1 to distinguish the geometric statement from the formal constant.
3. In any description of the Lean result, identify `rational` as the coefficient equation and `unique` as uniqueness with zero extension at negative lengths. Attribute the shift and multiplicity input to Proposition 4.1 and the geometric hypotheses to Sections 6 and 7.
4. In `ThreeRanks.lean`, lines 166–169, replace “fourth difference” with “fourth-order recurrence with operator $(E-1)(E^3-1)$”. The ordinary fourth forward difference of $s_k$ at zero equals $3$. At lines 374–377 describe `initial` as a comparison at the earliest contributing coefficient. The predicate alone does not require polynomiality or $b\ne0$, although its two uses here have the intended polynomial meaning.
