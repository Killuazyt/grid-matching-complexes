# Independent referee report on the marked-gap proof of Proposition 4.1

**Verdict.** I found no counterexample or incorrect chain identity. The finite proof works over the integers, with the padding, admissibility and cone arguments below. I recommend making these arguments explicit wherever the certificate is used as a proof. The Lean file verifies the abstract lemmas. The interpretation of the chain models, the concrete finite arithmetic, the exceptional transitions and the ordinary homology assertions require separate justification.

I checked the three files against the supplied `version` manifest. Their SHA-256 prefixes are `825b2e73da7e` for `MarkedGap.lean`, `e88ffdd3be96` for `check.py` and `6a99f328508e` for `maps.txt`. I used the definitions and transition statements in `chains.tex` and `states.tex`, and checked the direction of the equivalence needed in `geometry.tex`. My independent program `audit.py` reads only the table. It contains its own chain constructions and matrix arithmetic.

## 1. What the certificate establishes

Write $X$ for the input, $Y$ for the raw horizontal construction, $Z$ for the small horizontal complex, $W=\mathcal V Z$ for the result of adding the vertical cones, and $S$ for the proposed direct sum in the transition. The last complex is named `B` in the checker, even for the other families. The symbol $\mathcal V$ denotes addition of both vertical cones. Thus $TX=\mathcal V Y$.

The nonzero entries in the certificate specify degree-zero maps $J:Z\to Y$, $Q:Y\to Z$, $M:S\to W$, $I:W\to S$ and a degree-one map $K:Y\to Y$. Every image label must be a subset of the argument label. I checked the following identities with integral signs, including the chain-map equations for each of $J,Q,M,I$.

$$
 QJ=1_Z,\qquad JQ+d_YK+Kd_Y=1_Y,\qquad
 KJ=0,\quad QK=0,\quad K^2=0,\qquad IM=1_S,\qquad MI=1_W.
$$

The differential on each of the five complexes has degree $-1$, respects label containment and squares to zero. All these tests are at most quadratic in matrix entries.

There is a necessary step between these equations and the asserted transition. For a homogeneous map $f$ of degree $a$ use $f$ on the base and $(-1)^a\overline{f(y)}$ on a cone cell $\bar y$. Label containment guarantees that this lies in the same cone whenever $\bar y$ exists. In particular, the lift of $K$ has a minus sign on cones. The terms on the base in $d(\mathcal V K)+(\mathcal V K)d$ cancel by $d\bar y=y-\overline{dy}$. Composition is respected. Consequently

$$
 F=(\mathcal VJ)M,\qquad P=I(\mathcal VQ),\qquad H=\mathcal VK
$$

give $PF=1_S$ and $FP+dH+Hd=1_{TX}$. The same equalities hold on every sublevel. This supplies the map **from the small output to the raw column** used in `geometry.tex`, lines 213–220. There is no need to apply the quadratic cutoff to a higher-degree composite such as $FP$. My independent replay also checked these full-column equations directly at every tested size.

## 2. Identification with the manuscript

For $A,B$ write $k=3t+r$ and use $N=p+2$. In the following table $p'$ is the last vertex index in the next state and $s_k$ counts the extras of each vertical label.

| $r$ | Actual $p$ | Extended range checked | $p'$ | $s_k$ |
|---|---:|---:|---:|---:|
| 0 | $2t$ | $p\ge0$ | $p+1$ | $p$ |
| 1 | $2t+1$ | $p\ge1$ | $p$ | $p$ |
| 2 | $2t+1$ | $p\ge1$ | $p+1$ | $p+1$ |

These formulas follow by substitution in `states.tex`, lines 3–44. Removing the parity restriction is essential to a period-one argument. For each fixed residue the extended matrices are defined by those same index ranges, even when no $k$ gives that $p$. The conclusion is then restricted to the actual values.

I checked the following details against `check.py`, lines 15–107.

* The position of $\gamma_j$ is $j-1$. Thus the coefficient $+1$ on `g` at $i-1$ in $d r_i$ is correct. In $A$ the final two fillings occur at $p$. For $r=1$ the vertex at 0 has mask 2. In $B$ that vertex is absent, $\alpha_1$ then maps to $v_1$, and $\gamma_1$ is a zero-boundary cell of mask 5. The two end relations use the correct signs even for $p=0,r=0$.
* In the next shifted state delete $\mu,\nu$ for $A$, or $L,R,r_L,r_R$ for $B$, to form $Z$. This is a subcomplex. It need not be separately identified with a particular choice of horizontal representatives because $J,Q,K$ establish the equivalence directly. The eligible vertices for vertical cones run from $\mathbf1_{r=0}$ to $p'$. Discarding one site leaves $p'-\mathbf1_{r=0}=s_k$ of each kind. For $A$ the retained sites are both rightmost. For $B$ the mask-6 site is leftmost and the mask-3 site is rightmost. Each surplus $B$ pair has upper label 7 and lower label 3 or 6 with differential $+1$, just as required for the shifted $C_0$ and its reflection.
* For $C$ use $k=N-1\ge1$. The old word starts with $2,4,1$ in residues $0,1,2$ respectively. The path edge at position $i$ has boundary $v_i-v_{i-1}$. The extra filling of label 7 is anchored at the first vertex of colour different from 2, at position $1,0,0$ respectively. When the first position has colour 2 the path has at least three vertices. Changing the anchor is a labelled integral basis change using path edges. Removing that filling from the next shifted state gives $Z$. Among its $k+1$ vertices exactly $\lceil k/3\rceil$ have colour 2, so the number of unused cones is $k-\lceil k/3\rceil=c_k$.
* The tag `C0` in `maps.txt` means positive $k$ divisible by three. The exceptional complex $C_0$ is handled separately. Also, `cutoffC` is indexed by **$N\bmod 3$**, so for certificate tag `C` followed by $r$ the Lean argument must be $(r+1)\bmod 3$.
* The horizontal deletion of the bit with zero-based rank $j$ has coefficient $(-1)^{q+j}$ for old degree $q$. The vertical copy has differential $y-\overline{dy}$. The code uses these signs and the manuscript's translation convention with unchanged differential. The independent construction appends the bits one at a time and recomputes the resulting signs.

## 3. From the model definitions to local entries

For each fixed family and residue, use a finite set of cell kinds that includes all the prefixes for horizontal masks or cones. Pad each kind to $N$ positions. An absent generator has a zero row and column whenever applicable. In particular, each identity is the diagonal projector onto the present cells. Using a full identity on the padded array would give a false statement.

For a row position $i$ and column position $j$, keep their order including equality. Record the lengths of the blank intervals before, between and after the distinct marks. Keep lengths 0 and 1 exactly and replace every $g\ge2$ by $2+((g-2)\bmod d)$. Here $d=1$ for $A,B$ and $d=3$ for $C$. Equality uses only the two exterior intervals.

The nontrivial point is that the **model data as well as the certificate** are local. For a marked position one can test whether it is $0,1,N-2,N-1$ from these data. For two marks one can test equality and adjacency. In the path family one also recovers each position modulo three. These facts follow by summing the intervening gap lengths and the number of marked sites. They suffice for all active ranges, degrees, masks and endpoint tests listed in Section 2. Every nonzero model differential involves equal or adjacent positions. The horizontal and vertical copies only impose mask conditions and fixed degree signs. The apparently unbounded search for the first path anchor reduces to the positions 0 or 1 above. There is no test involving an unbounded absolute index.

The table entries are local by construction. With $d\le3$ the digits range from 0 to 4, so the undelimited encoding is unambiguous. A canonical representative of any pair pattern has length at most $2+3(d+1)$, hence at most 8 or 14. Shortening long gaps to their canonical lengths preserves admissibility. In particular a shortened long gap alone contributes at least two sites in addition to a mark. Thus domain, degree, label, collision and support checks on these representatives suffice at all sizes. This argument covers zero entries and absent cells too.

Lean's `LocalEntry` quantifies over every natural length. Extend every block by zero at inadmissible lengths. Whenever two free sites avoid both marks, $N\ge3$ even if the marks coincide. In that range the $A,B$ lower bounds are automatic, and adding three preserves the $C$ residue. Thus this extension preserves locality. The finite sum over possible intermediate **kinds** has fixed length, while the inner sum over positions has length $N$. This is exactly the distinction needed for `block_product`.

## 4. Stress test of the cutoff argument

Take four blank positions $a,a+1,a+2,a+3$ and insert $d$ sites at $a+2$. The exterior marks shift exactly as if insertion occurred at $a$. In an old product term with intermediate position $u<a+2$, the two sites starting at $a+2$ avoid both marks and $u$. For $u\ge a+2$ use the two sites starting at $a$ instead. In both cases each factor retains its value, even when $u$ is inside the chosen four-site interval.

The difference therefore consists exactly of the $d$ new terms at $a+2+t$, $0\le t<d$. To compare successive differences keep those intermediate positions fixed and stretch at $a+2+d$. The two sites there are still free and the outer marks move as required. Each new summand retains its value. This proves vanishing second difference for products, and addition and subtraction preserve it.

If $N>11+6d$, at most two marks split the remaining positions into at most three intervals. Some interval has length at least $4+2d$, since otherwise $N\le2+3(3+2d)$. Remove two periods there. The gap still has length at least four. The lengths $N-d$ and $N-2d$ are admissible, so induction and the second-difference relation give zero at $N$ when both earlier entries vanish. This also covers coincident marks and exterior gaps. Thus checking all admissible $N\le17$ for $A,B$ and $N\le29$ for $C$ suffices.

Two tests clarify why endpoint choices matter.

* For $X(i,j)=\mathbf1_{j\ge i+3}$, $(X^2)(i,j)=\max(0,g-4)$ when $i<j$ and $g=j-i-1$. The first differences starting at $g=3$ and $g=3+d$ disagree. Local entries alone do not give the claimed product property starting at three.
* For the abstract `LinearGap` hypothesis the cutoff cannot be reduced uniformly. Set $h(g)=\max(0,(g-3-d)/d)$ when $g\equiv3\pmod d$ and set it to zero otherwise. For $i<j$ take $h(L)h(G)h(R)$ on the three gaps, and use zero for other orders. In each gap the step-$d$ first differences are constant from length four. The first nonzero entry occurs at $N=2+3(3+2d)=11+6d$. This sharpness example concerns the abstract hypothesis only.

## 5. Replay and code audit

`MarkedGap.lean` passed Lean 4.37.1 with `-DwarningAsError=true`. The printed dependencies of `table_local`, `block_product`, `cutoffAB` and `cutoffC` were `propext`, `Classical.choice` and `Quot.sound`. I checked the insertion and sum lemmas at lines 34–148, linear closure at 149–173, gap and induction arguments at 175–224, pattern preservation at 225–285 and block and specialization statements at 286–303. In `cutoffAB` the parameter named `p` is the **minimum length** 2 or 3, distinct from the manuscript's variable $p$.

In `check.py`, lines 110–150 expand the table, rejecting repeated matrix coordinates and nonexistent cells. Lines 153–206 perform exact integer products, remove only zero coefficients, and test every column of each relevant domain. The identity test requires the entire resulting vector to equal the indicated unit vector. Lines 209–228 include both upper endpoints, check admissible lengths and enforce table coverage. The printed cell total counts basis elements with multiplicity over the five models. It is not a count of distinct equations.

Under Python 3.9.6 the supplied checker and independent replay agree on all 120 instances and 42,050 basis elements. The independent program uses sparse coordinate matrices, expands a word by enumerating its possible gap lengths, and also constructs the complete raw $TX$.

| Family | Cases at $r=0,1,2$ including extended sizes | Nonzero table keys | Distinct admissible tagged patterns |
|---|---:|---:|---:|
| $A$ | 16, 15, 15 | 1,281 | 178 |
| $B$ | 16, 15, 15 | 1,866 | 178 |
| $C$ | 9, 10, 9 | 690 | 274 |
| Total | 120 | 3,837 | 630 |

The full-column checks covered 31,319 raw basis elements through the cutoffs. Another 39 cases covered $N=18,19$ for $A,B$, $N=30,\ldots,35$ for $C$, and $N=41,42,43$ for all families, with all applicable residues. No pair of equal tagged patterns disagreed in basis presence, degree, mask or differential data. As a negative control I reversed each of the 3,837 signs individually in memory and checked the shortest corresponding size. All changes were detected, with 3,122 chain-map failures, 680 deformation failures and 35 left-inverse failures. These are diagnostics. The general argument is Sections 3–4.

## 6. Exceptional cases and ordinary homology

The three parametric table families alone do not cover the six cases below. I separately formed each raw column, cancelled only unit arrows of equal masks and exhibited an integral labelled isomorphism from the prescribed output to the remaining complex. For a pivot $[b]\,da=\epsilon=\pm1$ the homotopy sends $b$ to $\epsilon a$. Inclusion and projection are obtained from $1-hd$ and $1-dh$ by retaining the appropriate columns and rows. The program checks every individual retraction and the resulting composite on the original raw column. The post-cancellation maps, including the two changes of generators in the $G$ case, are recorded in `check_constant`.

| Input | Target | Raw cells | Target cells |
|---|---|---:|---:|
| $J_7$ | $A_0$ | 3 | 3 |
| $J_3$ | $D\oplus J_6[1]$ | 5 | 5 |
| $D$ | $E[2]$ | 27 | 3 |
| $E$ | $G\oplus J_3[1]$ | 12 | 6 |
| $G$ | $B_0[1]\oplus C_0[2]$ | 35 | 9 |
| $C_0$ | $C_1[1]$ | 8 | 2 |

For the ordinary homology assertion, eliminate $\beta_i$ for $i\ge1$ using the distinct unit pivots in $d r_i$, and in $B$ eliminate $L,R$ by the two end relations. No degree-two class survives. In $A$ the $\mu,\alpha_i$ give an integral filling basis for the vertices. In $B$ the $\alpha_i$ starting at $\ell$ do the same. Subtracting fillings from the remaining generators gives $p+1+\mathbf1_{r=2}=b_k$ independent degree-one cycles. In $C_k$ the path differences and one anchored vertex form a unimodular basis for the vertex group, and $C_0$ is a unit pair. The definitions directly give acyclic $D$, one degree-zero class in $E$ and each $J_S$, and one degree-one class in $G$. Reflection preserves the conclusions by relabelling and the horizontal reordering sign in `chains.tex`.

## Reproduction and limits

Run `python3 -B audit.py --flips` in the directory containing this report. The optional first argument is a path to `maps.txt` if the supplied relative layout is changed. The replay uses only the Python standard library.

The proof requires the explicit translation from manuscript generators to fixed-width, zero-padded blocks. It also requires the cone argument and the separate finite cases. The formalized cutoff does not certify that translation or execute the Python arithmetic. I found no mathematical obstruction once those steps are included. This review does not certify the full topological realization and desuspension arguments or any other theorem of the manuscript.
