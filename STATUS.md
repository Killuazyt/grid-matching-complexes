# Status · 2026-12-31 UTC

| Tag | Statement | Evidence |
|---|---|---|
| [REFUTED] | Conjecture 4.1 on one sphere dimension | [Hand calculation at length 17](research/proofs/euler.md) |
| [FORMALIZED] | Signed face sum and transfer, with the first negative normalized Euler characteristic at 17 | [Lean 4](formalization/lean) and [hand check](research/proofs/euler.md) |
| [PROVED, computer-assisted] | At length 10 the two nonzero reduced groups are $\mathbb Z^{273}$ in dimension 9 and $\mathbb Z^2$ in dimension 10 | [Labelled chains](research/lemmas/strip-chains.md) and [independent Morse check](research/lemmas/morse-check.md) |
| [PROVED, computer-assisted] | The prediction holds exactly for $1\le n\le9$. Each ten columns carry two shifted copies of the remaining strip as wedge summands. | [Propagation proof](research/proofs/propagation.md) with finite input |
| [PROVED, computer-assisted] | Over the integers or any field, all and only degrees $n-1$ through $n-1+\lfloor n/10\rfloor$ occur. At $n=10q$ the highest rank is $2^q$. | [Support](research/proofs/support.md) and [top rank](research/proofs/top-rank.md) |
| [COMPUTATIONAL] | Signed counts through 40, uncompressed integral homology through 22 and compressed integral homology through 150 | [Reproduction](experiments/README.md) |
| [PROVED, internal review] | Free integral homology and a rational formula for every rank | [Integral calculation](research/proofs/graded-series.md), [transition audit](research/lemmas/transition-audit.md) |
| [PROVED, internal review] | The full homotopy type of the three-row matching complex | [Geometric realization](research/proofs/homotopy-type.md), [first review](research/reviews/first-review.md), [manuscript audit](research/reviews/manuscript-review.md) |
| [PROVED, internal review] | Wedge summands after arbitrary attachments, including a 3-torsion example | [Theorem 7.1 and Corollary 7.2](output/pdf/three-row-matching-complexes.pdf), [explanation](research/proofs/continuations.md) |
| [PROVED, internal review] | Every rectangle has homotopical depth $d=\lceil(mn-4)/3\rceil$ and a vertex-decomposable $d$-skeleton. With both sides nontrivial the connectivity is $d-1$. | [Depth paper](output/pdf/depth-of-grid-matching-complexes.pdf), [block proof](research/proofs/rectangle-depth.md), [sharpness](research/proofs/detection.md) |
| [PROVED, internal review] | The same sharp depth, connectivity and skeleton results for cylinders and tori | [Fixed point proof](research/proofs/periodic-depth.md) |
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
| [PROVED, computer-assisted] | The four-row twisted closures at lengths 4 and 7 have bottom group $\mathbb Z/3$ | [Ten integral calculations in two orders](research/proofs/four-row-closures.md) |
| [PROVED, computer-assisted] | Straight and twisted four-row closures, trace formula, exact denominator at each fixed deficit and eventual freeness in the top two degrees | [Proof](research/proofs/four-row-trace.md), [review](research/reviews/four-trace.md) |
| [PROVED, internal review] | Sphere classes survive all edge additions on the same grid vertices, including the even four-row top group modulo three | [Detection theorem](research/proofs/detection.md) |
| [PROVED, internal review] | For $mn\equiv2\bmod3$, $m,n\ge4$, the image in graph cycles is the signed-area-zero hyperplane over $\mathbb F_3$ | [Configuration space proof and ladder case](research/proofs/grid-area.md) |
| [PROVED, computer-assisted] | $\widetilde H_4(M(K_{14});\mathbb Z)$ has exponent 15 and equals $(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}$ | [Integral filling](research/proofs/complete-fourteen.md), [rank checks](research/lemmas/complete-ranks.md) |
| [PROVED, computer-assisted] | Bottom homology of complete graphs at all $n\ge12$, including exact quadratic and quartic ranks | [Proof](research/proofs/complete-bottom.md), [skew-cycle relations](research/lemmas/skew-cycles.md), [source comparison](docs/complete-graphs.md) |
| [PROVED, internal review] | Full mod-three submodule structure in those groups | [Specht modules and direct proof of simplicity](research/proofs/complete-modules.md), [review](research/reviews/complete-graphs.md) |
| [OPEN] | Wedge of spheres with unrestricted dimensions for arbitrary rectangles | [Next steps](memory/NEXT_STEPS.md) |

Tags describe internal verification. The computer-assisted proof uses
finite integer arithmetic and a mathematical argument for arbitrary length.
No external human review, formal verification of the topology or priority
claim has been made.
