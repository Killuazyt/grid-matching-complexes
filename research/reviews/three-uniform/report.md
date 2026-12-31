# Review of the three unbounded transitions in Proposition 4.1

**Verdict.** I found no invalid step in these three rows of equation (7) or in the final weighted-automaton check. The supplied matrices give integral labelled strong deformation retractions for every $A_k,B_k$ with $k\ge0$ and every $C_k$ with $k\ge1$. The directions of the maps, the extra summands, the ordinary homology and the width hypotheses used for these rows agree with the manuscript.

This is an independent computational and mathematical review by an AI agent. It covers the transition formulas in `states.tex`, the chain conventions in `chains.tex` and the input to the realization lemma in `geometry.tex`. It excludes the six separate transitions with inputs $C_0,J_7,J_3,D,E,G$. The two-term complex $C_0$ **as an output summand** of $TB_k$ is included. I make no separate assessment here of the realization lemma, desuspension, the generating series or the threshold argument.

## Version and replay

The reviewed version is the six-file extended snapshot. The SHA-256 of the original six-file manifest is `af2b1747c1dad9763f28ae1988f89a53e862cd17bf2c52d1e8efb0b60b7d775d`. All six SHA-256 file digests are pinned in `reader_common.py`. The earlier version did not yet include the explicit retraction of the full column construction. All results below concern the extended version.

I ran the following with CPython 3.9.6 and the standard library. Use the directory of this report as the working directory.

```sh
python3 -B ../../../experiments/verification/three_uniform/check.py
python3 -B verify_words.py ../../../experiments/verification/three_uniform
python3 -B verify_models.py ../../../experiments/verification/three_uniform
python3 -B verify_witnesses.py ../../../experiments/verification/three_uniform
python3 -B verify_retractions.py ../../../experiments/verification/three_uniform
python3 -B verify_negative.py ../../../experiments/verification/three_uniform
```

| Replay | Observed result |
| --- | --- |
| `check.py` | All nine parameter classes passed |
| `verify_words.py` | 11,581 distinct arithmetic comparisons, 3,459 guarded residuals and 19 primitive or guard comparisons passed |
| `verify_models.py` | 63 models, 874 support comparisons and 6,192 differential block comparisons passed |
| `verify_witnesses.py` | 148 blank-letter power checks and 1,872 concrete matrix comparisons passed |
| `verify_retractions.py` | 18 retractions and nine vertical isomorphisms passed, including 282 matrix identities and 9,596 block comparisons |
| `verify_negative.py` | Seven distinct defects triggered all 12 expected rejections |

The counts include repeated or zero blocks where applicable. They describe the replay workload. The proofs of coverage follow below.

## Why the word check covers arbitrary lengths

Write a matrix entry at row $i$ and column $j$ as a word of length $N$ with letter $2[i=t]+[j=t]$ at position $t$. A valid word contains one mark of each kind, possibly coincident. The primitive matrix languages in `words.py` vanish on all other words. They recognize the diagonal, its first and last entries, the subdiagonal, the strict lower triangle, the full matrix of ones and diagonal residues. Transposition interchanges letters 1 and 2. A length guard is a *scalar* language used pointwise.

For composition, the transition on the letter $2r+c$ is

$$
\sum_{b=0}^1 A_{2r+b}\otimes B_{2b+c}.
$$

Expanding the product along the word sums over all intermediate bit strings. Each surviving string has exactly one mark, so it specifies exactly one intermediate index. This proves ordinary matrix multiplication, including multiplicities of parallel arcs. It also preserves vanishing on invalid words. The Hadamard product uses equal letters and has no intermediate sum.

For a linear representation $(a,T,z)$, `words.py` lines 96–139 close the span of the rows $aT_w$ under all four letters over $\mathbb Q$. Each inserted residual has a fresh first pivot and is divided by its actual nonzero coefficient. Elimination strictly raises the least surviving column. The loop visits appended basis rows, so at termination the span contains the initial row and is invariant. Conversely every inserted row belongs to the reachable span. The series vanishes exactly when every basis row annihilates $z$. The recorded elimination coefficients give an equivalent representation of no larger dimension. Reversing a series transposes the transitions and exchanges start and finish, so applying the same reduction to the reversal and reversing back preserves all coefficients.

The scan of lengths 1 through 23 in `blocks.py` lines 100–109 runs only after the all-word test has found a nonzero series. Failure to locate a short entry still raises an error.

**Integrality.** Primitive series have integer coefficients. Direct sums, integer scaling, transposition and both products preserve this property. All compressed representations preserve the exact series. I encountered 112 representations with nonintegral internal coordinates in the arithmetic replay. These rational coordinates have no role as coefficients in a chain basis. The comparison maps and their inverses are assembled from the integer-valued operations above. In particular, no rank calculation over a field is being used to infer integral invertibility.

**Independent replay.** `verify_words.py` reads the frozen start vectors, final vectors and arcs. It builds independent reference languages and uses a different tensor indexing and arc pairing. For each comparison it begins at the final column of the difference, closes the span of $T_w z$ by prepending letters, and tests the initial functional. It clears denominators, removes integer content and eliminates at the greatest index. This second procedure uses no minimization from the reviewed code. Its finite termination and completeness follow from the dual invariant-span argument. Arithmetic outputs are checked on all words, including invalid markings. Guarded zero tests are also repeated against independently generated length filters.

## Parameter domains and matrix interpretation

For $k=3t+r$ in rows $A,B$, put $N=p+2$. With $p'$ the next index bound, the ranges are as follows.

| $r$ | $p$ | $p'$ | Guard | $s_k$ | $b_k$ |
| --- | --- | --- | --- | --- | --- |
| 0 | $2t$ | $p+1$ | $N\ge2$ | $N-2$ | $N-1$ |
| 1 | $2t+1$ | $p$ | $N\ge3$ | $N-2$ | $N-1$ |
| 2 | $2t+1$ | $p+1$ | $N\ge3$ | $N-1$ | $N$ |

Omitting the parity condition on $p$ enlarges the checked domain. The smallest cases $A_0,B_0$ occur at $N=2$. For $C$ the guard is exactly $N=k+1\ge2$ and $N\equiv r+1\bmod3$.

I compiled the manuscript's cells and incidences separately in `verify_models.py`. The reference automata record the distances to the two ends and the column residue. A boundary within a model uses the same index or the preceding one. This gives marking patterns $0^*3\,0^*$ and $0^*21\,0^*$ respectively. Truncating each distance at three suffices for endpoint tests even after a shift by one. For each class I compared the input, reduced horizontal model, principal output, its horizontal model with cones, complete direct sum, raw horizontal complex and raw $T(X)$. The raw reference enumerates each horizontal mask $H$ and vertical choice $V$ directly, imposing $(S\cup V)\cap H=\varnothing$. The orientation is vertical first, then old cell, then increasing horizontals.

The following details matter for the identification.

- The coordinate for $\gamma_{j+1}$ is $j$. In $A$ it stops before $p$ and $\nu$ occupies the end. In $B$ it runs through $p$. At residue one $A$ keeps $v_0$ with mask 2. At that same residue the $B$ model omits $v_0$ and gives $\gamma_1$ mask 5 and zero boundary.
- A new vertex $j$ corresponds to the walk index $j-[r\ne1]$. The exceptional left term at residue two is $\beta_0-a_0$. At residue zero $A$ uses the extra mask-2 vertex and $B$ uses $\gamma'_1=-z$. At old restriction 6 the special $B$ filling of $v_0$ by $L_6$ gives the required projection.
- The three path starts at residues $0,1,2$ are $2,4,1$. The anchor is the first vertex of colour other than 2. The singleton representative at position $j$ uses old vertex $\max(0,j-1)$. The edge at $j$ uses old vertex $j-1$ with negative sign precisely for mask 5, since the ordered colour step $4\to1$ reverses the bit order.

### Direct check of the chosen witnesses

`verify_witnesses.py` constructs the old fillings $h$, representatives $i$, left selectors $b$, vertical basis matrix $M$ and signed pivots $P$ by explicit sums on indexed generators. There is a short independent completeness argument for **these five types of auxiliary matrices**.

Let $D$ be the transition on a blank letter in an individual block. The script checks the entire matrix identity $D^3=D^{3+d}$ with $d=1$ for $A,B$ and $d=3$ for $C$. Thus a blank run of length at least $3+d$ may be shortened by $d$. The direct sums defining a reference coefficient use only endpoint positions, order, adjacent indices, and membership in intervals with endpoints shifted by at most one. The exceptional first or last indices are within two slots of an end. Removing blanks as above leaves at least three in the shortened gap, preserving all of these comparisons. Path colours are unchanged because three blanks are removed. The guards are preserved as well.

There are at most two marked positions and three blank runs. Every valid word therefore reduces to length at most 11 for $A,B$ or 17 for $C$. The script evaluates the complete reduced ranges, including the extra parity cases, for a total of 72 parameter choices and 22,645 nonzero coefficients. I use the general suffix-span test for the final chain maps and homotopies.

## From the matrices to labelled equivalences

At each horizontal mask all admissible old generators acquire the same new label. Thus the local fillings may change old labels inside $X(7-H)$. The projection to that restriction on both sides in `states.py` and the subsequent containment checks on the assembled maps are essential. If $D$ now denotes signed horizontal deletion, it lowers the number of horizontal bits by one. Its sign at bit $b$ is $(-1)^{q+\#\{a\in H:a<b\}}$ on an old degree-$q$ cell. Consequently $(hD)^4=0$. The four-term sum in `horizontal.py` lines 82–90 equals $(1+hD)^{-1}$. The lifted inclusion and projection are checked against the full differential. In old degree zero the minus from the first correction cancels the parity sign at old degree one. This yields the positive second-order term in equation (6).

For the vertical step the cone boundary is $d(\mathsf v_V x)=x-\mathsf v_V dx$. The vertical basis matrix retains both endpoints over the last vertex for $A$, and the first for mask 6 and last for mask 3 for $B$. In the new $B$ indices, the mask-6 surplus columns for $j>l$ are

$$
\begin{aligned}
M(y_j)&=\mathsf v_6 v_j-\mathsf v_6 v_l
       -\sum_{i=l+1}^j(\beta_i-\gamma_i),\\
M(u_j)&=\sum_{i=l+1}^j(r_i-\mathsf v_6\alpha_i).
\end{aligned}
$$

Taking the boundary telescopes to $M(y_j)$ and avoids the exceptional $\gamma_1$ when $l=1$. The mask-3 upper column is $r_{j+1}-\mathsf v_3\gamma_{j+1}$ for $j<p$. Both give coefficient $+1$ in the separated pairs. The first-difference correction to $P^{\mathsf T}M$ on the mask-6 upper block is integral. The remaining strictly upper correction has cube zero, and `vertical.py` lines 102–115 check both inverse identities. My independent replay multiplies $M$ and the proposed inverse in both orders.

For $A$ each mask has $b_k-1=s_k$ unused verticals. For $B$ each has that many unused pairs. For $C$ the new path has $k+1$ vertices, $\lceil k/3\rceil$ of colour 2. Removing the anchor leaves $k-\lceil k/3\rceil=c_k$ isolated full-label generators. All lower surplus generators have degree two. The $B$ upper generators have degree three and label 7.

### Decisive tests on the full complexes

Writing $R$ for the claimed reduced sum, the final section is $F:R\to T(X)$ and the projection is $G:T(X)\to R$. The degree-one homotopy $L$ extends with a minus sign on vertical copies. `verify_retractions.py` reads the candidate matrices and independently recomputes the following identities using uncompressed sums and tensor products of automata.

$$
\begin{aligned}
d_TF&=Fd_R, & Gd_T&=d_RG, & GF&=I_R,\\
FG+d_TL+Ld_T&=I_T, & LF&=0, & GL&=0, \quad L^2=0.
\end{aligned}
$$

It checks both differential squares, degrees, source and target supports and all forbidden label pairs. Hence the identities restrict to every sublevel and give an integral labelled equivalence in the direction required by the realization argument. The same replay checks the horizontal retraction. Restriction to label zero there identifies the whole old complex with its homology model, which consists of $b_k$ generators in degree one for $A,B$ and is empty for $C$.

The width check concerns the complete reduced sum for a single transition. Its degrees lie in $[1,3]$ for $A,B$ and $[1,2]$ for $C$. Every degree-three cell has label 7. At the full mask the supplied degree-two fillings map onto degree one, giving $H_1=0$. The filling used solely for this last assertion need not be filtered. The independent replay checks its support, degree and right-inverse identity on the bottom group. Reflection exchanges bits 1 and 4 and the corresponding horizontal orientation changes by the sign of reordering, preserving the checks.

## Attempts to falsify the result

- Exchanging the mask-3 and mask-6 surplus bases of $A$ in both maps preserved the ordinary contraction. Both filtered checks rejected it.
- Altering one inclusion block only at $N=38$ in residue zero, corresponding to $A_{54}$, escaped the short diagnostic range. Both exact procedures rejected the defect.
- Reversing the vertical homotopy sign broke $FG+dL+Ld=I$. Reversing the cone's internal differential broke $d^2=0$ and the separate raw-model comparison.
- Reversing both the path representative and its selector at mask 5, or replacing the special $B$ filling by the ordinary one, broke the horizontal chain equation.
- A spurious word with two row marks was detected despite being invisible to an entry-only diagnostic. The independent suffix checker also rejected a language first supported at length 37.

These tests alter only in-memory objects. The frozen manuscript describes a finite transition test through 100. The all-length verification reviewed here is a separate computational supplement. Its trust assumptions include exact integer and rational arithmetic, the two implementations and the translation from the displayed models. This review does not constitute a proof-assistant formalization or external human peer review.
