# Independent audit of the two refinements to the uniform cutoff

**Verdict.** Both proposed sufficient cutoffs are valid under the hypotheses of the three-row paper. I find no defective short-column partition, mixed sign, boundary case, or rounding step. Counting the occurrences of all six node types before rounding gives $16+\lfloor(8M+6)/19\rfloor$, even if parallel joins are allowed. For simple joins the cases of small slack in the graph inequality give the stronger simultaneous numerator bound
$$
  \boxed{15+\left\lceil 8M/19\right\rceil}.
$$
It is sensible to take the minimum with the existing bound and the short refinement at small $M$. The conclusions concern sufficient lengths only. They give neither the least length required by a particular graph nor a lower bound on actual grid realization.

## 1. Scope and the two coefficient blocks

Here $M$ counts all matchings in the larger exterior, including joins and the empty matching. I used the raw terminal lists in the labelled transitions, the growth and summation identities for fixed attachments, the mixed construction in the effective theorem, and the two starting indices of the pencil lemma in the uniform theorem. A long list has $z+1$ entries and a short one has $z$. In the pencil notation the starting index used by the short argument is
$$
 s=\min\{d(I),1+d(J)\}.
$$
A degree-zero row partition bounds $d(I)$ by projections of the crossing constant columns. A partition of the degree-one columns into a block with zero $V$, one with zero $U$, and an omitted block bounds $d(J)$ by the number of common short rows plus the number of omitted columns. These claims hold over integral presentations. In the latter case quotienting the integer kernel by its two pure kernels gives a free group, since those kernels are primitive in disjoint coordinate blocks. Its projection to the omitted block has rank at most the size of that block, and its kernel is the intersection of the two remaining images in the short rows.

There is an essential multiplicity convention. At fixed total degree $i$ and fixed old degree, a matching indexes at most one column after common target pivots. For inclusion or projection the common target boundary is redundant by the mixed relation on the source boundary and the equality $d_T f=f d_S$. The mixed unit then eliminates the common target generator, leaving a single coefficient column and only the source boundary. The coefficient column appears at the total degree of that matching and the boundary one degree earlier. In the connecting case the source and suspended target use disjoint matching sets. This argument concerns each fixed old degree. It does not permit charging two old degrees at a given mask to a single column.

## 2. All six short and long partitions

Write $m.j$ for allowed mask $m$ in old degree $j$. The short lists resulting from the raw ranges are as follows.

| Residue | Short positions | Additional bound on $s$ |
|---|---|---|
| A0 | 5.1 | $N_1+N_4$ |
| A1 | 0.0, 1.0, 4.0, 5.0, 5.1 | separate the two variable targets |
| A2 | 0.0, 1.0, 2.0, 4.0, 5.0, 5.1, 6.0, 6.1 | $1+N_0+N_4$ |
| B0 | 2.1 | $N_4$ |
| B1 | 0.0, 2.0, 2.1, 4.0, 4.1 | $1+N_0$ |
| B2 | 0.0, 2.0, 2.1, 4.0, 4.1, 5.1 | $1+N_0$ |

I allowed a possible entry at the same position, at any one-bit enlargement preserving old degree, and at a differential to the preceding old degree with fixed mask. This includes every internal deletion, coefficient relation, join deletion, and old differential after the mixed pivots.

* A0 separates the long row 5.0 from all other long rows. The only possible crossing sources are 1.0 and 4.0, since 7.0 is absent. Together with $N_5,N_7,N_6$ these counts have disjoint mask supports.
* B0 separates the two old degrees among long rows. Only 4.1 can reach both. In particular 2.1 is short. The other three counts are $N_2,N_3+N_6,N_0$.
* A1 has four disjoint support sets $\{0,4\},\{5\},\{2,6\},\{7\}$. The ranks of either variable block are bounded by its row and column counts.
* In A2 omit 0.0 and 4.0. Every short row hit by columns of masks 1 or 5 has mask 1 or 5. Every short row hit by masks 2 or 6 has mask 2 or 6. Each omitted mask has a single old degree, giving the stated cost. The other bounds use $N_5,N_6,N_7$.
* In B1 and B2 omit 0.0. The short rows hit from mask 2 have mask 2. Those hit from masks 4 or 5 have masks 4 or 5. The other counts use the variable source mask sets and their union of target masks, supported away from 0.

Consequently $4s\le M+1$ for every individual presentation. Empty short lists at actual degree zero cause no exception. In A and B the failure condition $\lceil 2k/3\rceil<s$ gives $8k\le12s-12\le3M-9$.

## 3. The shorter C estimate

Use occupied rows for $S_i,D_{ij}$, and let $D_0=|D_{ab}|$, $N$ count the internal matchings without a join. The active rows $P_a,P_b$ consist of matchings in $S_a,S_b$ obtained from $D_{ab}$ by deleting one join.

For C1 the only long columns reaching both sides of the partition separating $S_a$ are at $D_{ab}$. Their projections at $S_a$ belong to the subgroup generated by those active rows. Bounding the generator count of the subgroup by that of this ambient group is legitimate for finite abelian $p$-groups. C2 uses the two variable row supports directly. In C3 the partition $\{D_{ac},S_a\}$ versus the remaining short columns has common short rows only at $S_a$, and only the $D_{ab}$ columns on the other side can reach them. Interchange the two named rows to obtain the second bound. Thus
$$
 \min\{D_0,P_a,P_b\}\ge s-\mathbf1_{k_0=3}.
$$

For each internal matching the nonisolated part of the bipartite graph of compatible joins at $a,b$ has at most two components. In the simple case a vertex has at most one forbidden opposite endpoint. With parallel joins, three nonempty components would force all opposite endpoints of components two and three to equal the endpoint of any first-side vertex in component one. Repeating with component two forces every opposite endpoint to be the same, which precludes three components. Hence $P_a+P_b\le D_0+2N$. The five other proper classes have combined size at least $5s-1,5s,5s-2$. Adding twice these bounds to $2D_0+2N\ge D_0+P_a+P_b$ yields $13s\le2M+2,2M,2M+7$.

Since the three C indices are $3z+1,3z+2,3z$, failure gives $k\le3s-2,3s-1,3s-3$, hence $13k\le6M-20,6M-13,6M-18$. The A/B inequality also implies $13k\le6M-13$. Therefore all failures are strictly below $\max(1,\lfloor6M/13\rfloor)$, as claimed. The maximum with 1 protects the separate term $C_0$.

## 4. Periodic relations and the mixed cone

For a finite abelian $p$-group $X$ and a subgroup relation $B\subseteq X^2$, let $H$ be the states on finite zero-to-zero walks and $R_n$ those reached from zero in $n$ steps of $B\cap H^2$. Padding by zero steps permits addition of walks. Both projections of the restricted relation are onto. For $Q=H/R_h$ the projected relation reaches exactly $R_{h+n}/R_h$ in $n$ steps. Inductively, the inverse image of the previous reachable subgroup is $R_{h+n-1}$, and the next image contains $R_h$. In the adjacent-pair presentation on $n+1$ copies of $Q$, surjectivity of the first projection moves every generator to the last copy. The kernel on this copy consists precisely of the reachable states, by cancellation of consecutive coordinates. These are the degree-$n$ parts of a module with $d(Q)$ degree-zero generators, the group relations and the linear pair relations. Its lengths eventually vanish. The affine lemma forces vanishing already from $d(Q)$. This proves
$$
 (B\cap H^2)^n=H^2\quad(n\ge h+d(H/R_h)).
$$

Suppose each $w\in W\le X$ admits a two-step return in $B$. The difference of the two-step output and input, reduced modulo $R_2$, defines a homomorphism $H\to H/R_2$. It is onto by summing its values around an even-length walk from zero to any prescribed state. For $w\in W\cap H$, concatenating its return with walks from and to zero puts the intermediate state in $H$, so the homomorphism kills $W\cap H$. This gives $d(H/R_2)\le d(X/W)$. There is no need to suppose $W\subseteq H$.

After removing the no-join subcomplex and projecting proper restrictions onto components, all surviving old positions have degree zero. One cannot form the needed decomposition of the mixed equations by simply discarding the join-deleting part of the connecting map. Using the integral cone of $g(s,t)=(p^a s,-f(s)+p^e t)$ retains that part as a horizontal arrow. Its projection onto the cokernel is a quasi-isomorphism by degreewise injectivity. With internal edges ordered first, divide the horizontal sign by $(-1)^q$ and the alternating two-join deletion sign. For the off-diagonal term from shifted source to suspended target the sign is $-(-1)^{|\tau|}$ times the deletion sign and $q=|\tau|+1$. Hence this normalized term has sign $+1$. The negative suspended differential and the negative shifted-copy differential supply precisely the other possible signs. These normalized maps commute with the internal differentials.

Fixed-join homology groups have generator number at most the corresponding count of eligible larger internal matchings. Common inclusion or projection copies give one cyclic coefficient group by a unit pivot. For the connecting construction the two sides are disjoint and the short exact sequence gives the bound. This remains valid on the downward-closed internal matching sets obtained by allowing an additional specified row join. In particular each single cut has a sufficient whole-period count $P_{i|j}$ for either incident row $j$. The two join counts form a subcomplex and quotient, so the total homology length is the sum of the cokernel length at internal degree $i-1$ and kernel length at internal degree $i-2$. The source and target lengths are affine along each residue.

For a pair of fully eligible distinct endpoints, the two assignments of endpoints to each pair of distinct rows give six double nodes. Alternating them with singles gives a twelve-step cycle. Restrict all internal matchings to avoid both endpoints. This is already the actual model at each double. At a single it includes into the full model for that single. On these restricted complexes call a node F if all its chosen joins belong to the smaller attachment, and E otherwise. Deletion cannot send F to E. The maps between like types are identities and every map from E to F has the same formula, including the extra positive connecting term above. Therefore any homology element at an E node extends around the cycle by that single common map. If all nodes have type F, use the identity around the cycle. The maps into the actual single complexes respect incidence.

When a join is absent from the smaller graph it belongs to two double choices, so at least two double summands for each full endpoint pair admit independent two-period returns. If no join is absent all six do. Different unordered endpoint pairs have disjoint double summands. Thus with $U_{ij}$ the number of unmarked double matchings for a row pair, $2+U_{ij}$ is sufficient at that double cut. Put $P=\sum_{i\ne j}P_{i|j}$, $D=\sum_{i<j}|D_{ij}|$, $F=\sum_\tau t_\tau(t_\tau-1)$, where $t_\tau$ counts fully eligible endpoints remaining after the internal matching. We have $\sum U_{ij}\le D-F$.

## 5. The graph inequality

The pointwise inequality $7P+5(D-F)\le8M$ is correct. For a fixed internal matching, write the three sizes of eligible endpoint sets as $A\ge B\ge C$, their sum as $S$, and the number of injective triples as $T$. The slack is $8+8S+3D+8T+5F-7P$.

* If $C=0$, then $P\le S$. If $B=C=1$ with coincident singleton endpoints, let $x$ indicate membership of that endpoint in the first set. The slack is at least $10+8x$. With distinct singleton endpoints let $x$ count how many lie in the first set. The slack is at least $8A-4x-1>0$ since $x\le A$.
* For $B\ge2,C=1$, let $x,y$ indicate membership of the singleton in the first two sets. Using an intersection bound of $B$ for those sets gives a lower bound $2+3(AB-A-2B)+4(x+y)+8T$. The first two terms are at least $-4$, and $x+y=0$ implies $T\ge2$.
* For $C\ge2$, the lower bound before $8T+5F$ is $8+3(AB+AC+BC)-6A-9B-12C$, nondecreasing in each argument and at least $-10$. Three identical two-element sets give $F=2$. Otherwise a distinct representative system exists and there are at least two. For existence, if the last two sets together have at least three elements, every first choice leaves those two sets nonempty with union of size at least two. Otherwise choose first outside their common two-element set. Given a representative system, an unused alternative gives another one immediately. If every alternative is already used, following alternative choices among the rows gives a directed cycle and a second system.

The graph estimate even tolerates parallel joins. First keep one representative for each eligible row-endpoint incidence and use only those representatives to construct the marked cycles. Adding an extra copy of $(i,x)$ leaves $F$ unchanged. Write $m_j,m_l$ for the numbers of joins in the other two rows avoiding $x$, and $b=\mathbf1_{m_j>0}+\mathbf1_{m_l>0}$. Then $\Delta P=b$ since no pre-existing support changes, $\Delta D=m_j+m_l$, and $\Delta T\ge0$. The increase in slack is at least $8+3(m_j+m_l)-7b\ge8-4b\ge0$.

## 6. End fragments and a stronger rounding rule

The path on $k$ actual double nodes has $k+1$ singles. Put a zero double just outside each end. It now has $L=2(k+1)$ steps in the six-node cycle. In a fixed residue and orientation a chosen node type first occurs at offset $d\in\{0,1,2,3,4,5\}$. Its occurrence count $c$ satisfies
$$
 c-1=\lfloor(L-d)/6\rfloor.
$$
If $c=0$ the right-hand side is $-1$ and that cut gives no assertion. If $c\ge1$, exactly $c-1$ whole periods lie between its first and last occurrence. Increasing $k$ by 3 preserves both fragments and adds one whole period. The exterior zeros enforce the two endpoint equations. They also permit padding any valid assignment, so every state at the cuts lies in $H$.

If the middle relation is all of $H^2$, the two fragments can be chosen independently with cut values in $H$. For a prescribed starting value in $H$ there are $b$ one-period assignments ending anywhere in $H$, independent of the start by surjectivity and equal fibers. In $n$ periods all prescribed endpoint pairs then have $b^n/|H|$ assignments, by equal fibers for the endpoint projection. At zero periods the full-relation premise forces $H=0$, with one empty assignment. This proves constant increments from the cut threshold. In particular $k\ge3r+2$ suffices for a uniform requirement of $r$ periods, since $d\le5$.

One can retain the offsets until after summing. If **no cut** has a certified sufficient number of periods, then for each single type and for each of its two incident row choices,
$$
 P_{i|j}\ge c_{S_i}.
$$
For every double type,
$$
 U_{ij}\ge c_{D_{ij}}-2.
$$
These are just the integer negations of $c-1\ge P_{i|j}$ and $c-1\ge2+U_{ij}$, valid also for absent types. Including the two exterior zeros gives
$$
 P\ge2(k+1),\qquad D-F\ge\sum U_{ij}\ge k+2-6=k-4.
$$
Consequently $8M\ge19k-6$. At every index
$$
 k\ge K_* = 1+\left\lfloor(8M+6)/19\right\rfloor
$$
at least one cut certifies affine growth on the relevant residue, and it continues to do so on every later period of that residue. This holds uniformly in the internal degree because all counts above are independent of it. The A/B failure estimate implies $19k\le8M+6$ as well. The originally proposed periodic threshold is safe since $K_*\le3\lfloor(8M+30)/57\rfloor+2$. For example, put $8M+30=57q+b$ with $0\le b\le56$. Then $K_*=3q+1+\lfloor(b-24)/19\rfloor\le3q+2$.

## 7. A cleaner bound for simple joins

In the three-row board model, the following argument removes the residual additive term in the preceding floor. Suppose $19k\ge8M$ and no cut has enough periods for the full relation criterion of §4 at the fixed degree. This implies failure of every coarse test in §6. At the exceptional configuration we will use the generator number of the actual group, which can be strictly smaller than a coarse count. Let $E_\tau$ denote the slack in Section 5 for a single internal matching. Then
$$
 \sum_\tau E_\tau+7\big(P-2(k+1)\big)
       +5\big(D-F-(k-4)\big)
 =8M-19k+6\le 6.
$$
All terms on the left are nonnegative integers. In particular $P=2(k+1)$ and every $E_\tau\le6$.

Only two profiles of eligible sets can have such small slack.

| Eligible sets, up to permutation | $M_\tau$ | $P_\tau$ | $(D-F)_\tau$ | $E_\tau$ |
|---|---:|---:|---:|---:|
| Three copies of the same two-element set | 13 | 12 | 4 | 0 |
| Two copies of a two-element set and one of its singleton subsets | 10 | 8 | 4 | 4 |

To prove exhaustiveness, revisit the three cases of Section 5.

* $C=0$ gives slack at least 8. For $B=C=1$ the earlier bounds are at least 7 except possibly for distinct singletons with $A=x=1$. In that case two of the three singleton sets coincide, giving $M=6,P=4,D=2$ and slack 10.
* For $B\ge2,C=1$, when $x+y=0$ the slack is at least 12. When $x+y=1$, removing the singleton from the other sets leaves one of size at least two and one nonempty, so $T\ge1$ and the slack is at least 8. When $x+y=2$, the lower bound is $10+3(AB-A-2B)+8T$. Unless $A=B=2$, we have $AB-A-2B\ge-1$, giving at least 7. For $A=B=2$, distinct two-element sets containing the singleton give a triple, leaving precisely the second profile.
* For $C\ge2$ outside the first profile, $T\ge2$. Slack at most 6 would force the lower bound before $8T+5F$ to equal $-10$, and every intervening bound to be exact. Its strict increase in $A$ and $B$ for fixed remaining sizes, together with the ordering, forces $A=B=C=2$. Equality in the lower bound for $D$ forces all three pairwise intersections to have size two, contradicting the exclusion of the first profile.

Let $n,m$ count these profiles in the order of the table. Then $m\le1$ and
$$
 M=13n+10m,\qquad k=6n+4m-1,\qquad
 4n+4m=D-F\ge k-4.
$$
Hence $n\le2$, and $19k-8M=10n-4m-19\ge0$ forces $n=2,m=0$. This leaves just $M=26,k=11$.

The two internal matchings are the empty one and a single edge. That edge avoids both fully eligible endpoints, since the second matching has the same eligibility profile as the empty one. If the smaller attachment lacks a join at row $i$, its summand at $S_i$ has no smaller part. Its larger internal complex is the two-term complex of the single edge with unit differential. Thus this summand has zero homology in all three mixed models and in each ordinary model. The other single join at that row contributes at most two generators. The cut at $S_i$ has four occurrences, so its three whole periods suffice by the relation bound with $h=0$. If all joins belong to the smaller attachment, all double summands are marked and every double cut needs at most two periods. Each double cut has at least four occurrences. Either way a cut suffices.

We have proved that a failure in C requires $19k<8M$. The A and B estimate also implies this strict inequality. Therefore
$$
 K=\left\lceil8M/19\right\rceil
$$
is sufficient for simple joins. It is at least one, as required for the isolated $C_0$.

## 8. Returning to the paper

The common interior comparison applies before the reductions, including to the mixed chains by their short exact sequence. The eventual three-step slopes therefore agree among residues. For any valid common starting index $K\ge1$, the coefficient of $(1-x)(1-x^3)$ times a family series is zero from $K+4$ on. The three exterior summation multipliers have degrees 12, 12, 11, and the correction has degree at most 16. This gives the numerator bound $K+15$. The coefficient map recursion, coefficientwise exact divisions by $1+t$, and differences introduce no additional $x$-degree. The mixed cone argument was for arbitrary positive exponents. Identifying the integral torsion images via the mixed connecting sequence still uses the simultaneous exponent hypothesis of the effective theorem. The denominator has constant term one in $x$, so the resulting finite cutoff detects every occurring elementary divisor.

## 9. Independent finite checks

The standard-library program `check.py` runs with `python3 -B check.py` and imports no project modules. Its saved counts are in `checks.log`. There were 58 short/long support partitions, 2,994 boundary-offset checks, 78,125 profiles of the seven possible eligible endpoint types, and 100,000 values of $M$ for rounding. The relation checks enumerated all 12,773 subgroups of $X^2$ over the four groups $X=\mathbb Z/2\oplus\mathbb Z/4,\mathbb Z/2\oplus\mathbb Z/8,(\mathbb Z/4)^2,(\mathbb Z/2)^2\oplus\mathbb Z/4$. They computed generator counts for quotients directly from $|H/(pH+R_h)|$. Independent one-step dynamic counts on 400 deterministic random diagrams over $\mathbb Z/2\oplus\mathbb Z/4$, in all three starting phases, passed 155,418 individual cut checks of the second difference. These computations test the abstract relation and graph estimates. The mixed sign and cone comparisons above are algebraic arguments.

A second standard-library check, `python3 -B cone.py`, evaluates integral cone maps for all 64 subsets of six internal edges and all 64 subsets of the six joins to two fully eligible endpoints, for each of the three mixed maps. It computes both alternating deletion signs before normalization. The 12,288 decorated cycles gave 147,456 incidence identities. The run checked 1,908 vertical differential squares, 3,456 normalized chain maps, and 2,304 compatibility squares for the restricted models. It exercised 1,584 off-diagonal connecting terms. A separate pass through all 128 choices for the smaller attachment at $M=26$ checked 756 integral contracting homotopies in the missing-join cases. The two remaining choices have every double marked. The counts are in `cone.log`.
