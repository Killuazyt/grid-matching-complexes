# Independent computational and mathematical review of the four-row seam paper

This review covers the first-loss and period sections, the extension to all target ranks, their use of the two upper layers, and the Moore-space section, with the subsequent additions reviewed below. The text reviewed was the working copy of [the manuscript](../../paper/four) on 31 December 2026. The reviewer found no substantive error in the statements or proofs listed below. This is a separate AI check within the same project. No external human review took place.

## Scope and reproducibility

I compared the text with the project proofs for seam loss, partial seams, top seam survival, the even second layer, the trace, the pattern splitting, one-sided returns and their growth. The short calculation uses the same basic labelled chains as those proofs. I did not independently reprove the imported long-strip splitting, analytic uniform estimates or previously certified inverse basis changes. The extra scripts use raw state lists and transition multiplicities in `four-row-pairs.json`, together with the tables printed in the draft. They do their own contractions, column extensions, mask restrictions, maps and rank tests. The Moore calculation builds its two strips from the empty state without using the pair decomposition.

Run the following from the repository root using Python 3.12 with assertions enabled.

~~~sh
make check-four-seams
make check-four-seams-review
~~~

All tests passed, including both sweeps of the seven-column examples.
The independent scripts read the raw pairs, the [paper tables](../../paper/four)
and the support matrix. They do not import the primary verification code.

## First losses and signs

* The Čech column for an intersection of $s$ missing-edge conditions is $s-1$. Its vertical groups are tensor products because the calculation works over fields. For the strict profile, avoiding one through three rows lowers the maximum size by at least one and avoiding all four lowers it by at least two. At the tested total size only triples can remain. Each triple has a nonconsecutive pair on its first side. There a single pendant gives injectivity on each side, and two pendants give independence on the first side, using the vanishing of the four-deletion group in the intersection sequence. Consequently the first differential detects each triple, including in characteristic two.
* The original weights are $p_D=3/2$ and $p_E=1$. The exponent is $2p+6h-4k$. The tested sizes are $(3h+1)/2$ for an odd length on the first disc layer and $3h/2$ for even lengths on both the next disc and first interval layers. With old weights $p'_J=0$ and $p'_D=p'_E=2$, the latter two layers have auxiliary deficit two. A return $(l,s,V)$ gives auxiliary remainder $p'_V-3l+2s$, and the original exponent of the new end is twice this remainder plus $2(p_V-p'_V)$. In particular the extra length-seven return to $J[11]$ has exponent two. In the residual of the same branch, the external shift stays eight. All four exceptions in length eight have unshifted tested size four. I obtained the same residual profiles by removing the known $J[3]$ contribution from the full extension of state 134 or 136.
* For a deficient subcomplex $P$ of $C$ the direct loss rank in size $k$ equals
  $$
  \dim P_k-\operatorname{rank}(\partial_k|P_k)
  -\operatorname{rank}\partial_{k+1}
  +\operatorname{rank}(\pi_{C_k/P_k}\partial_{k+1}).
  $$
  Indeed the intersection of $P_k$ with the boundaries is exactly the kernel of the last projection restricted to the boundaries. This avoids relying on the manuscript's pair of window exact sequences. Integer unit pivots sufficed for all these rank tests, including 6,624 unmarked short comparisons, 960 delayed comparisons and 832 marked ones. The larger unmarked count than in the original checker includes pairs already eliminated by profile bounds. The four nonzero lists are exactly those printed. Both trace rules for $Z_S=A_S+A_{S^{\mathsf t}}^{\mathsf t}$ hold on every permutation.
* My separate check of both local tables $U,B$ gives equality in the one-column minimax bound on each of their 81 words. This also verifies propagation of a pointwise constant shift. The six initial bounds hold, including the auxiliary $C$ after cost two. I checked all 1,040 odd critical deficient windows integrally. The indicated exceptional types and the size offsets one and two are correct. The integral-coordinate proof uses both primitivity and extendibility. The three-size window tests and the coefficient sequence supply both in the stated cases. The highest and next highest free factors exclude a relevant Künneth torsion term here.
* Directly listing all crossings between the two ends gave the 24 signed initial entries at lengths $0,2,\ldots,10$. The six values for like signs are $0,3,1,6,2,9$ and for opposite signs $2,1,5,2,8,3$. These calculations also reduced by integer units. Using the stated double-residual cutoff gives the two scalar transitions printed in the paper. In particular, $H_D=x^3P/(1-z^2)$, $H_E=(I-zP)^{-1}$. At $x=1$ the active sign is positive and the alternating pair contributes $8$. At $x=\mathrm i$ the negative sign has residues $\mathrm i/2,1$ and transition $2\mathrm i$, so the pair contributes $-2\mathrm i$. The initial disc factor has the further multiplier $x^{-3}=\mathrm i$, producing $-1/2$ before the sign projection. The parity division by $\mathrm i^\epsilon$ is needed in both period formulas. No change of sign is necessary.
* In the loss trace the first nonzero degree is four. A degree-$2d$ term uses at most $2d-3$ singular factors and at most $d-1$ ordinary visits. At $d=2$ the trace reduces directly to the printed Fibonacci and parity terms. For $d\ge3$ the highest unit order requires alternating steps, giving exactly the paper's two projected traces. The ordinary pole is forced by the positive principal asymptotic and the rational irreducibility of $1-z-z^2$.

## Target ranks

* The adjusted exponent on either disc increases by one. In the deficient group of size $k-1$, an $l$-fold intersection contributes only if $t+t'=\tau+4l$. For $\tau<0$ the only possible exponent pairs are $(6,6),(6,8),(8,6)$ at $l=4$. For the ordinary discard test at zero the corresponding list is $(6,10),(8,8),(10,6)$. An individually injective family on one side and a jointly injective family on the other suffice. The outgoing maps preserve the two homology sizes, so there is no cross-cancellation between different pairs in this argument.
* In the full/weak profile lemma the two parameters agree modulo four. For residue two only triples remain, as in the first-loss calculation. For residue zero only pairs and the fourfold term can occur. Among first-side pairs the graph $12,14,34$ has degree at most two. At a common singleton the triple intersection and two-pendant quotient give the required independence. On the fourfold term use the joint restoration test. These are injections on the first page, so later differentials cannot create a missed class.
* The pure disc loop has length four and adjusted cost zero. All other disc returns have positive even cost, including the exceptional $J[11]$ return. Raising one disc weight to two and lowering the other to one preserves the original total. The lowering subtracts two from the return costs. When the result is zero the earlier adjusted vanishing against a disc applies. Positive cost invokes negative-exponent vanishing. Ordinary unmarked residuals pass after at most three more steps, and interval residuals pass at the cutoff. I reproduced the maximum delays $3,3,3,0,0$ in the order $J,D_+,D_-,E_+,E_-$.
* For the restoration map $f:S\to T$, allowing a direct sum of restored targets, I used the integer rank of
  $$
  \begin{pmatrix}\partial^T_{k+1}&f_k\\0&\partial^S_k\end{pmatrix}
  $$
  minus the two diagonal ranks. The result is the rank of $H_k(f)$, by projecting to the lower row first. All three ranks were obtained by unit pivots. Direct mask restrictions give the printed 29, 25 and 4 distinct candidate types. For all $208(445+312+8)=159120$ ordered windows I computed the central dimensions from the ranks of their two adjacent integer differentials, reusing a result only for identical restricted bases in the same ordered product. Every window agrees with the manuscript. I recovered the 28 nonzero representative seams and the stated zeros for all others, with consistent reversal and exchange.
* The target statistic may exceed the open rank. The exterior filtration and the direct-summand bound by the ordinary separated quotient address that issue. The adjusted calculations exclude negative original powers, including the case of adjusted degree zero with a disc. The ordinary two-length numerator is $1+cx^2y^2+xy(a+b(x^2+y^2))$, and the ordinary trace numerator is $1+az+2bz^2+c(1-z)$. The other traces reduce modulo $1-z^2$ to $R_0+zR_1$. For $d\ge1$ one can have $2d+1$ singular factors and $d+1$ ordinary visits. The negative-root disc term is $-\frac12\operatorname{tr}\Pi_-(-W_1+W_3)$, giving exactly the stated $G_-$ after the interval term. Both unit-root coefficients and the eventual even formula check out.

## Initial Moore section

The selected block terms are maximal on the whole strip and cover both end columns. At the first differing block, the middle vertical or middle crossing excludes the other term. The relative Hurewicz argument is valid since the relative cells occur only in dimension $p\ge11$ and the two spaces are simply connected. A shorter option uses the known pattern sphere for the composition. Its subcomplex with the chosen open facet removed is contractible by radial retraction from the sphere minus an interior point of that facet. It contains the attaching boundary and lies in $B_0$ because no other chosen facet appears. This directly gives a common nullhomotopy. Joining with $M(H)$ and choosing the same homotopies for every attachment set proves the claimed compatibility.

I separately built ordinary strips of three and four columns from a single initial generator and imposed the seam by the simultaneous covering quotient on their tensor product. This avoids the two edge sweeps used in the draft. In every permutation the residual generators after unit cancellation occur only in sizes nine and ten. The residual matrix is either zero or has rank one with gcd of all entries three. Every free rank, orbit size and torsion multiplicity agrees. The sixteen positive cases are

```text
1243 1324 1342 1423 2134 2314 2413 2431
3124 3142 3241 3421 4132 4213 4231 4312
```

The relative Hurewicz lifting in dimension nine gives a surjection, enough for the claimed wedge type. For odd $n=2m+1$ the remaining strip has length $2(m-3)$, hence the separate count $F_{m-2}$. Using an eight-column two-ended block instead supplies five copies, then the one-sided returns supply $c_{n-15,d-3}$ simultaneous copies in each degree, with the stated shift. The estimates follow from the one-sided growth formula. This check concerns the originally supplied Moore lower bound. Any additional assertion about an upper bound on torsion requires its own argument.

## Minor wording

The five extra bounded corrections in the introduction concern $\dim K-\dim U$, since the parity correction in $\dim U$ can already occur at other permutations. The negative-root order is left open when its leading coefficient vanishes. It would help to describe the general recurrence conclusion as a bound with equality in the stated cases. In the seven-column Hurewicz paragraph, using $H_8$ in place of “the first homology group” avoids a possible reading as $H_1$.

## Added primary-multiplicity argument

The subsequent `torsion.tex` supplies the required upper bound and the sharper first-occurrence result. The count at threshold $e$ is multiplicative. For two finite cyclic factors of the same prime whose exponents both reach $e$, the counts across the three resulting sizes are $1,2,1$. Otherwise this product of finite factors contributes zero. Together with free shifts this proves the needed convolution. The squeezed counts agree on all field-independent layers, in particular on the degree-zero target tables and both sign transitions. Negative degrees are finitely supported. Their differences at consecutive thresholds recover exact elementary divisors in adjacent sizes, hence $\Delta T_b=M_b^S+M_{b+2}^S$. Cancelling the three leading poles yields the stated bound $Q^{d-2}(1-z^2)^{2d-4}$.

For the first ordinary occurrence $D<\infty$, putting $L=D-2$, the first nonzero difference of open series occurs at $v^L$ with coefficient $z^{-\lfloor L/2\rfloor}M_D(z)$. The ordinary propagation theorem gives a positive double pole. The common derivative $Q'(r)<0$ then gives
$$
\kappa=r^{-\lfloor L/2\rfloor}\lim_{z\to r}Q(z)^2M_D(z)/q>0
$$
in the difference of logarithmic displacements. In the two-variable case the normalized difference is regular by the rank-one adjugate argument. When $l=D_S-2<L$, substituting $u^2=v/\sqrt{p(v)}$ gives the factor $r^{-l/2}$, and multiplication by the initial open residue gives the further factor $1/q$. Extending the witness by independent even strips at the two outer ends gives the coefficientwise Fibonacci product lower bound, also by applying the one-ended attachment theorem twice in succession. Thus the insertion coefficient is positive. At $l=L-1$ the leading degrees tie and have the same sign. At $l=L$ displacement is one degree higher. The rational pole orders therefore agree with the statement, including the exact $m^{d-3}\varphi^m$ order and positive asymptotic for the sixteen seams. I found no missing cancellation or reversal of sign.

## Added density result

I checked `density.tex` separately. In the two adjacent deficits of one length the exponent $N$ at $d$ becomes $N+1$ at $d-2$. The generating-function correction is $v^2e^{f_1(v)}$ with a further factor $\varphi$, and the open mod-three principal amplitude tends to $1/q$. This gives $\varphi q s^2 B_N(s)$. The witness at lengths three and four gives $\eta\ge r^3/q$, hence $h_\sigma\ge r^2$. The first power is $s^3$, including when $L=\infty$. In the bounded regime $Ns^L=O(1)$ the amplitude and its angular derivative have the quoted relative bound since the two contributions at the real saddle are positive, also when they have the same order. In the diverging regime the Gaussian estimate for $f_2$ on the first circle suffices with the factor $e^{-(N+1)g(s)}$. The lower multiplicity omitted from the adjacent sum is bounded by the mod-three count at deficit $d-4$, giving $O(s^4)$ after division. At bounded deficits the falling factorials and the shift $N+1$ agree with the direct expansion. In the all-prime corollary the argument needs only equality of the first four ordinary coefficients, giving $O(Ns^4)=O(s)$ throughout the quoted range, including its endpoint. No assumption of ordinary torsion is needed.
