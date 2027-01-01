# Referee report on the integral argument

## Decision and scope

**Minor revision, conditional on the labelled transition theorem.** I find the common integral annihilator and the asserted common denominator valid for both absolute groups, the relative group, and the integral kernel, image and cokernel. No counterexample emerged from the symbolic checks or the finite tests below. The phrase “as in Theorem” at `integral.tex` lines 15–18 should explicitly delimit the conclusion. The argument proves existence of an integral polynomial numerator for each statistic. It supplies no bound of $3M+18$ on its degree for the integral elementary divisors. I would not import that bound from the field theorem. This qualification does not assert a counterexample to such a bound.

I read the frozen `integral.tex`, the definitions and transitions in `states.tex`, the extension and summation arguments in `exterior.tex`, and the macro context in `main.tex`. I assume the labelled equivalences in `states.tex` lines 11–29, their reflected versions and the paper's identification of the return series. The bibliographical comparison in lines 3–8 is outside this internal review. I did not build the manuscript.

## Local checks by line

**Lines 22–32.** At $k=3q+\lambda$, the actual parameters are as follows.

| Residue | $p$ | $l$ | $m=p-l$ |
| -- | -- | -- | -- |
| 0 | $2q$ | 0 | $2q$ |
| 1 | $2q+1$ | 1 | $2q$ |
| 2 | $2q+1$ | 0 | $2q+1$ |

The additional degree $m=0$ in residue two has $p=0$, $I=\{0\}$, and the filling $\beta_0$. In $B$ its right generator $\gamma_1$ has mask 4. The exceptional mask 5 occurs only in residue one. No virtual state has to support a grid-column transition.

**Lines 34–43, family A.** The left shift takes $v_0$ from mask 2 to 0 in residue one, which respects all restrictions. The index shift of $\beta_0$ in residue two lands on an actual $\beta_1$. At the right end,
$$
 d(\mu-\alpha_{p+1})=v_{p+1}-(v_{p+1}-v_p)=v_p=d\gamma_{p+1}.
$$
The two masks are 3 and 6 respectively. On the two end generators both orders of extension give $\mu-\alpha_{p+2}$ and $\gamma_{p+2}$. On every indexed cell both orders give a shift by one.

**Lines 45–68, family B.** Write $i=p+1$ at right extension. Then $i>l$, so $\gamma_i$ in the target is ordinary. Its boundary and that of $\beta_i-\alpha_i$ are both $v_p$. The boundary $d r_i=\alpha_i-\beta_i+\gamma_i$ has the required sign. The image of $R_3$ uses masks 2 and 1. At the left end the image of $L_6$ uses masks 6, 2 and 4. Both new fillings have boundary $v_{l+1}$, and their difference is exactly $d(r_L+r_{l+1})$. In residue one,
$$
 d(\gamma_2-\alpha_1)=v_1-v_1=0,\qquad
 u(d r_1)=(\alpha_1+\alpha_2)-\beta_2+(\gamma_2-\alpha_1)=d r_2.
$$
The two masks in the exceptional cycle are 4 and 1, both contained in 5. At $m=0$, a left insertion makes the new segment $l+1$ ordinary, so right insertion fixes its cells. A right insertion also makes $p+1=l+1$ ordinary, so subsequent left insertion shifts that entire segment. In residue one the same old $\alpha_1$ occurs in $d r_L$ and $d r_1$. The displayed formulas respect both relations. Coinciding input and output vertices at $m=0$ cause no conflict.

**Lines 70–79, family C.** Orient $e_j$ with $d e_j=v_{j+1}-v_j$, using vertices numbered from one. For the first filling $h$,
$$
 d(h+e_1+e_2+e_3)=v_4.
$$
Even the smallest domain $k=1$ has a target containing vertex 4. The cyclic word is unchanged at the old positions by right extension and repeats after three positions. The full mask of $h$ permits every replacement term. Right extension fixes that entire sum. Reflection permutes the bits, preserving every mask containment. $C_0$ stays separate.

**Lines 81–94.** For target $m\ge2$, right extension gives single-cell lifts of the whole left end and all earlier ordinary segments. Left extension gives such lifts of the last ordinary segment and right end. Its source segment has index $l+m-1>l$, avoiding the exceptional columns. For family C the old path has at least four vertices, so its last three edges have the required shifted images, including the edge joining the previous endpoint to the first new vertex. The old filling is fixed by right extension. In all cases these lifts preserve the exact mask.

A degree-zero labelled map acts on an exterior copy by $\sigma z\mapsto\sigma f(z)$. The exterior deletion terms agree and the internal differential gets the same sign on both sides. A common matching belongs to both attachment complexes with the same allowed mask. Thus the maps commute with inclusion, and the quotient consists of the copies indexed by the remaining matchings. The same-label lift works in each such copy. This verifies the simultaneous module construction for absolute and relative chains and the map of absolute chains.

**Lines 96–105.** With $S=\mathbb Z[u,v]$, each differential is homogeneous of module degree zero. Taking a direct sum over $m$ commutes with homology and with taking the kernel, image and cokernel of a degree-preserving map. All are finitely generated over the Noetherian ring $S$. For any one such module $N$, the integer torsion
$$
 T_{\mathbb Z}(N)=\{z\in N\mid nz=0\text{ for some nonzero }n\in\mathbb Z\}
$$
is an $S$-submodule. Its finitely many $S$-generators have a common integer annihilator. This uses integer torsion specifically. A polynomial annihilator alone would make no such assertion. If the largest allowed exterior matching has size $d$, all terminal chain degrees lie in $[0,d+2]$. There are finitely many residual states and orientations. The labelled equivalences induce isomorphisms of inclusion diagrams on homology, so all three map statistics split over the same terminal blocks. Any number of direct summands killed by a common integer is killed by that integer. This last observation is essential when the grid length grows.

**Lines 107–119.** Use a new symbol $\pi$ for a prime to distinguish it from the segment endpoint $p$. For a finitely generated abelian group $G$, put
$$
 L_a(G)=\log_\pi|G/\pi^aG|,\qquad L_0(G)=0.
$$
The first difference $L_a-L_{a-1}$ is the dimension of $\pi^{a-1}G/\pi^aG$. It counts the free rank plus the cyclic $\pi$-primary factors of order at least $\pi^a$. The exact multiplicity is therefore
$$
 e_{\pi,a}(G)=2L_a(G)-L_{a-1}(G)-L_{a+1}(G),\qquad a\ge1.
$$
This formula clarifies the order of subtraction in lines 117–119 and 141. For a finite graded module $V$ over either field's polynomial ring,
$$
 \dim V_m-\dim V_{m-1}
 =\dim(V/vV)_m-\dim(0:_V v)_{m-1}.
$$
Both terms on the right are eventually constant, by one-variable finite generation and the same identity with $u$. This proves eventual affinity of each required function. The calculation takes place **after** forming integral map groups. Substituting the image of the map on homology with finite coefficients could lose information.

## Common slopes and the denominator

**Lines 121–132.** The bounded comparisons are valid. I recommend giving the common interiors explicitly. For $q\ge1$ the following choices work at all three $k=3q+\lambda$, before reflection.

* In $A$ and $B$ retain $v_l,\ldots,v_{l+2q}$ and only the four ordinary cells $\alpha_i,\beta_i,\gamma_i,r_i$ for $l<i\le l+2q$. Renumber by subtracting $l$. In $A$ this omits the exceptional vertex of mask 2, and in $B$ this omits the exceptional $\gamma_1$ of mask 5.
* In $C$ remove the filling and retain $3q-1$ consecutive vertices and their internal edges. Skip respectively $1,0,2$ initial vertices for $\lambda=0,1,2$. All three retained words begin with 4 and have the same successive colours.

The numbers of cells omitted, including both ends, are exact.

| Family | Residue 0 | Residue 1 | Residue 2 |
| -- | --: | --: | --: |
| $A$ | 2 | 7 | 8 |
| $B$ | 6 | 9 | 12 |
| $C$ | 3 | 5 | 7 |

For any of the three extensions the quotient by this common subcomplex thus has at most $K=12M$ free generators in total. The relative extension also has this property because its basis uses exactly the additional exterior matchings. In each homology degree the kernel and cokernel of the comparison from the common interior are subquotients of the adjacent homology groups of this quotient complex. Both need at most $K$ abelian generators. Here one uses that every subgroup of a $b$-generated abelian group needs at most $b$ generators, by taking its inverse image in $\mathbb Z^b$.

For the inclusion square let $f:A\to B$ and $f':A'\to B'$ be the horizontal maps on homology and $a,b$ the two comparisons. The induced comparison $c$ on images has $\ker c\subseteq\ker b$ and $\operatorname{coker}a\twoheadrightarrow\operatorname{coker}c$. Applying the snake lemma to the two short exact sequences through the images gives these bounds.

| Comparison | Generators of its kernel | Generators of its cokernel |
| -- | --: | --: |
| On images | $K$ | $K$ |
| On kernels | $K$ | $2K$ |
| On cokernels | $2K$ | $K$ |

**Lines 134–142.** For a surjection with kernel $D$, the length drop modulo $\pi^a$ is bounded by $L_a(D)$. For an injection with cokernel $D$, the length change is the difference of the lengths of $D/\pi^aD$ and the image of $D[\pi^a]$ in the reduced source. Each is at most $a$ times the number of generators of $D$. These inequalities follow directly by tensoring with $\mathbb Z/\pi^a$ and retaining the connecting map. The entire comparison therefore changes $L_a$ by at most $3aK$ and $e_{\pi,a}$ by at most $12aK$. Free rank changes by at most $3K$. No control on the orders of the comparison groups is needed.

In $A,B$ the affine functions are sampled at $m=2q$ or $2q+1$, and in $C$ at $m=q-1$ or $q$. The comparisons bound each pairwise difference independently of $q$. Two affine functions with bounded difference have the same coefficient of $q$. This reasoning takes place separately within each family and orientation.

**Lines 142–145 and the use of the exterior summation.** For each normalized degree the difference $h_{k+3}-h_k$ is eventually constant across the whole sequence. Hence $(1-x)(1-x^3)\sum_{k\ge0}h_kx^k$ is polynomial. The onset need not be the same for all possible attachments. For the chosen attachments there are only finitely many normalized degrees and nonzero torsion statistics. One can take the largest onset among them.

The weight convention in the exterior argument is compatible with the integral proof. The transition shifts give potential 1 to $A,B,D,G$ and 0 to the other states, with equal potentials under reflection. The old degree-zero homology vanishes for the potential-one states, and adding exterior copies cannot introduce degree-zero generators. Relative extensions have none. Thus the weights of the integral absolute groups, relative group and the three map groups are polynomials in $t$. The direct sum decomposition proves additivity separately for each statistic. The path equations of the exterior summation use only this additivity and the common family denominator. As a check, writing $s=\sum s_kx^k$ and $c=\sum c_kx^k$, the first-return contribution is
$$
 \frac{2t x^7 s c(1+2xs)}{1-x-x^3}.
$$
The factor 2 counts the two exits to $J_3,J_6$. The optional passage through $B$ before $C$ gives the factor $1+2xs$. This is independent of the chosen statistic. The three possible factors of $(1-x)(1-x^3)$ in the denominator come from the two exits and the terminal family series. The formal length-zero term is subtracted in exactly the same way as for the field theorem.

**Suggested statement.** “In reduced degree $n+j-1$, for each of these groups the free rank and each multiplicity of $\mathbb Z/\pi^a$ have a series $P(x,t)/(Q(x)-tR(x))$, with $P\in\mathbb Z[x,t]$. Only finitely many pairs $(\pi,a)$ occur.” This makes the indexing, prime-power convention and scope of the denominator assertion explicit.

## Optional strengthening with a finite presentation

The end maps give a short presentation that can help make the argument constructive. Fix a family, residue, orientation, extension and normalized chain degree. Write $F_m$ for the corresponding finite free abelian chain group. Its rank is affine for **all** $m\ge0$. Each added ordinary segment or three-vertex period contributes a fixed multiset of degree and mask pairs. This remains true separately for each exterior matching. The map $v:F_m\to F_{m+1}$ is a split injection of abelian groups. All fixed cells provide their own pivots. For $A$ use the new $\mu,\gamma_{p+1}$ as the two additional pivots. For $B$ use $\gamma_{p+1},\beta_{p+1},r_{p+1}$, and for $C$ use the old cells. The relevant pivot always belongs to the allowed mask of the source cell.

For every $m\ge2$ there is an exact sequence
$$
 0\longrightarrow F_{m-2}
 \xrightarrow{(v,-u)}F_{m-1}^{\,2}
 \xrightarrow{(u,v)}F_m\longrightarrow0 .
$$
The last arrow is surjective by the same-label lifts. The first arrow has a left inverse because $v$ splits. Its image is in the kernel by commutation and has the same rank by affinity. The quotient of the kernel by this image embeds in a free abelian group and has rank zero, proving exactness over the integers.

Consequently $F=\bigoplus_m F_m$ has generators $F_0$ in degree zero and $F_1$ in degree one, with relations
$$
 u[x]_0=[u_0x]_1,\qquad v[x]_0=[v_0x]_1\quad(x\in F_0).
$$
Here brackets denote the corresponding linear copy of the indicated abelian group in the free graded presentation. In degree one these relations are exhaustive by inspection. In degree $m\ge2$ write a homogeneous relation as $uX+vY$. By exactness the evaluated pair is $(vz,-uz)$ for some $z\in F_{m-2}$. Lift $z$ to $Z$ in the free module. Then $X-vZ$ and $Y+uZ$ are relations of smaller degree whose combination gives the original one. Induction finishes the proof. All differentials and the attachment inclusion are specified on the two generating degrees. This supplies explicit finite input for further module calculations without postulating a stabilization bound on the elementary-divisor Hilbert functions.

## Reproducible checks and limits

The accompanying Python file is self-contained. Run the following command in this review directory with assertions enabled.

~~~sh
python3 check_integral.py 24
~~~

The run covered both orientations, $0\le m\le24$ and $1\le q\le24$. It passed 450 commutation diagrams, 130,400 chain-map column checks including repetitions, 31,400 individual commutation checks, 33,600 same-label preimage checks and 144 common-interior triples. A further 3,600 checks tested affine ranks and the split-injection pivots for every mask. The script checks the labelled matrices on the integral basis, so the extension step still rests on the displayed functorial argument. The finite data provide checks on transcription and endpoints. The proof for unbounded lengths is the symbolic one above.
