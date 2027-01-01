# Referee report on effective torsion counts and eventual support

## Verdict and scope

I accept the mathematical argument for the effective theorem and the sharp corollary under the nonzero-series hypothesis. I recommend one explicit scope correction in the corollary and two consistency edits in the surrounding manuscript. I found no counterexample to the resulting claims.

I reviewed the two proposed subsections on the assumptions of the paper's labelled transitions, return formula, fixed-attachment growth and integral annihilator results. I checked the use of these inputs, including the application of the growth proof to a new finite-coefficient construction. I did not independently re-establish the earlier topological classification. The numerical checks below are supplementary.

## Repairs before integration

1. **Scope of the support statement.** In the proposed sharp corollary, the sentence beginning “For some integer” follows a conditional sentence. Make the nonzero hypothesis govern both conclusions. For the identity inclusion the kernel, cokernel and relative statistics are zero in every degree. None satisfies the displayed equivalence for any finite integer $c$. The same issue occurs for an absent elementary divisor. Suggested wording follows.

   > Fix one of the six statistics in the fixed-attachment theorem over a field or $\mathbb Z/p^a$, or a free rank or an individual elementary-divisor count for one of the six integral groups. Suppose its positive-length series is nonzero. Then its reduced denominator in $\mathbb Q[x,t]$, normalized at the origin, is $Q-tR$, and there is an integer $c$ such that, for all sufficiently large $j$ and every $n\ge1$, we have $u_{n,j}>0$ if and only if $n\ge10j+c$.

   The subsequent assertion about eventual annihilators holds even for groups with no torsion. Their least positive annihilator is one.
2. The sentence “Factors may cancel” in the fixed-attachment theorem should be removed or limited to zero series or specializations. The new irreducibility argument precludes proper cancellation for a nonzero bivariate statistic.
3. The closing discussion still says that the least annihilator is undetermined. Replace this by the new computability conclusion. The optimal numerator bound remains a separate question.

## Effective theorem

### The prime list and stopping rule

Take the short exact sequence of free integral complexes $0\to A\to B\to C\to0$. In size $i$ the kernel of $H_i(A)\to H_i(B)$ embeds into $H_i(A)$, its image embeds into $H_i(B)$, and its cokernel embeds into $H_i(C)$. Taking torsion preserves these injections. Hence the common integer for the three homologies is already the least common integer for all six groups when minimized.

The bound for the initial prime search is uniform because the larger exterior matching count $M$ also bounds the smaller count. Integral Smith computations in the initial range detect every prime by the stated universal coefficient argument. For a fixed prime, write $T_a$ for the number of cyclic factors of order at least $p^a$ in the primary part. The coefficientwise identity
$$
(1+t)T_a=F_a-F_{a-1}-F_{\mathbb Q}
$$
puts the numerator of $T_a$ within $3aM+16$. Indeed each fixed-length coefficient is a polynomial in $t$, and after multiplication by $Q-tR$ the coefficients beyond the bound vanish after multiplication by $1+t$. They therefore vanish themselves. The denominator has constant coefficient one in $x$, so the initial range suffices for a zero test. A negative test is permanent as $a$ increases. Termination uses the earlier uniform annihilator theorem and needs no a priori numerical value for that integer. An empty prime list gives the integer one.

### Integral chain maps and the connecting image

The following part works for any chain map $f:S\to T$ of bounded complexes of finite free abelian groups. Assume that $p^e$ kills the primary torsion of $H_*(T)$ and $e\ge1$. The pullback complex
$$
Y=S_a\times_{T_a}T_{a+e}
$$
has a degreewise exact sequence $0\to T_e\to Y\to S_a\to0$. Freeness makes multiplication by $p^a$ well-defined and injective from $T_e$ to $T_{a+e}$. A representative in $S$ supplies a lift through $Y$. No splitting over $\mathbb Z/p^{a+e}$ is needed.

For precision, the image at size $i$ comes from the connecting homomorphism
$$
H_{i+1}(S_a)\longrightarrow H_i(T_e).
$$
For a lifted chain $s$ of size $i+1$ with $d s=p^a u$, the element $u$ is an integral cycle because the chain groups are torsion-free. The pair $(s,f(s))$ has differential $(0,p^a f(u))$ in $Y$. The integral coefficient sequence identifies the possible classes $[u]$ with all of $H_i(S)[p^a]$. Thus the image equals the reduction of $H_i(f)(H_i(S)[p^a])$. The reduction kernel is $p^e H_i(T)$. Its intersection with primary torsion at $p$ is zero by the structure theorem and the exponent bound. The image length therefore agrees with the length of the integral image of that torsion subgroup.

Denote this length by $J_i$. The exact sequence in homology gives
$$
\ell H_i(Y)=\ell H_i(T_e)-J_i+\ell H_i(S_a)-J_{i-1}.
$$
The grading $j=i-n$ turns the last term into $tJ$ in the series. There is no degree below the stated support. The desired killed-subgroup length is
$$
K_a=\sum_{b=1}^a T_b(S)-J.
$$
For a cyclic group of order $p^v$ its contribution to $K_a$ is $\min(a,v)$. Consequently $2K_a-K_{a-1}-K_{a+1}$ counts exactly the factors of order $p^a$. The endpoint conventions hold because the exponent also bounds the source homology in the three applications.

A sensitive example is the integral inclusion of $\mathbb Z/p^r$ into $\mathbb Z/p^{r+s}$ with image generated by $p^s$, for $r,s\ge1$. The induced map on tensoring with $\mathbb F_p$ vanishes. The integral kernel vanishes too. The pullback correctly gives $J_i=\min(a,r)$ here. A test based on the kernel of the reduced map would fail.

### The three maps of a fixed pair

The common exterior basis gives $B=A\oplus C$ only as graded groups. From $d_B^2=0$ the off-diagonal part satisfies $d_A\delta+\delta d_C=0$. This is precisely the chain-map condition for $\delta:C\to\Sigma A$ with differential $-d_A$ in the target. Its induced homology map is the boundary of the pair, up to the harmless choice of global connecting sign. The three kernels at size $i$ are the original kernel, image and cokernel, respectively. The last isomorphism comes from $H_i(B)\to H_i(C)$, so the cokernel itself is indexed at $i$. Only the target of the third chain map is shifted.

For field dimensions and finite coefficient lengths, writing $a_i,b_i,c_i$ for homology and $k_i,r_i,v_i$ for kernel, image and cokernel gives
$$
a_i=k_i+r_i,\qquad b_i=r_i+v_i,\qquad c_i=v_i+k_{i-1}.
$$
These yield the corresponding signed Euler identities at $t=-1$. Individual integral elementary-divisor counts generally fail to be additive on nonsplit short exact sequences. The proposed proof uses additivity on direct sums for those counts, which is valid. The assertion of an exact denominator is a bivariate assertion. Specializing to an Euler series need not preserve it.

### Functoriality and the growth bound

The general pullback identity alone supplies no common recurrence for unrestricted maps. The three maps from attachments have the extra structure needed in the growth argument.

* A degree-zero labelled map acts on the old chain coordinate and keeps the exterior matching fixed. Both inclusion and quotient are strictly natural. The off-diagonal map uses only exterior deletions that enter the smaller set of matchings. Their signs depend only on the exterior ordering, and their level inclusions commute with the labelled map. Hence every square needed for $Y$ commutes strictly.
* Labelled chain equivalences induce homology isomorphisms on $S_a$ and $T_e$ by the earlier extension argument. Naturality of the exact sequence then gives an isomorphism on $H_*(Y)$. One need not construct a homotopy on the pullback. The signed suspension in the third target is compatible with the manuscript's separate, unsigned degree translations.
* For each old basis cell each defining congruence involves only copies of that same cell. A deletion can mix several exterior faces for a fixed old cell. There are no equations between different old cells. Thus, on underlying graded modules, the pullback decomposes over old cells, giving the exact sum and intersection property for basis subcomplexes. The initial labelled maps in the growth argument preserve these pullbacks and the distinguished endpoint. A degree bound for homology follows from exactness with $S_a$ and $T_e$, including the potential-one cases.
* The total length per old cell is at most $(a+e)M$ by the short exact sequence. This also bounds the end corrections per extra cell. The growth proof only needs a bound on the length of the vertex homology, monotone kernel updates and bounded end corrections. All are available over the common ring $\mathbb Z/p^{a+e}$. Stabilization, common slopes and summation therefore give numerator degree at most $3(a+e)M+16$.

The same bound applies after division by $1+t$ by the coefficientwise argument above. Since $a\le e$ and the final difference uses $K_{e+1}=K_e$, no computation with $a=e+1$ is needed in this step. The stated uniform bound $6eM+16$ follows. Finite integral calculations determine the positive-length numerators by multiplication with $Q-tR$. Testing each numerator for zero gives each separate least annihilator.

## Exact denominator, support and effective refinements

The terminal statistic can be used as a nonnegative weight on the no-return paths for all six groups. This uses blockwise direct sums of the arrows, including the integral arrows. The terminal degrees stay bounded in the potential grading. The complete series is $N/(1-tC)$ with $C=R/Q$ and with the actual weight of the artificial length-zero state included. The coefficients of $C$ are at least two in every degree from ten onward. This follows directly from the displayed $R$ and $Q$ by expanding $1/Q$, which has nonnegative coefficients and a factor $1/(1-x)$. A fixed prefix of length $10q+r$ consisting of $q$ first returns can be chosen in at least $2^q$ ways by assigning the extra $r$ to the first one. The unique return decomposition prevents overcounting. A nonzero positive-length statistic therefore cannot have a polynomial series.

For $R/(2x^{10})$, reducing modulo $1-x$, $1+x+x^2$ and $1-x-x^3$ gives $16$, $2(x+1)$ and $3(x+1)$, respectively. Neither of the latter two divisors has $-1$ as a root. These remainders give $\gcd(Q,R)=1$ without any additional irreducibility assumption on the cubic. By primitivity and degree one in $t$, $Q-tR$ is irreducible over $\mathbb Q[x,t]$. The nonpolynomial conclusion rules out cancellation.

For $j>h=\deg_t N$ every contributing term of $N$ uses a strictly positive power of $C$. The support in length from a term at $(m,k)$ is exactly the interval from $m+10(j-k)$ onward. Nonnegativity gives the stated minimum and rules out cancellation at the boundary. The inclusion of $m=0$ is essential.

Two optional effective refinements follow.

* If $P'$ is the numerator after deleting length zero and $w_0$ is the length-zero weight, put $H=P'+(Q-tR)w_0=QN$. Then $h=\deg_t H$ and
  $$
  c=\min\{m-10k:[x^mt^k]H\ne0\}.
  $$
  Multiplication by $Q$ preserves the lowest $x$-degree of each nonzero $t$-coefficient because $Q(0)=1$. This gives a finite calculation of $c$ and an explicit onset $j\ge h+1$ even though $N$ may be infinite in $x$.
* For each occurring prime power, its first positive length $n_0$ is at most $6eM+16$ by the bound already proved. One return gives persistence at every length $n\ge n_0+10$. If any primes occur, let $e_{\max}$ be the largest exponent in the least simultaneous annihilator. Thus $6e_{\max}M+26$ suffices simultaneously for stabilization of all six annihilators. Taking the largest observed $n_0+10$ can give a smaller threshold. The torsion-free case holds from length one.

A modest improvement to the pullback length estimate is also possible. Let $M_0$ be the number of matchings of the smaller exterior. For inclusion, projection and connecting map the respective per-cell bounds are $aM_0+eM$, $aM+e(M-M_0)$ and $a(M-M_0)+eM_0$. These follow from the two ends of the exact sequence. In particular the last construction needs at most $eM$ per old cell. The existing uniform estimate is valid without this refinement.

## Independent calculations

Run the following beside this report with Python 3.9 or later and assertions enabled. Both programs use only the standard library and read no data files.

```sh
python3 check.py
python3 support.py
```

The first program compares two calculations. Integral unimodular basis changes isolate arrows and track their maps in both directions. Enumeration gives the image of the killed subgroup directly on integral homology. Separately, the program forms generators for the pullback inside the ambient direct sum, embeds the first coordinate by multiplication by $p^e$, and computes image lengths of its differentials through modular pivot elimination. It verifies all degreewise connecting lengths, the signed Euler identity for the short exact sequence of complexes, the source coefficient lengths, and the resulting kernel multiplicities.

The run passed 300 seeded general chain maps with free and torsion summands, 138 coordinate pairs with prescribed connecting maps, 48 nonsplit homology extensions and seven actual matching-complex pairs. This totals **879 maps and 2,780 pullbacks**, with 1,418 nonzero connecting image lengths across degrees. The algebraic examples include primes $2,3,5$ and exponents through eight. In the coordinate examples with $0\le v\le r$ and $s-r+v\ge0$, the two nontrivial differentials of the middle complex are
$$
 (p^r,k),\qquad (kp^s/p^r,-p^s)^{\mathsf T}
$$
where $v=\min(r,\nu_p(k))$, allowing $k=0$. The kernel, image and cokernel have cyclic orders $p^{r-v}$, $p^v$ and $p^{s-r+v}$, respectively, with the last one degree higher. These closed-form answers were checked separately.

With one grid column and no joining edges, the following results came from the actual simplicial boundary matrices. The table gives the map group carrying a single $\mathbb Z/3$ at size three, or reduced degree two. The other two map groups have no $3$-torsion in each example.

| Exterior inclusion | Subcomplex generators | Larger complex generators | Map group |
|---|---:|---:|---|
| $K_1\subset K_7$ | 3 | 696 | Cokernel |
| $K_6\subset K_7$ | 228 | 696 | Image |
| $K_7\subset K_8$ | 696 | 2,292 | Kernel |

The second program uses the pair $H_0=K_1\subset K_2=H_1$ with joining sets $F_0=\{(0,0)\}$ and $F_1=\{(0,0),(1,0),(1,1),(2,1)\}$ in zero-based row and vertex coordinates. It calculates all six mod-two weights by boundary ranks on extended labelled states, enumerates the transition paths through length 125 and compares lengths one through four against raw augmented matching chains. It checks the first-return recurrence, all six numerator bounds, support, prefix inequalities, the three exact-sequence dimension identities and their Euler specializations. All checks passed. Here $M=9$, giving bound $43$.

| Statistic | Observed numerator degree | $h$ | $c$ |
|---|---:|---:|---:|
| Smaller space | 16 | 1 | -3 |
| Larger space | 14 | 1 | -9 |
| Relative pair | 16 | 1 | -10 |
| Kernel | 16 | 0 | 0 |
| Image | 14 | 1 | -3 |
| Cokernel | 14 | 1 | -9 |

The finite checks do not establish the general propagation or termination assertions. Those rely on the arguments above and the specified earlier results.
