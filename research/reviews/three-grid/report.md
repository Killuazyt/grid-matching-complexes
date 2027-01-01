# Referee report on the integral classification for the three-row grid

## Verdict

**The stated integral homology classification is supported.** I found no mathematical counterexample or missing hypothesis in the passage from graph matchings to the final groups. The public presentation is the augmented, signed simplicial chain presentation of the matching complex of the open Cartesian grid. The conclusion gives an additive isomorphism with a finite free abelian group in every degree. The two most important auxiliary results to cite alongside `GridPresentation.classification` are `GridPresentation.quotient_exact` and `GridPresentation.is_cycle_boundary`. They explicitly settle the exactness of the chosen quotient relation and the closure of boundaries among cycles.

This finding concerns reduced integral simplicial homology. It does not establish any homotopy decomposition, choice of a natural basis, comparison with an external formal topology library, or assertion about different boundary conditions on the graph.

## Exact scope and indexing

Use $P_n$ for a path on $n$ vertices, take $G_n=P_3\square P_n$, and write $M(G_n)$ for the matching complex. For every $n\in\mathbb N$ and $m\in\mathbb Z$, the result in conventional dimension indexing is

$$
\widetilde H_m(M(G_n);\mathbb Z)\cong \mathbb Z^{f(m+1-n,n)}.
$$

Here $f(j,n)$ is the integer coefficient of $x^nt^j$ in $P(x)/(Q(x)-tR(x))$, extended by zero to negative lengths and negative marker indices. With $L=(1-x)(1-x^3)$, the operators in `ThreeRanks.lean:163–164,266–267,284–293` give

$$
\begin{aligned}
 P &= L(1+x^2)(1-2x+x^2+3x^4-3x^5+x^6+x^7+2x^8), \\
 Q &= L^3(1-x-x^3), \\
 R &= 2x^{10}(1+x+x^2+4x^3+5x^4+3x^5+x^6).
\end{aligned}
$$

The group is nonzero exactly when $n-1\le m\le n-1+\lfloor n/10\rfloor$.

* `GridTheorem.lean:49–69` quantifies a single $f:\mathbb Z\to\mathbb Z\to\mathbb Z$, proves existence and uniqueness among **all** solutions of `Series`, and then quantifies every natural $n$ and integer $j$. The size $q=\uparrow n+j$ is integer addition. Taking $j=m+1-\uparrow n$ covers every integer dimension, without truncated subtraction. The separate theorem `integral` at lines 18–20 explicitly quantifies $n,q$.
* The formula is proved coefficientwise. `Series` imposes zero for negative length, with the unit source only at $j=n=0$ (`ThreeRanks.lean:122–128`). Although no initial condition at $j=-1$ is assumed, $Q(0)=1$ and $R$ starts at length 10. Strong induction in the length, simultaneously for every $j$, proves uniqueness (`ThreeRanks.lean:374–438`). The support theorem, nonnegativity and the rank-zero criterion give zero coefficients for negative $j$, and only finitely many $j$ at each length. This justifies the ordinary generating-function reading.
* `ThreeRanks.lean:43–73,99–120,331–366,491–496` links the absolute size recurrence, the normalized index and the polynomial identity. The selected goal is `.ranks`. The auxiliary return count answers a different question. The equality to a natural rank cast into the integers and the explicit $0\le f(j,n)$ prevent `.toNat` from silently erasing a negative coefficient.
* The empty face has size 0 and simplicial dimension $-1$. At $n=0$ there is exactly one matching, the empty matching, and no one-edge matching. This gives $\widetilde H_{-1}=\mathbb Z$ in the augmented convention. At $n=1$ there are two mutually incident edges, hence two vertices in the matching complex and $\widetilde H_0=\mathbb Z$. At $n=10$ the ranks 273 and 2 occur in dimensions 9 and 10. The support and diagonal statements in `GridTheorem.lean:22–46` use matching size throughout. For instance the dimension on the diagonal is $11k-1$.

## What the chain presentation represents

### The graph and the orientation

1. `ColumnEdges.lean:14–32,42–61` uses rows in `Fin 3` and columns with $1\le c\le n$. Each sum of two opposite truncated natural differences is an absolute difference. Distance one together with weakly increasing coordinates is exactly a step right or a step down. `orientation` proves that exactly one ordering represents each adjacent unordered pair. Pairwise endpoint disjointness excludes repetitions, admits nonmaximal matchings and imposes no separation between distinct disjoint edges. In particular the definition does not require an induced matching. There are no diagonal, wraparound or column-zero edges.
2. The orientation of a graph edge and the ordering of a simplex are separate choices. In `GridPresentation.lean:15–26`, vertical edges in column $c$ have keys $-3c+r$ with $r=0,1$. Horizontal edges ending in column $c$ have keys $3c+r$ with $r=0,1,2$. The ranges are disjoint and the keys are injective on graph edges. `GridOrder.lean:28–78` proves sortedness, uniqueness up to permutation, existence for every matching, and preservation by deleting a position. Thus there is exactly one basis orientation per simplex and a face inherits its order.
3. The ambient word set has $24^n$ entries, including invalid words (`ColumnGrid.lean:10–20`, `ColumnGridChains.lean:45–78`). The support restriction is essential. `ColumnEdges.lean:210–220,256–261,283–322` proves the old-column exclusion and the complete support equivalence. In the first step the blank level condition forces the horizontal mask to vanish. The vertical lane is empty or one of the two vertical edges, which share the middle endpoint. At level 7 every matching is allowed (`ColumnRepresent.lean:152–169`). The proofs `represent` and `unique_word` at lines 84–99 and 128–150 establish existence and uniqueness up to permutation. The word representing the empty matching is covered at lines 171–191. No actual matching is lost to an additional restriction on the right end.

### Signed deletion and integer chains

The coefficient of $t$ in the boundary of $l$ is literally

$$
 \sum_{0\le i<|l|}(-1)^i [\operatorname{eraseIdx}(l,i)=t].
$$

See `ColumnBoundary.lean:135–141`. The empty sum is zero and deleting the unique element of a singleton has coefficient $+1$ (`GridPresentation.lean:31–38`, `ColumnFaces.lean:90–103`). This is the reduced differential, including augmentation.

The newest vertical comes first, then the earlier word, then the new horizontal edges in increasing row order (`ColumnEdges.lean:69–86`). If the vertical lane contributes $v\in\{0,1\}$ edges and the old word has length $s$, the old signs acquire $(-1)^v$ and the new horizontal at zero-based position $i$ has sign $(-1)^{v+s+i}$. `ColumnDeletion.lean:43–80,89–119` verifies these signs against literal ordered deletion. `ColumnBoundary.lean:111–141` identifies every matrix entry, and `ColumnFaces.lean:20–39,68–88` proves the sign on each distinct face and zero off the faces. `ColumnGridChains.lean:80–156` justifies integral linear extension on a finite universe.

In `GridPresentation.lean:12–13,25–56` the list of integer multiples is a presentation with repetition. The coefficient function sums repetitions. Reordering, splitting or cancelling terms with the same total coefficient changes no class, as witnessed by the empty bounding chain. The empty list of summands represents zero in all degrees. A unit summand on the empty matching is a different chain in size 0, even when its class vanishes. Requiring legality even for zero summands loses no coefficient functions, since such summands can be omitted.

The bridge is two-sided. `GridChains.lean:14–25,31–68,70–118` proves zero off the legal degrees, validity of reading a chain, equality of the differentials, realization of every vector by a finite chain and equivalences for cycles and bounding chains. Quantification over every target list imposes no extra constraint since coefficients off the legal targets vanish. `GridQuotient.lean:65–78` constructs a legal cycle whose coefficients are the deleted chain, by the square-zero property of the word differential (`ColumnGrid.lean:42–45`, `ColumnTGood.lean:108–156`). In particular the formalism proves that the image consists of cycles.

## Exact quotient and free abelian group

`GridPresentation.lean:40–70` uses `Quot` of the relation
$$
 x\sim y\quad\Longleftrightarrow\quad
 \exists z\in C_{q+1},\quad \partial z+y=x
$$
with equality on every coefficient. Here the chain subscript denotes matching size. The quantifier chooses **one** homogeneous integral chain $z$ for all coefficients, including for negative $q$. A different witness for each target could have been a serious defect. None occurs.

A bare `Quot` of an arbitrary relation could identify elements through its equivalence closure. That risk is addressed explicitly. `GridQuotient.lean:10–32` shows that `send` is surjective on cycles, preserves addition and reflects as well as preserves the boundary relation. `ColumnSum.lean:71–74` defines a basis as an additive surjection on representatives with **exactly** that kernel relation. Lifting its coordinates by `Quot.lift` distinguishes every pair of inequivalent representatives (`GridQuotient.lean:34–38`, `GridTheorem.lean:14–16`). Consequently equality in the quotient is equivalent to the displayed single-boundary condition. This also proves the relation is already an equivalence relation.

The operation in `FreeOfRank` is existential, but its value on every pair of classes is fixed by concatenation on representatives. Every class has a representative by quotient induction. The construction in `ColumnSum.lean:128–158` lifts the coordinate map, proves it bijective and checks the induced operation on representatives. `GridQuotient.lean:40–63` and `GridPresentation.lean:64–70` give pointwise preservation of integer addition on `Fin r → Int`. This forces the abelian group laws. The empty-sum class is zero, and a preimage of the negative coordinate vector gives an inverse. Thus the operation cannot be chosen to conceal a torsion summand. For $r=0$ the function space is a singleton, and for $r>0$ the constant zero and one vectors differ. The nonzero predicate has the intended meaning even in the zero rank case.

## Why the finite certificates give an unbounded statement

The decisive distinction is between the state list and the grid itself. A count on the former alone would not determine the latter's integral homology. I traced the following links.

1. **Unbounded state parameters.** `ColumnStatement.lean:15–57,59–109` selects the fifteen books and specializes the universal `Verified` assertions to the required size at every state, including a separate case for $C_0$. `ColumnTables.lean:300–380` passes from finite checks to all allowed sizes via the linear gap argument. The bounds 17 and 29 in `MarkedGap.lean:293–303` apply to the verification of matrix families. They impose no restriction on the grid length. `ColumnModels.lean:439–492,496–511,528–578` verifies admission of each actual state and lifts the finite pattern checks to arbitrary valid pairs of positions. In particular the branches returning true on inadmissible patterns do not make the conclusion vacuous.
2. **Actual maps on the column.** The ordinary signed matrix products and targets appear in `ColumnEquations.lean:25–43,228–266`. The bound 50000 is a bound on local cell codes, with membership and bounds proved in `ColumnTables.lean:398–413`. `ColumnRawMatrix.lean:125–176`, `ColumnRawSpike.lean:199–212` and `ColumnEncoding.lean:49–110` compare actual column entries and then extend to every allowed integer vector. This last expansion proves the bound cannot discard an occupied coordinate. `ColumnLocal.lean:38–49,58–113` supplies the graded contraction for both forms of output. `ColumnTransportVectors.lean:222–244` and `ColumnRawSpace.lean:79–99,124–146,172–204` check the shift, row reflection, inverse changes of coordinates and commutation with the differential. `ColumnOutput.lean:66–101` handles the reduced output and the next list of occurrences in both directions.
3. **Iteration.** `ColumnSpace.lean:25–48` requires degree-preserving additive chain maps $F,G$ and a degree $+1$ homotopy $K$ with $GF=1$ and $FG+dK+Kd=1$ on the prescribed sublevels. The maps work simultaneously for all eight masks. `ColumnNext.lean:20–76` constructs these laws for every shifted, reflected block. `ColumnTRetr.lean:106–176` lifts a retraction through another column, with the homotopy negated in the two vertical lanes. `ColumnIteration.lean:34–79,105–155` identifies the initial block with the single empty matching and obtains the retraction by induction on arbitrary $n$. `GridIntegral.lean:13–21` discharges the evidence and step hypotheses.
4. **Passage to homology.** The projection $G$ is onto cycles since $GF=1$. It sends boundaries to boundaries. In the reverse direction, if $Gv-Gw=dz$ for cycles $v,w$, the explicit bounding chain is $Fz+Kv-Kw$ (`ColumnClasses.lean:49–95`). This proves exactness of the relation under the retraction over $\mathbb Z$, including potential torsion. `ColumnTerminal.lean:62–129` and `ColumnHomology.lean:46–93,124–183,224–255` identify the terminal coordinates and show all off-degree homology vanishes. `ColumnLengths.lean:13–59` shifts and sums these bases. `ColumnCopies.lean:32–47,73–105,109–146` counts distinct occurrences even when their block labels agree, and `ColumnBranches.lean:20–34,76–105` proves the rank recurrence.
5. **Assembly.** `ColumnRanks.lean:16–24` uses the retraction, the list basis and the coefficient identity to obtain `GridBasis`. In `ColumnConclusion.lean:3–32,42–56` the fifteen equation certificates and fifteen model checks supply closed proofs. `GridIntegral.lean:19` gives `actual_grid_basis`, which `GridQuotient.lean:29–42` transports to the public signed-deletion presentation. `GridTheorem.lean:14–24,55–69` then applies this result without any premise about the correctness of the data. The Euler characteristic files and the auxiliary cellular-dimension assertions are unnecessary for this deduction.

## Independent checks

I compiled small local checks with Lean 4.37.1, `-j1 -DElab.async=false -DwarningAsError=true`, using the supplied compiled import directory. They are separate from the frozen source.

* `Probe.lean` prints the elaborated declarations, selected definitions and dependencies. For `classification`, `integral`, `quotient_exact`, `is_cycle_boundary`, `complete`, `orientation`, `matrix`, `actual_grid_basis`, `grid_retraction`, `evidence` and `all_models`, Lean reported only `propext`, `Classical.choice` and `Quot.sound`. There was no extra premise at the head of the public theorem and no dependence on `sorryAx` or a project axiom.
* `Direct.lean:10–30` proves the right-or-down characterization of an edge, the four endpoint inequalities for disjointness and injectivity of the key on grid edges. Lines 32–122 enumerate the legal matchings once each and work with integer-valued functions vanishing elsewhere. A direct signed sum over these matchings agrees with list deletion, every such function has a representative, and the differential squares to zero. Lines 124–214 prove the exact boundary relation and derive `by_dimension` for every integer simplicial dimension. It gives an additive surjection from these coefficient-function cycles onto the stated integer coordinates with fibers exactly the boundary cosets. This is a semantic check using the public theorems. It does not repeat the lengthy certificate argument.
* `GroupChecks.lean:7–60` proves uniqueness of the induced operation, the abelian group laws with the empty list as zero, equivalence of the representative relation and the six initial rank cases. The dependency checks on the new theorems likewise report only the three standard axioms.

I also tried to falsify the predicted ranks with two executable checks importing only `Std`. These computations are diagnostics. Their implementations have not been formally verified.

1. `Small.lean` enumerates all matchings directly from the two endpoint bits of each edge, with horizontal edges ordered before vertical ones. For $0\le n\le5$ the matching counts, including the empty matching, are $1,3,22,131,823,5096$. The augmented signed matrices reduce with unit integer pivots. In each case the sole nonzero rank occurs at size $n$, with values $1,1,2,5,9,16$.
2. `Morse.lean` generates the graph separately in column-major order and recursively pairs faces by a pivot edge $p$. In the currently available graph, pair faces with no neighbor of $p$ by toggling $p$. Partition the rest by the earliest included neighbor, fix that neighbor, exclude its incident edges and all earlier neighbors, then recurse. This works on the augmented face set, including the empty face. In the order of neighbor branches, with the toggle group last, deletion can only stay in a branch or move later. The reversed paired arrows stay in their group. Within a toggle group they add $p$, which cannot then be deleted along a downward arrow. This gives the acyclicity argument recursively.

   In the quotient by the paired upper faces and their boundaries, a paired lower face at deletion index $i$ is replaced by the other facets of its upper face with signs $(-1)^{i+j+1}$ at $j\ne i$. The acyclic order makes the paired block triangular with unit diagonal up to sign. Hence the upper faces and their boundaries span a contractible subcomplex whose inclusion splits degreewise over the integers. Passing to the quotient preserves homology. The diagnostic checked that the resulting differential squares to zero and reduced its columns by integral unit pivots. It recovered the same six initial ranks, then $31,55,94,163$ at size $n$ for $6\le n\le9$. The first example with two nonzero groups gave the following independent check.

| $n=10$, matching size $q$ | Remaining generators | Rank of outgoing boundary | Homology rank | Simplicial dimension |
|---:|---:|---:|---:|---:|
| 10 | 364 | 0 | 273 | 9 |
| 11 | 94 | 91 | 2 | 10 |
| 12 | 1 | 1 | 0 | 11 |

Every other size had zero remaining generators. A successful unit-pivot elimination exhibits a unit triangular minor for the independent columns, so this check is sensitive to integral primitivity as well as rational rank.

## Reproducibility and review boundaries

The source review covered the relevant declarations and proof bridges in `formalization/lean/*.lean` and the driver `experiments/verification/three_cutoff/replay_lean.py`. For a full run the driver copies the selected sources into a new temporary directory, emits two families of generated modules and compiles the project there, including the final assembly (lines 18–61 and 93–118). The generated `logs.*` and `sites.*` imports at `ColumnConclusion.lean:3–32` are essential. The static Lean files alone do not constitute a self-contained build.

For an archival replay use the full run with `--recheck`. Lines 89–92 and 102–125 distinguish it from `--case`, `--models-only`, `--bridge-only` and `--emit`. Those partial modes do not establish the final theorem. The rechecker targets `GridTheorem` and its import closure. A successful kernel replay and inspection of the axiom lists serve separate purposes. A declared axiom can be accepted by a kernel, and the driver's status line alone is not an axiom audit.

I did not inspect the two Python generators, the emitted log and site modules, external bridge scripts, surrounding manuscript or other reviews. I did not regenerate the certificates, redo a clean build, or independently match the supplied compiled imports byte for byte to the frozen source. The imported-declaration checks above therefore complement a clean replay. No changes to the source appear necessary for the stated homology result. For readers, the highest-value clarification is to give the dimension shift and the augmented $n=0$ convention beside the theorem and cite the two auxiliary quotient and boundary results explicitly.
