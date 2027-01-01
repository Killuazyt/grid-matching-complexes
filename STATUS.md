# Status · 2027-01-01 UTC

[The 13-page algebra paper](paper/profiles) includes optimal presentations
for two adjacent changes. [A further independent check](research/reviews/three-row-interaction/manuscript/review.md)
tests 41,167 lengths in 1,046 presentations.

[PROVED, internal review] The [periodic relation argument](research/reviews/three-row-interaction)
gives $15+\lceil8M/19\rceil$ for simple joins. Theorem 9.6 retains
its shorter proof. The [final count](research/reviews/three-row-interaction/last-cut/review.md)
includes both ways to reach the path family.

[The fresh review](research/reviews/three-row-3b40443) led to two wording changes.
The first manuscript [answers the variable-dimension question](docs/three-row-audit/questions.md)
on MathDB affirmatively. The database cites the paper containing the
stronger CSS claim with its known negative answer. The page status
alone cannot settle priority.

[PROVED, internal review] The [algebra supplement](research/reviews/three-row-interaction)
classifies all possible second differences under coefficient reduction,
with sharp presentation bounds for separated intervals and a specified
family of adjacent changes. See [the scope comparison](docs/three-row-audit/profiles.md).

[The 18-page draft](paper/tails) includes the conditions for arbitrary
selected boards and the minimum for a single change of tail. The
[direct arrow tests](research/reviews/three-tails/selected/arrows.py)
and the checks through length twelve have been replayed.

[PROVED, internal review] [Two fixed tails](research/reviews/three-tails)
produce elementary three-torsion and distinguish a natural image
projection from a spatial image. The [calculator](research/reviews/three-tails/calculator)
handles arbitrary selected boards.

[PROVED, internal review] The [15-page paper](paper/markers) gives
an explicit integral basis of the kernel on the fourth diagonal.
[COMPUTATIONAL] The [width-fourteen extension](research/reviews/three-markers/original/fourteen.md)
exhibits an integral basis with 374 one-term and 52 two-term cocycles.

The [marker calculations](research/reviews/three-markers) give the exact rank
at the bottom, on the first four diagonals and asymptotically at each
fixed excess. These are independent of conjectural priority.

The [54-page first manuscript](paper) now gives the full formula,
the direct proof from four columns, the common summand and the
fixed-attachment calculations. [What this adds](docs/three-row-audit/exterior.md)
lists independent precedents and overlap with the other project papers.

A [separate audit](research/reviews/three-row-interaction) covers the shorter
cutoff in Theorem 9.6. Figure 2 and Remark 2.3 compare the prior
twelve-column construction with Proposition 2.2.

[Six reviews by five AI readers](research/reviews/three-row-cutoff) cover the 47-page
intermediate draft and the evolution of §§9.7–9.8. Run
`make check-three-interpolation-review` for their 17 independent programs.

The [three reviews of the 39-page draft](research/reviews/three-row-a2346a1) include
two complete readings of §§2–6, a new proof at ten and an independent
calculation of all eight sublevels through length seventeen. The
response specifies which claims depend on the labelled theorem.

The [original independent AI reviews](research/reviews/three-row-ade4516) cover the first manuscript.
[SCOPE had already refuted the conjecture at ten columns](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13).
See the [replay and prior work](docs/three-row-literature.md) and
[three source reviews](docs/three-row-audit). The [public event archive](docs/three-row-audit/public-events.md)
anchors both earlier results to October independently of commit dates.
The [additional searches](docs/three-row-audit/follow-up.md) screen
7,871 arXiv entries and check the coverage of archive identifiers.
[The WRS search](docs/three-row-audit/wrs) recovered He's integral family
at lengths $12k$ with the identical signed perimeter cycle.
The project makes no priority claim for the disproof, the threshold,
an integer family, or the local cycle.
The [revised paper](paper) incorporates the [responses to the referees](research/reviews/three-row-ade4516/response.md).
A [second round](research/reviews/three-row-736c636) checked the revised
arguments and an alternative finite derivation of the exact wedge at ten.
The [second response](research/reviews/three-row-736c636/response.md) lists the
changes in the 23-page draft and the exact revision used in §8.
[Two readers of the 23-page text](research/reviews/three-row-d8f3c69)
confirmed the written arguments and independently recomputed the
first ten cases. See their clarification about attaching maps in §8.3.

| Tag | Statement | Evidence |
|---|---|---|
| [REFUTED] | Conjecture 4.1 on one sphere dimension | [Geometric proof at ten](research/proofs/ten-column-witness.md) and [sign test at 17](research/proofs/euler.md) |
| [PROVED, internal review] | Two finite binomial formulas answering the three-row Question 20 together with the sphere classification, and polynomials at fixed distance from the upper end | [Derivation](research/proofs/finite-multiplicities.md), [independent calculation](research/reviews/three-finite) |
| [FORMALIZED] | All reduced integral groups of the three-row grid, from the signed matching boundary to the unique coefficients of the rational series, including support, ranks at ten and the diagonal | [Theorem](formalization/lean/GridTheorem.lean), [definitions and verification](research/proofs/grid-homology.md), [independent statement review](research/reviews/three-grid) |
| [FORMALIZED] | Two independent integral cocycles at 10 and derivations of the ten finite cell polynomials | [Lean 4](formalization/lean), [precise scope](research/proofs/ten-column-witness.md#what-lean-proves) |
| [PROVED, internal review] | At least $2^j\binom{n-9j}{j}$ simultaneous spheres of dimension $n+j-1$ for $n\ge3$, $0\le10j\le n$ | [Explicit joins and ordered deletions](research/proofs/ten-column-witness.md#many-lengths-at-once) |
| [FORMALIZED] | Signed face sum and transfer, with the first negative normalized Euler characteristic at 17 | [Lean 4](formalization/lean) and [hand check](research/proofs/euler.md) |
| [PROVED, internal review] | The normalized Euler characteristic never vanishes. The sharp window for both signs is 22, with density one half for each sign on every arithmetic progression. | [Proof](research/proofs/sign-runs.md), [exact bounds](experiments/verification/check_sign_runs.py) |
| [PROVED, computer-assisted] | At length 10 the two nonzero reduced groups are $\mathbb Z^{273}$ in dimension 9 and $\mathbb Z^2$ in dimension 10 | [Labelled chains](research/lemmas/strip-chains.md) and [independent Morse check](research/lemmas/morse-check.md), [signed replay](research/reviews/three-row-ade4516/integer-replay.md) |
| [PROVED, computer-assisted] | The prediction holds exactly for $1\le n\le9$. Each ten columns carry two shifted copies of the remaining strip as wedge summands. | [Propagation proof](research/proofs/propagation.md) with finite input |
| [PROVED, computer-assisted] | Over the integers or any field, all and only degrees $n-1$ through $n-1+\lfloor n/10\rfloor$ occur. At $n=10q$ the highest rank is $2^q$. | [Support](research/proofs/support.md) and [top rank](research/proofs/top-rank.md) |
| [COMPUTATIONAL] | Signed counts through 40, uncompressed integral homology through 22 and compressed integral homology through 150 | [Reproduction](experiments/README.md) |
| [FORMALIZED] | Rank and return coefficients from the transition data at every length, including agreement with the grid signed count and arithmetic of the desuspension bounds | [Scope and proof](research/proofs/normalized-ranks.md), [Lean files](formalization/lean) |
| [FORMALIZED] | Reduced outputs and next input arrays, signed translation and reflection, cycles modulo boundaries on the iterated occurrence list | [Proof](research/proofs/column-iteration.md), [independent finite test](research/reviews/three-bridge) |
| [FORMALIZED] | Integral cycles modulo boundaries of every state in each degree, identified additively with the zero-step ranks | [Proof](research/proofs/terminal-homology.md), [independent bases](research/reviews/three-terminal) |
| [FORMALIZED] | Full graded chain retractions on integer vectors for the eight transition rules, with both cones, sublevels and change of addresses | [Lean statements](formalization/lean/ColumnComplete.lean), [scope](research/proofs/column-certificate.md#scope), [audit of the earlier stage](research/reviews/three-cones) |
| [FORMALIZED] | Fifteen explicit tables, comparison with named generators and signed differentials, output multiplicities and sixteen matrix identities at every sublevel and index | [Scope](research/proofs/column-certificate.md), [Lean](formalization/lean/ColumnConclusion.lean), [independent reading](research/reviews/three-tables) |
| [FORMALIZED] | Local intervals and bottom fillings for the direct geometric argument, branch weights and the 27-cell start at length four | [Scope](research/proofs/column-windows.md), [independent audit](research/reviews/three-windows/report.md) |
| [FORMALIZED] | Uniform bound on the sizes needed for the quadratic matrix identities, given locality | [Lean proof](formalization/lean/MarkedGap.lean), [application and integer certificate](research/proofs/finite-columns.md) |
| [PROVED, computer-assisted] | Explicit integral contractions in the three infinite transition rows of Proposition 4.1, verified at unbounded indices | [Finite-word proof](research/proofs/uniform-columns.md), [independent replay](research/reviews/three-uniform) |
| [PROVED, internal review] | Free integral homology and a rational formula for every rank | [Integral calculation](research/proofs/graded-series.md), [transition audit](research/lemmas/transition-audit.md) |
| [PROVED, internal review] | Equivariant homotopy types for the three individual involutions, their graded integral actions, fixed sets and ordinary orbit spaces | [Manuscript](paper/symmetry), [checks](research/reviews/three-symmetry), [overlap](docs/three-row-audit/symmetry.md) |
| [PROVED, internal review] | The full homotopy type of the three-row matching complex | [Geometric realization](research/proofs/homotopy-type.md), [first review](research/reviews/first-review.md), [manuscript audit](research/reviews/manuscript-review.md) |
| [PROVED, computer-assisted] | Wedge decomposition at all $41^2$ endpoint pairs for $n\ge4$, degree maps at one varying end | [Paper, I](paper/cylinders), [audit and correction](research/reviews/endpoint-arrows.md) |
| [PROVED, computer-assisted] | Three-row cylinders have the strip's support for $n\ge10$, a geometric cone presentation, uniform rank estimates, an exact upper range and full wedges through 20 | [Paper, II–IV](output/pdf/three-row-strips-and-cylinders.pdf), [product](research/reviews/cylinder-product.md), [range](research/reviews/cylinder-range.md) |
| [PROVED, internal review] | Direct realization from four columns without any suspension. Simultaneous kernel calculations. | [Two additional reports and programs](research/reviews/three-direct) |
| [PROVED, internal review] | Fixed attachments and inclusions have the bare grid denominator for ranks and elementary divisors, and a common integral torsion annihilator in all degrees | [Two proofs and three section reviews](research/reviews/three-exterior) |
| [PROVED, internal review] | Least torsion annihilators are computable. Each nonzero statistic has reduced denominator $Q-tR$ and eventual support $n\ge10j+c$. | [Mixed coefficients, support and tests](research/reviews/three-effective) |
| [PROVED, internal review] | A uniform $\max\{16,15+\lfloor(M-1)/2\rfloor\}$ bound on the length needed to determine all six integral groups in every degree, with $M$ the exterior matching count | [Three graded presentation lemmas and a lower example for the order bound](paper/uniform.tex) |
| [PROVED, internal review] | Fixed exterior four-cycle, varying joining boards. With any fixed nonzero coefficient group $D$, retractions onto the image from the disjoint union exist precisely at length one with $3D=0$. | [Two obstructions](paper/obstructions.tex) |
| [PROVED, internal review] | Over the whole diagram of independent exterior vertices, natural retractions onto the varying image exist precisely for lengths two through ten, also on based spaces with suitable sphere choices. | [Proof and short-grid checks](research/reviews/three-effective/short/report.md), [longer lengths](research/reviews/three-effective/splitting/report.md) |
| [PROVED, internal review] | All homotopy types for joining the last column to an independent vertex set, with one torus exception at length one | [Board argument, formulas and independent checks](research/reviews/three-exterior/targets/report.md) |
| [PROVED, internal review] | Sharp natural summand for the image from the unjoined complex. Exact image table for edgeless tails. | [Two reports and checks](research/reviews/three-attachments), [prior work](docs/three-row-audit/attachments.md) |
| [PROVED, internal review] | Wedge summands after arbitrary attachments, including a 3-torsion example | [Theorem 7.1 and Corollary 7.3](output/pdf/three-row-matching-complexes.pdf), [explanation](research/proofs/continuations.md) |
| [PROVED, internal review] | Every rectangle has homotopical depth $d=\lceil(mn-4)/3\rceil$ and a vertex-decomposable $d$-skeleton. With both sides nontrivial the connectivity is $d-1$. | [Depth paper](output/pdf/depth-of-grid-matching-complexes.pdf), [block proof](research/proofs/rectangle-depth.md), [sharpness](research/proofs/detection.md) |
| [PROVED, internal review] | The same sharp depth, connectivity and skeleton results for cylinders and tori | [Fixed point proof](research/proofs/periodic-depth.md) |
| [PROVED, internal review] | Integral sphere retracts from prescribed planar path triples, bottom wedge for rectangles and cylinders | [Proof](research/proofs/planar-path-retracts.md), [diagram review](research/reviews/planar-sweep.md) |
| [PROVED, computer-assisted] | Both bottom generators of the straight four-row cylinder at $n=3q+1$ split off integrally | [Six-cycle construction](research/proofs/four-row-straight-integral.md) |
| [PROVED, computer-assisted] | Products of paths with a cross-section of order at most eleven have the same depth formula. The boundary inequality (1) also covers modified first layers. | [Layer proof](research/proofs/strip-depth.md), [verifier](experiments/verification/check_depth.cpp) |
| [PROVED, computer-assisted] | Four rows, exact homotopical depth and support, even top rank $F_{m+1}$ | [Link estimate](research/proofs/four-row-support.md), [Fibonacci basis](research/proofs/four-row-top.md), [verification](research/reviews/four-checks.md) |
| [PROVED, computer-assisted] | Four rows, all top ranks, torsion-free top two groups and bottom rank at $n=3q+1$ | [Odd lengths](research/proofs/four-row-odd.md), [bottom](research/proofs/four-row-bottom.md), [explicit spheres](research/proofs/four-row-bottom-spheres.md), [independent check](research/reviews/four-endpoints.md) |
| [PROVED] | Geometric pattern summands in four rows, also after graph attachments | [Splitting](research/proofs/four-row-splitting.md) |
| [PROVED, computer-assisted] | Four-row second highest ranks at every length, spherical splittings in this degree at both parities and torsion-freeness in the highest three degrees | [Even](research/proofs/four-row-even-second.md), [odd](research/proofs/four-row-odd-second.md), [joint polynomial check](research/reviews/four-second.md), [odd spheres](research/proofs/four-row-odd-second-spheres.md), [product test review](research/reviews/four-product.md) |
| [PROVED, computer-assisted] | Spherical splittings of every four-row top group and the whole bottom group at $n=3q+1$ | [Disc maps](research/proofs/four-row-top-spheres.md), [stable projection](research/proofs/four-row-bottom-lift.md) |
| [PROVED, computer-assisted] | Four-row wedge decomposition through length 20 | [Geometric pairs](research/proofs/four-row-geometric-pairs.md), [integral ranks](experiments/results/four-row-pair-ranks.csv), [review](research/reviews/four-geometry.md) |
| [PROVED, computer-assisted] | Four-row integral homology through 25, wedge decompositions through 23 and at 25 | [Extension and short proof](research/proofs/four-row-extended.md), [complete table](experiments/results/four-row-extended.csv) |
| [PROVED, computer-assisted] | Independent computation at 13 columns, all 43 columns of $\mathrm{Sq}^2$ vanish | [Criterion and simplicial formula](research/proofs/four-row-sq2.md), [program and positive control](experiments/verification/check_four_row_sq2.py) |
| [PROVED, computer-assisted] | A rational lower bound on simultaneous wedge factors after arbitrary four-row attachments, exponential rate about 2.285 | [Geometric returns](research/proofs/four-row-returns.md), [growth](research/proofs/four-row-growth.md) |
| [PROVED, computer-assisted] | Two asymptotic terms at every fixed distance below the four-row top, with a common summand of relative size $1-O_j(1/n)$ under joining edges | [Estimate](research/proofs/four-row-asymptotic.md), [map of inclusions](research/proofs/four-row-attachments.md), [review](research/reviews/four-asymptotic.md) |
| [PROVED, computer-assisted] | Exact four-row denominators, shortest eventual recurrence of order $5d+1$ for deficit $d\ge1$ and uniform bounds on torsion at each deficit | [Blocks](research/proofs/four-row-uniform.md), [denominator](research/proofs/four-row-denominator.md), [audit](research/reviews/four-uniform.md) |
| [PROVED, conditional implication] | Any primary cyclic summand of a four-row strip propagates to every higher deficit. Existence remains open. | [Proof](research/proofs/four-row-torsion-propagation.md) |
| [PROVED, computer-assisted] | Attaching leaves realizes the largest possible kernel for additions at a boundary. Exact top loss in four rows. | [Proof](research/proofs/four-row-boundary.md) |
| [PROVED, computer-assisted] | Every four-row open top sphere splits off across any partial permutation seam. Leading rank loss determined for each seam. | [Spheres](research/proofs/four-row-seam-top.md), [losses](research/proofs/four-row-partial-seams.md) |
| [PROVED, computer-assisted] | Ranks for all 208 nonempty seams and the first exact losses. Exponentially many order-three Moore summands and sharp growth at sixteen full seams | [Paper](paper/four), [growth](research/proofs/four-row-moore-growth.md), [independent verification](research/reviews/four-row-closures.md) |
| [PROVED, computer-assisted] | The four-row twisted closures at lengths 4 and 7 have bottom group $\mathbb Z/3$ | [Ten integral calculations in two orders](research/proofs/four-row-closures.md) |
| [PROVED, computer-assisted] | Straight and twisted four-row closures, trace formula, exact denominator at each fixed deficit and eventual freeness in the top two degrees | [Proof](research/proofs/four-row-trace.md), [review](research/reviews/four-trace.md) |
| [PROVED, computer-assisted] | Growing deficits in four rows, a square-root threshold for the explicit geometric construction, sharp first- and second-order losses for two different inclusions | [Pole and saddle](research/proofs/four-row-moving-pole.md), [seams](research/proofs/four-row-seam-loss.md), [review](research/reviews/four-moving.md) |
| [PROVED, conditional implication] | Threshold law for any exact primary factor that occurs. Unconditional uniform agreement of open field ranks for $d=o(N^{3/4})$ | [Proof](research/proofs/four-row-thresholds.md) |
| [PROVED, computer-assisted] | Open four-row bottom group free with eventual sextic rank at $n=3q$ | [188 states](research/proofs/four-row-lower.md) |
| [PROVED, computer-assisted] | All 24 permutation seams at $n=3q+1$, exact connectivity and first homotopy group in positive nonvanishing degree, Moore summands and persistence of order three | [Transfer](research/proofs/four-row-cyclic-bottom.md), [lifting](research/proofs/four-row-moore.md) |
| [PROVED, computer-assisted] | The nine-column half twist has a wedge decomposition with 27 Moore spaces of order three and two of order nine | [Integral calculation and mod-27 audit](research/proofs/four-row-nine.md) |
| [PROVED, computer-assisted] | Order three on the icosahedron, order two on a cube with alternate corners truncated, and both primes in degree-four regular planar examples | [Full homotopy types](research/proofs/planar-torsion.md), [rotations](experiments/certificates/plane-graphs.json) |
| [PROVED, internal review] | Sphere classes survive all edge additions on the same grid vertices, including the even four-row top group modulo three | [Detection theorem](research/proofs/detection.md) |
| [PROVED, internal review] | For $mn\equiv2\bmod3$, $m,n\ge4$, the image in graph cycles is the signed-area-zero hyperplane over $\mathbb F_3$ | [Configuration space proof and ladder case](research/proofs/grid-area.md) |
| [PROVED, computer-assisted] | $\widetilde H_4(M(K_{14});\mathbb Z)$ has exponent 15 and equals $(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}$ | [Integral filling](research/proofs/complete-fourteen.md), [rank checks](research/lemmas/complete-ranks.md) |
| [PROVED, internal review] | Mod-three bottom ranks without finite inputs and the 14-vertex exponent bound without the filling | [Transposition sums](research/proofs/complete-cuts.md) |
| [PROVED, computer-assisted] | Bottom homology of complete graphs at all $n\ge12$, including exact quadratic and quartic ranks | [Proof](research/proofs/complete-bottom.md), [skew-cycle relations](research/lemmas/skew-cycles.md), [source comparison](docs/complete-graphs.md) |
| [PROVED, internal review] | Full mod-three submodule structure in those groups | [Specht modules and direct proof of simplicity](research/proofs/complete-modules.md), [review](research/reviews/complete-graphs.md) |
| [PROVED, computer-assisted] | Six 3-connected cubic graphs with Moore summands of orders 3, 6, 12, 24, 27 and 36 | [Deletion words and homotopy types](research/proofs/cubic-torsion.md) |
| [PROVED, internal review] | Any finite complex up to suspension as a wedge summand for planar bipartite graphs of maximum degree three and arbitrarily large girth | [Paper](paper/universality), [independent review](research/reviews/pentagon-girth.md), [complete splitting](research/proofs/pentagon-splitting.md), [sources](docs/universality.md) |
| [PROVED, computer-assisted] | Ai–Ramos–Shi Question 8.1, $b_1=3$ and exact first torsion criterion for all capacities | [Proof](research/proofs/first-torsion.md), [two finite checks](experiments/verification/check_first_torsion.py) |
| [PROVED, internal review] | For $p=i+1$ and minimum capacity $d$, a common annihilator has double logarithm at most $600(p/d)^2$. Exact least annihilators at uniform capacity are computable on a bounded family. | [Lexicographic proof](research/proofs/annihilator-lex.md), [previous rankings argument](research/proofs/annihilator-rankings.md) |
| [PROVED, internal review] | At constant capacity $d$, planar and simple planar double logarithms have sharp orders $p/d$ and $p/d^2$ as the respective ratios grow | [Upper](research/proofs/annihilator-lex.md), [lower](research/proofs/capacity-realization.md), [checks](experiments/verification/check_capacity_lex.py) |
| [PROVED, internal review] | Explicit upper bounds on $b_i$ for all graphs and all capacities, with a sharper planar bound | [Hall reductions](research/proofs/annihilator-upper.md) |
| [PROVED, internal review] | Double exponential growth of the least planar annihilator and logarithmic size for prescribed Moore factors | [Quantitative theorem](research/proofs/logarithmic-torsion.md), [layer check](experiments/verification/check_layered.py) |
| [PROVED, computer-assisted] | Fundamental groups of all degree-bounded matching complexes, sphere and Moore decompositions up to matching number four with the five torus cases at three | [Homotopy proof](research/proofs/first-homotopy.md) |
| [PROVED, internal review] | Exact equality in the line graph connectivity bound, including arbitrary graphs and uniform hypergraphs | [Classification, integral basis and splitting](research/proofs/line-graph-equality.md), [sources](docs/line-graphs.md) |
| [REFUTED] | Both higher-uniformity directions between equality and being a whole-part link of a Ryser-extremal hypergraph | [Two counterexamples](research/proofs/ryser-links.md) |
| [PROVED, internal review] | Simultaneous Moore spaces for every group of exponential size in a single Hamiltonian cubic planar bipartite graph of each large even order. Double exponential torsion order in one degree. | [Construction](research/proofs/simultaneous.md), [cyclic 4-edge-connectivity and exact order](research/proofs/hamiltonian.md) |
| [PROVED, internal review] | Links in rectangular grids realize suspended matching complexes of planar graphs. Thickness three permits arbitrary graphs. | [Box construction](research/proofs/box-links.md) |
| [PROVED, internal review] | Barmak's two classes of homotopy types differ. Full disconnected classification and connected separation for simple matching graphs | [Proof](research/proofs/claw-free.md), using the finite fundamental group test only for the smallest connected examples |
| [PROVED, internal review] | Iterated suspensions for claw-free graphs, uniform matchings and distance packings | [Barycentric slice](research/proofs/suspension.md) |
| [PROVED, internal review] | Odd matching number $2k+1$, structural test for connectivity $k-1$. The entire criterion has a [computer-free proof](research/proofs/odd-fundamental.md). | [Manuscript](paper/connectivity), [certificate](research/proofs/odd-certificate.md), [presentation](research/proofs/odd-presentation.md) |
| [PROVED, computer-assisted] | For every graph of matching number $2k+1$, the torsion in degree $k$ has exponent dividing three | [Split injection](research/proofs/odd-structure.md), [ten-vertex calculation](research/proofs/second-ten.md) |
| [PROVED, computer-assisted] | $b_2=3$ over all graphs and capacities, no second torsion at capacity at least two | [Dependencies and proof](research/proofs/second-torsion.md), [extra verification under review](research/proofs/second-five.md) |
| [PROVED, computer-assisted] | Homotopy type up to matching number five, and all first allowed spheres and Moore spaces split off at every larger matching number | [Dimension four](research/proofs/second-homotopy.md), [geometric splitting](research/proofs/odd-splitting.md) |
| [PROVED, internal review] | Minimum maximal matching bound in all dimensions, with an equality criterion for any number of periodic directions when $3\mid N$ | [Incidence count](research/proofs/saturation.md) |
| [PROVED, computer-assisted] | Depth of all $2\times(3a+2)\times n$ boxes, including certain closures, and further three- and four-dimensional periodic products | [Two-layer transfer](research/proofs/two-layer.md), [eight](research/proofs/closed.md) and [ten](research/proofs/c5-closed.md) vertices |
| [PROVED, computer-assisted] | The 235 simple minimal graphs for second torsion. In every odd first degree at matching number at least five there are 228 minimal graphs. | [Table and proof](research/proofs/second-cores.md), [odd obstructions](research/proofs/odd-obstructions.md) |
| [PROVED, computer-assisted] | A nonnegative formula for the multiplicity of odd first-allowed torsion | [Simultaneous splittings](research/proofs/odd-rank.md) |
| [PROVED, computer-assisted] | Unique smallest simple planar graph with any torsion, also sharp orders for cubic and quartic polyhedra | [Reduction](research/proofs/planar-reduction.md), [census](research/proofs/planar-census.md) |
| [PROVED, internal review] | Prescribed suspensions and simultaneous Moore spaces in Hamiltonian $r$-regular, $r$-connected bipartite graphs of logarithmic girth | [Construction and order](research/proofs/high-girth.md), [program](experiments/scripts/high_girth.py) |
| [PROVED, computer-assisted] | Among quartic polyhedra, cyclic factors of orders 4, 5 and 7 first occur at 21 vertices | [Census and four full types](research/proofs/planar-census.md#four-homotopy-types-on-21-vertices), [verifier](experiments/verification/check_quartic21.py) |
| [PROVED, internal review] | Sharp first torsion size for simple graphs for odd $d\ge7$ and even $d\ge10$, equality classification for $d\ge3$ | [Threshold](research/proofs/capacity-threshold.md), [paper, Part II](output/pdf/torsion-bounds.pdf) |
| [PROVED, internal review] | Simultaneous stable detection of all path partitions and at least $2^k$ spheres at exact depth $5k$ for alternating closures | [Paper](paper/paths), [extension](research/proofs/alternating-rows.md) |
| [PROVED, computer-assisted] | Simultaneous wedge splitting over all subsets of closing edges in one direction | [Section 12](paper/paths/partial.tex), [ten checks](paper/paths/check_small_grids.py) |
| [PROVED, internal review] | Numerical-input-free bottom groups at $n\ge12$ and the full primary group at $n=ph-r(r-1)$ for $p=2r-1\ge5$ prime and $h\ge r+1$ | [Paper](paper/complete), [joint cuts](research/proofs/complete-nonresidue.md), [all points](research/proofs/complete-uniform.md), [review](research/reviews/complete-uniform.md) |
| [PROVED, internal review] | On $M_{t+x,t+y}$ with $x,y\ge2$, threshold and equality groups in degree $t-1$ for every odd prime $p\le x+y-1$ | [Initial case](research/proofs/chessboard-initial.md), [full range](paper/complete/chess-support.tex), [review](research/reviews/chessboard.md) |
| [PROVED, internal review] | A suspended link splits off up to homotopy at any complete-graph edge for $n+2\ge4$, and at a board square on sides at least two except for the $3\times4$ torus and its transpose | [Board](paper/complete/chess-geometric.tex), [complete graph](paper/complete/ordinary-geometric.tex) |
| [OPEN] | General exclusion of primes $p\ge x+y$ at $t\ge xy$ on boards | [Scope](paper/complete) |
| [OPEN] | Wedge of spheres with unrestricted dimensions for arbitrary rectangles | [Next steps](memory/NEXT_STEPS.md) |

Tags describe internal verification. The computer-assisted proof uses
finite integer arithmetic and a mathematical argument for arbitrary length.
No external human review, formal verification of the topology or priority
claim has been made.
