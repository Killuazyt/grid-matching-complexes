# Supplementary referee report on effective computation

I reviewed the proposed addition effective.tex, supplied separately after the frozen manuscript. I use the established conclusions and constructions of Section 9. This review is mathematical and uses no comparison implementation.

**Verdict.** The proposed algorithm terminates and computes the least annihilators. The numerator bound $6eM+16$ holds for each fixed prime dividing the simultaneous annihilator, including for the integral map groups. I found no counterexample. Two useful clarifications are to spell out freeness of the integral chain groups in the short exact sequence of pairs and to put the input degree $i+1$ explicitly on the connecting map.

## Recovering the least common exponent

**Lines 15–35.** Write $A\hookrightarrow B\twoheadrightarrow C$ for the actual free chain complexes. The kernel of the homology inclusion is a subgroup of $H_i(A)$, its image is a subgroup of $H_i(B)$, and its cokernel is isomorphic to a subgroup of $H_i(C)$ by the long exact sequence. This last embedding is essential because a quotient of a torsion-free abelian group can have torsion. Thus taking all three additional groups cannot enlarge the least simultaneous annihilator.

By the prime-detection result, the primes already appear in the three original groups through length $3M+16$. For any tested power, the series for factors of order at least $p^a$ has numerator of degree at most $3aM+16$. Indeed the same bound applies to each of the two successive coefficient-length series and the rational series in the universal coefficient argument. For $a=1$ the preceding series is zero. Dividing the numerator by $1+t$ cannot raise its $x$-degree. As the denominator has constant term one in $x$, testing all lengths up to this bound detects nonvanishing. The condition is monotone in $a$ and eventually false by the uniform annihilator. The first failure therefore gives exactly one plus the highest exponent. This is an effective procedure, with no advance bound on the number of iterations needed.

## The three homology kernels

**Lines 37–52.** For the graded splitting by exterior faces, $d_A\delta+\delta d_C=0$. Consequently $\delta$ has degree zero as a chain map to the signed suspension with differential $-d_A$. Lifting $c$ to $(0,c)$ in $B$ identifies the homology map with the connecting morphism $H_i(C)\to H_{i-1}(A)$ under the chosen convention. The three kernels in the proposal are therefore the original kernel, the image, and a group canonically isomorphic to the cokernel, all indexed by the same $i$. Internal differentials preserve the exterior matching, so only exterior deletions contribute to $\delta$.

## Mixed coefficients and the connecting image

**Lines 54–82.** The pair complex is a pullback in modules over $\mathbb Z/p^{a+e}$. The projection to $S_a$ is surjective degree by degree. Since the integral chain groups of $T$ are free, multiplication by $p^a$ identifies $T_e$ with the kernel of $T_{a+e}\to T_a$. This proves the asserted short exact sequence. A splitting over the coefficient ring is unnecessary.

For the connecting map in question write
$$
H_{i+1}(S_a)\xrightarrow{\partial_i}H_i(T_e).
$$
An integral lift $s\in S_{i+1}$ has $ds=p^a u$ with $du=0$ by freeness. A lift to the pair complex is $(s\bmod p^a,f(s)\bmod p^{a+e})$, whose differential is $(0,p^af(u))$. Thus
$$
\partial_i=\big(H_i(T)\to H_i(T_e)\big)\,H_i(f)\,\beta,
$$
where the integral coefficient connecting map $\beta$ has image $H_i(S)[p^a]$. This includes the signed target, since the chain map identity there already uses $-d_A$.

For an actual positive-length grid the reduction map on $H_i(T)$ has kernel $p^eH_i(T)$. Its intersection with the $p$-primary subgroup is zero. Indeed if $p^ex$ is killed by a power of $p$, then $x$ is itself $p$-primary and is killed by $p^e$. It follows that the connecting image has the length of $H_i(f)(H_i(S)[p^a])$. This injectivity assertion is used only on the actual strips. No assumption about torsion exponents of auxiliary isolated states is necessary.

Denote this length by $J_i$ at fixed length. Exactness gives
$$
\ell H_i(Y)=\ell H_i(T_e)+\ell H_i(S_a)-J_i-J_{i-1}.
$$
Since the excess variable is $j=i-n$, the last two terms give $(1+t)J$. For $T=\Sigma A$ one has $F_{T_e}=t F_{A_e}$, with no shift of $S$. There is no omitted term below the normalization, since the images in question are subgroups of the target homology. Subtracting $J$ from the series of lengths of $H_i(S)[p^a]$ now computes the $p^a$-killed subgroup of the integral kernel directly. This avoids any interchange of kernel and coefficient reduction.

## Growth, series and the numerical bound

**Lines 84–107.** The chain equivalences used for a strip act on an old cell with the exterior matching fixed. Degree-zero maps commute strictly with the inclusion, projection and off-diagonal exterior deletion, including after translations that keep the old differential matrices unchanged. Hence they give morphisms of the short exact sequences for $Y$. They induce homology isomorphisms on the two outer complexes by the original labelled homotopy equivalences and coefficient reduction. The long exact sequences then give homology isomorphisms on the middle complexes. One need not construct a compatible chain homotopy on the pullbacks.

Within each degree the defining congruence of $Y$ separates by old basis cell. Consequently sums and intersections for coordinate subcomplexes are preserved, even when a deletion from a relative exterior face lands in a common face. Initial kernel inclusions in the growth argument only require degree-zero labelled maps. These induce the required morphisms by the same naturality. For one old cell, each of $S,T$ has at most $M$ eligible exterior coordinates, counted over all degrees. The short exact sequence gives total chain length at most $aM+eM$. All lengths here agree with base-$p$ logarithms, regardless of which of the three coefficient rings is used for a module killed by the smaller power. The same bound controls the effect of boundedly many omitted end cells. Thus the kernel iteration stabilizes and the interior comparison forces equal slopes exactly as in Section 9. The shifted target introduces no new lower degree. Exactness also gives the required lower vanishing for $Y$, and bounded exterior size gives bounded normalized degree. The resulting bound on the numerator is $3(a+e)M+16$.

For the third map alone one can even use $eM$ in the single-cell bound. The exterior matching sets for $C$ and $A$ are disjoint and $a\le e$. The stated common bound does not require this improvement.

**Lines 109–117.** After multiplication by $Q-tR$, the numerator of $(1+t)J$ is divisible by $1+t$ coefficientwise in $x$. The quotient has no larger $x$-degree. For an individual cyclic factor of order $p^r$ the contribution to $K_a$ is $\min(a,r)$. The second difference $2K_a-K_{a-1}-K_{a+1}$ counts exactly the factors of order $p^a$. The endpoint conventions $K_0=0$ and $K_{e+1}=K_e$ are valid also at $e=1$, so no test at $a=e+1$ is needed for this numerator bound. Every term used is bounded by $3(2e)M+16$. The absolute and relative series admit the same calculation with no subtraction of $J$. Multiplying the first $6eM+16$ positive-length coefficients by the known denominator determines every numerator, since the constant coefficient of the positive-length series is zero. The all-torsion-free case gives least annihilator one by the empty product.
