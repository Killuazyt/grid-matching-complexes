# Matching complexes of grids and complete graphs

[中文摘要](README.zh-CN.md) · [Manuscript (PDF)](output/pdf/three-row-matching-complexes.pdf) · [Short proof](research/proofs/euler.md) · [Status](STATUS.md) · [Literature](docs/literature_review.md)

For the open rectangular grid $P_3\square P_n$, take one vertex for each
grid edge and one simplex for each matching. Is this space always a wedge
of $(n-1)$-spheres? This is [Chauhan, Sharma and Shukla, Conjecture 4.1
(2026)](https://arxiv.org/pdf/2609.27366v1#page=22).

**No.** The first failure is at ten columns. In fact the
[manuscript](paper) gives the full homotopy type for every $n\ge1$.
There are spheres in exactly $1+\lfloor n/10\rfloor$ consecutive
dimensions. [Three AI referee reports](research/reviews/three-row-ade4516) check the original
draft line by line. The [revision](research/reviews/three-row-ade4516/response.md)
addresses their requests. [Two additional readers](research/reviews/three-row-736c636)
checked the revision. The [second response](research/reviews/three-row-736c636/response.md)
explains the changes in the 23-page draft. [Two further reports](research/reviews/three-row-d8f3c69)
check that draft, including two new derivations of the first ten cases.
[Three readers of the expanded manuscript](research/reviews/three-row-a2346a1)
checked the classification, attachment maps and integral proof.
[Five further readers](research/reviews/three-row-cutoff) checked the next
versions, including the independent deletion proof and the uniform bound
for all six integral groups. A [fresh reading of the 54-page paper](research/reviews/three-row-3b40443)
led to two local clarifications. These are AI reviews. There has been no
independent human peer review.

**[FORMALIZED]** [Lean now proves the integral homology formula](research/proofs/grid-homology.md)
for all lengths and all degrees from the graph definition, including
torsion-freeness and both ranks at ten. The [final theorem](formalization/lean/GridTheorem.lean)
has no hypotheses. An [independent statement review](research/reviews/three-grid)
checks a second presentation, group laws and a different integral
calculation at ten. Passing from groups to a wedge of spheres
uses the topological argument in §6 of the paper.

**The disproof was already public.** [SCOPE, 18 October 2026](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)
explicitly refutes Conjecture 4.1 at ten columns over $\mathbb F_2$.
Together with the original nine cases this settles the first failure.
An [11 October record](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85)
already contains the sign obstruction at 17. [Zixuan He, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2)
gives a split integral class at **every multiple of twelve**, with
[the very same twelve triangles on the eight-cycle](docs/three-row-audit/wrs).
The results to compare separately are the exact wedge at ten, the
homotopy classification for **every** length and the attachment theorems. See
[the earlier certificates and our replay](docs/three-row-literature.md)
and [the detailed priority audit](docs/three-row-audit), including
[two archived public events](docs/three-row-audit/public-events.md).

**Allow different dimensions and the answer is yes.**
[MathDB problem je01aed97bfe](https://mathdb.com/p/je01aed97bfe/wedge-of-spheres-conjecture-for-matching-complexes-of-3-n-gr) asks this for every
$n\ge2$. Theorem 1.1 proves it and gives the complete list of sphere
dimensions and multiplicities. The entry's progress summary dates from
September 2026. [Compare the three formulations](docs/three-row-audit/questions.md).

**What the classification answers.** [Goyal, Shukla and Singh, Question 20](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)
ask for a closed formula for the homotopy type in three rows.
The paper was [retracted](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16).
Our proof is independent of it. The sphere decomposition together
with [two explicit finite sums](research/proofs/finite-multiplicities.md)
answers that question in the sense of a finite binomial formula.
The adjacent conjecture for all rectangles is a different problem.

The [attachment reviews](research/reviews/three-attachments) distinguish
the part of the homology that comes from the original strip from the
classes created by new edges. The guaranteed part has a simultaneous
splitting and its lower bound is attained. The [comparison with earlier work](docs/three-row-audit/attachments.md)
explains which ingredients of the proof are classical. A [direct topological proof](research/reviews/three-direct)
starts at four columns and preserves all eight levels throughout.

The [new sections](research/reviews/three-exterior) give one
annihilator for integral torsion in all degrees for each fixed
attachment pair and a common rational denominator for ranks and
elementary divisors. When the new vertices are independent, the
only exception to the wedge classification is a torus with six
circles at length one. See [what was already known](docs/three-row-audit/exterior.md).

The [direct proof in §6](research/proofs/column-windows.md) now has
a Lean verification of its local degree and integral filling
conditions. A [separate reading](research/reviews/three-windows/report.md)
explains why those conditions must be used one summand at a time.

[Further review](research/reviews/three-effective) gives a terminating
algorithm for the least torsion annihilator. It also determines
exactly when the whole image, varying with the joining pattern,
admits natural retractions for independent exterior vertices.

**How far must one compute?** For a fixed attachment inclusion,
let $M$ count the matchings of the larger exterior, including
joining edges and the empty matching. [Theorem 9.6](paper/uniform.tex)
shows that lengths through **$\max\{16,15+\lfloor(M-1)/2\rfloor\}$** determine every integral
elementary divisor series for the two spaces, their relative pair
and all three map groups. The same cutoff applies to lengths
over every $\mathbb Z/p^a$. The number $M$ can itself be
exponential in the number of exterior edges.
[Section 11](paper/obstructions.tex) gives an obstruction at all
lengths for a fixed exterior four-cycle over the integers.

**Symmetries.** The [equivariant manuscript](paper/symmetry)
classifies each mirror and the half-turn separately in every length.
The actual orbit spaces are wedges of spheres and suspensions of
real projective spaces. In the column quotient at ten, for instance,
degree seven has eleven copies of $\mathbb Z/2$. See
[the checks](research/reviews/three-symmetry) and
[earlier work](docs/three-row-audit/symmetry.md).

**Detection by maximal matchings.** For $n=10j+r$, do coefficients
on maximal simplices determine a class in dimension $n+j-1$?
[The answer](paper/markers) is yes for $r=0,1,2$. For $r=3$ the
kernel has rank $(j+1)2^j$ with an explicit integral basis. At
fourteen columns, 16,238 tests on 426 dimensions have rank 374.
See the [proof and checks](research/reviews/three-markers) and
[the comparison with prior counting results](docs/three-row-audit/markers.md).

**Path and triangle attachments.** The [three-vertex paper](paper/tails)
computes all 512 labelled attachments of either tail. On the full
lattice, from eight columns on, a triangle admits a natural graded
image retraction but no diagram of spaces mapping in and realizing
the integral image. A path admits neither. The
[calculator](research/reviews/three-tails/calculator) also works
on arbitrary subfamilies.

A [further cutoff argument](research/reviews/three-row-interaction) gives the
sufficient length $15+\lceil8M/19\rceil$ for simple joins in
Theorem 9.6. At 100 exterior matchings this is 58 columns.

A [separate algebra paper](paper/profiles) treats an inverse problem
from the cutoff argument. The least affine starting index under
reduction modulo $p^j$ may follow any eventually constant sequence.
With positive maximum $S$, the optimal number of linear relations is
$S+1$.

### Reading guide

Start with the [two ten-spheres](research/proofs/ten-column-witness.md).
The proof needs only three eight-cycles and two short paths. It
comes with a [Lean check of the cochain obstruction](formalization/lean).
The [sign test at 17](research/proofs/euler.md) is another short proof.
The full classification in the first manuscript is independent of the
finite homology experiments. A separate [verification for arbitrary indices](research/proofs/uniform-columns.md)
checks the integral maps, inverses and homotopies behind the rank formula.
A [shorter verification](research/proofs/finite-columns.md) uses a small
sign table and a general size bound proved in Lean. The [kernel verification](research/proofs/column-certificate.md)
checks the actual tables, the named models and the equations on every
sublevel, for all indices. At the [last step](research/proofs/terminal-homology.md)
it identifies cycles modulo boundaries with free integer groups in every
degree. The [change of tables](research/proofs/column-iteration.md)
checks which copy receives each signed term, verifies both signs in
translated and reflected columns and proves the integral homology
formula for the terminal sum. The [coefficient proof](research/proofs/normalized-ranks.md)
checks the rank and return series from these transitions and compares
the alternating sum to the grid's signed matching count at all lengths.
The [sign distribution proof](research/proofs/sign-runs.md)
was written after that manuscript.

| Manuscript | Pages | Proof and reproduction guide |
|---|---:|---|
| [Three-row classification and attachments](output/pdf/three-row-matching-complexes.pdf) | 54 | [Source and guide](paper/README.md) |
| [Depth of rectangles, cylinders and tori](output/pdf/depth-of-grid-matching-complexes.pdf) | 10 | [Source and guide](paper/depth/README.md) |
| [Three-row strips with two boundaries and cylinders](output/pdf/three-row-strips-and-cylinders.pdf) | 77 | [Source and guide](paper/cylinders/README.md) |
| [Four-row strips with closing edges](output/pdf/four-row-closures.pdf) | 57 | [Source and guide](paper/four/README.md) |
| [Sphere retracts from planar path partitions](output/pdf/planar-path-spheres.pdf) | 21 | [Source and guide](paper/paths/README.md) |
| [Equality in the line graph connectivity bound](output/pdf/line-graph-connectivity.pdf) | 24 | [Source and guide](paper/connectivity/README.md) |
| [Common annihilators and the first degree with torsion](output/pdf/torsion-bounds.pdf) | 35 | [Source and guide](paper/torsion/README.md) |
| [Universality and smallest planar examples](output/pdf/planar-and-regular-matching-complexes.pdf) | 39 | [Source and guide](paper/universality/README.md) |
| [Odd-primary groups of complete graphs and chessboards](output/pdf/odd-primary-homology.pdf) | 52 | [Source and guide](paper/complete/README.md) |
| [Symmetries and orbit spaces of three-row grids](output/pdf/three-row-symmetries.pdf) | 15 | [Source and guide](paper/symmetry/README.md) |
| [Maximal matchings and cohomology on a three-row grid](output/pdf/marked-spheres.pdf) | 15 | [Source and guide](paper/markers/README.md) |
| [Three exterior vertices and a homological image](output/pdf/three-row-tails.pdf) | 18 | [Source and guide](paper/tails/README.md) |
| [Hilbert functions modulo powers of a prime](output/pdf/hilbert-lengths.pdf) | 13 | [Source and guide](paper/profiles/README.md) |

All documents are AI-assisted research drafts. [Status](STATUS.md) identifies
computer-assisted steps, limitations and open cases. No external human
peer review or priority claim is implied. Run `make check-papers` to
rebuild the committed drafts from a clean archive and compare their bytes.
See the [experiments](experiments/README.md) for mathematical checks.

### Related results

**Further result.** An [eight-vertex construction](research/proofs/universality.md)
puts an iterated suspension of *any* finite simplicial complex inside a
planar matching complex as a homotopy wedge summand. It gives arbitrary
finite torsion and nontrivial Steenrod squares. The proof is independent
of the strip calculations.

**Line graphs.** [Read the 24-page manuscript](output/pdf/line-graph-connectivity.pdf).
A [component criterion](research/proofs/line-graph-equality.md)
characterizes exact equality in the matching number bound for all
uniform hypergraphs. For graphs this gives a path and square
description with diagonals allowed. Both proposed higher-uniformity
implications for [whole-part links](research/proofs/ryser-links.md)
fail. For odd matching number the [rounded bound](research/proofs/odd-certificate.md)
has a separate criterion using only paths, squares and a smaller
matching. The [fundamental group step](research/proofs/odd-fundamental.md)
also has a computer-free proof. See [the four questions in Haxell, Narins and Szabó](docs/line-graphs.md).

**How large can torsion get in one graph?** At every sufficiently
large even order $N$, a [single Hamiltonian cubic planar bipartite
graph](research/proofs/simultaneous.md#5-hamiltonian-cubic-planar-graphs-at-every-large-even-order)
has, in every degree in a linear interval around $N/3$, a torsion
element of order at least $2^{2^{cN}}$ for an absolute $c>0$.
These graphs have bounded pathwidth, are 3-connected and have no
nontrivial 3-edge cuts. A [link in a fixed-width rectangular grid](research/proofs/box-links.md)
can likewise have double exponential torsion order. This leaves
the homology of the whole grid undecided in general.

**Girth and Hamiltonicity.** For every $r\ge3$ there is also a
[Hamiltonian $r$-regular, $r$-connected bipartite construction](research/proofs/high-girth.md)
at every large even order $N$. It gives girth at least
$\log_{r-1}N-O_r(1)$ and torsion elements of order at least
$2^{2^{c_r N/\log N}}$ simultaneously in an interval about $N/3$.
For any fixed girth requirement the inner exponent grows linearly
in $N$. The [constructor](experiments/scripts/high_girth.py)
also handles arbitrary simple input graphs of maximum degree $r$.

**Which spaces occur?** The two classes in [Barmak's question](research/proofs/claw-free.md)
differ. A short proof classifies the disconnected cases. A torus
wedged with a two-sphere separates the connected classes for simple
matching complexes. Every claw-free independence complex with
independence number at least four is a [suspension](research/proofs/suspension.md).
For matching complexes the number of guaranteed suspensions grows
at least logarithmically with the matching number and at least
linearly at bounded degree.

## A short counterexample

**[REFUTED]** At $n=17$ the reduced Euler characteristic is $-320$.
A wedge of $16$-spheres has nonnegative reduced Euler characteristic.
A [six-state calculation](research/proofs/euler.md) gives a short proof
that can be checked by hand. The answer leaves room for a wedge with
spheres in several dimensions. The [Lean 4 formalization](formalization/lean)
checks the signed face enumeration and the six-state recurrence from
the endpoint constraints.

**How often does this certificate work?** The [normalized Euler
characteristic](research/proofs/sign-runs.md) never vanishes. Each
sign occurs with density one half, even within each fixed arithmetic
progression. From length 17 onward every run of a single sign lasts
20 or 21 terms. The negative sign therefore certifies a counterexample
in every window of 22 lengths. This extension uses an integer lifting
argument and bounds on six complex roots. Its scope goes beyond the Lean file.

## The exact threshold is 10

**[PROVED, computer-assisted]** The prediction holds for $1\le n\le9$
and fails at every length $n\ge10$. At the first failure,

$$
M_{10}\simeq\bigvee_{273} S^9\vee\bigvee_2 S^{10}.
$$

The two higher spheres persist. For $m\ge1$, two copies of
$\Sigma^{11}M_m$ split off $M_{10+m}$ as a wedge summand. Thus at least
$1+\lfloor n/10\rfloor$ distinct dimensions carry nonzero reduced homology.
See the [proof for all lengths](research/proofs/propagation.md) and the
[finite calculation](research/lemmas/strip-chains.md). The first obstruction
is invisible to the sign test since $273-2=271$ is positive.

## Exactly which degrees occur?

**[PROVED, computer-assisted]** Over the integers and over every field,
the reduced homology is nonzero in precisely the degrees

$$
n-1,\ n,\ \ldots,\ n-1+\lfloor n/10\rfloor.
$$

At $n=10q$ the highest group is free of rank $2^q$. A
[six-family induction](research/proofs/support.md) bounds the degrees and
a [seven-column cut](research/proofs/top-rank.md) controls the highest
rank. Both arguments give inequalities without assuming that all the
attaching maps vanish.

## A formula for the entire homotopy type

**[PROVED, internal review]** The [uniform integral calculation](research/proofs/graded-series.md)
gives free homology in all lengths. The rank in dimension $n+j-1$ is

$$
[x^n]\frac{P(x)R(x)^j}{Q_0(x)^{j+1}}.
$$

The three explicit polynomials are at the start of the chain calculation.
For example, at length 17 this gives ranks 6,352 and 6,672 in dimensions
16 and 17. Their difference is the sign obstruction above.
The formula agrees with the 150-column table. The [transition audit](research/lemmas/transition-audit.md)
also checks the actual chain maps.

**[PROVED, internal review]** The [geometric realization argument](research/proofs/homotopy-type.md)
gives a wedge of spheres with exactly these multiplicities. See the
[internal review](research/reviews/first-review.md) for the extra hypotheses
needed to pass from cellular chains to a homotopy equivalence.

## Two ends and a cylinder

[Read the companion paper](output/pdf/three-row-strips-and-cylinders.pdf) · [Source and checks](paper/cylinders)

**[PROVED, computer-assisted]** For $n\ge4$, all $41^2$ pairs of
endpoint conditions give wedges. These conditions include keeping
any subset of an end column and allowing a downward closed family
of sets of pendant edges. With one end fixed, all inclusions at the
other end are simultaneously represented by degree matrices.

For the cylinder $P_3\square C_n$ with $n\ge10$, integral homology
and homology over every field have exactly the same support as the
open strip. A family of sphere summands accounts for all but an
exponentially small proportion of the total Betti number. The full
wedge result holds for $3\le n\le20$. At circumference 20 the ranks
are 2,237, 223,310 and 48 in dimensions 19, 20 and 21. The full
homotopy classification for unbounded circumference is open.

## Attaching another graph

**[PROVED, internal review]** Attach any finite simple graph $H$ by
any set of edges to the last column of the ten-column grid. Two
copies of $\Sigma^{11}\mathcal M(H)$ still split off. For edgeless
$H$ each copy means $S^{10}$. In particular,
for $H=K_7$, reduced integral homology in degree 12 contains
$(\mathbb Z/3)^2$ as a direct summand for every choice of edges.
The [general theorem](research/proofs/continuations.md) counts the
guaranteed summands for every prefix length at least ten.

## Every rectangle

[Read the depth paper](output/pdf/depth-of-grid-matching-complexes.pdf) · [Source and diagrams](paper/depth)

**[PROVED, internal review]** For $m,n\ge1$ the [homotopical depth](research/proofs/rectangle-depth.md)
of the ordinary matching complex of $P_m\square P_n$ equals

$$
d=\left\lceil\frac{mn-4}{3}\right\rceil .
$$

In fact the $d$-skeleton is vertex-decomposable. If $m,n\ge2$, the
connectivity is $d-1$ and the first nonzero reduced integral homology
is in degree $d$. A decision tree using $3\times3$ blocks proves the
lower bound without computation. This settles the rectangular case of
[Jonsson's 2005 Conjecture 2.6](docs/rectangular-literature.md).
The full conjecture also includes products of more than two paths.

The same formula holds for [cylinders and tori](research/proofs/periodic-depth.md).
An [integral retraction](research/proofs/planar-path-retracts.md#9-a-common-bottom-wedge-summand-for-rectangles-and-cylinders)
gives an actual bottom sphere wedge summand for every rectangle
with both sides nontrivial and for either cylindrical closure.
The [21-page planar proof](paper/paths) gives two such summands
outside orders four and eight, with a common splitting over all
partial straight closings in one direction. [Alternating rows](research/proofs/alternating-rows.md)
can introduce exponentially many additional lower spheres.

A monotone choice of directions handles cyclic dependencies in the
block partition. Either or both paths may be replaced by cycles.

**[PROVED, computer-assisted]** For boxes in any number of dimensions
the same depth formula holds if the product of all but one side length
is at most eleven. The [layer argument](research/proofs/strip-depth.md)
includes $2\times4\times n$, $2\times5\times n$ and
$2\times2\times2\times n$ for all $n$. It also bounds all links
with deletions and leaves on the first layer. Run `make check-depth`
with a C++17 compiler to check the weights. A [two-layer transfer](research/proofs/two-layer.md)
covers all boxes $2\times(3a+2)\times n$, with no bound on either
long side. This includes straight and half-twisted closures in the
$n$ direction. Additional [eight-vertex](research/proofs/closed.md)
and [pentagonal prism](research/proofs/c5-closed.md) layers also
allow periodic boundaries.

**[PROVED, internal review]** Every maximal matching in a product
of paths and cycles on $N$ vertices with at least two nontrivial
factors has [at least $\lceil N/3\rceil$ edges](research/proofs/saturation.md).
When $3\mid N$, equality is possible precisely when all cycles
are even or some cycle length is divisible by three. This bounds the
smallest facet in all dimensions. The full link bound in arbitrary
dimension remains open.

## Common annihilators in homology

[35-page manuscript on torsion bounds](output/pdf/torsion-bounds.pdf) · [Source and verification](paper/torsion)

[Ai, Ramos and Shi, Question 8.1 (December 2026)](https://arxiv.org/pdf/2611.27657v2#page=25)
ask for the least integer $b_1$ killing all first-homology torsion in
$M_d(G)$, and an explicit upper bound in every degree. Here $d$ is
the allowed degree of a vertex in an edge set. All $d\ge1$, loops
and parallel edges are included.

**[PROVED, computer-assisted]** The [exact answer](research/proofs/first-torsion.md)
is $b_1=3$. Torsion is a single $\mathbb Z/3$ or zero. It requires
$d=1$ and, after simplification, a graph on exactly seven nonisolated
vertices containing $K_{3,3}$ with the seventh vertex joined to two
vertices on each side. These conditions are sufficient too. Run
`make check-first` to verify the small cases in two ways.

The [fundamental group classification](research/proofs/first-homotopy.md)
gives more. Besides free groups, the only possibilities are
$\mathbb Z/3 * F_r$ and $\mathbb Z^2 * F_r$ with $F_r$ free.
The exceptional simple graphs are precisely 40 Moore cases and
five torus cases on seven vertices. A separate computation works
with the attaching words of the triangles.

**[PROVED, computer-assisted]** The [next answer](research/proofs/second-torsion.md)
is $b_2=3$ as well. All second homology groups for $d\ge2$
are free. For ordinary matchings, second torsion requires matching
number four or five. At matching number five there is a
[full wedge description](research/proofs/second-homotopy.md).
At every matching number $2k+1\ge5$ the entire first possible
homology [splits off geometrically](research/proofs/odd-splitting.md)
as $k$-spheres and Moore spaces of order three.

There are exactly [235 minimal simple graphs](research/proofs/second-cores.md)
with second torsion, and one more if parallel edges are allowed.
Each contains a subdivision of $K_{3,3}$ on at most ten vertices.
In particular every planar graph has torsion-free first and second
homology for every capacity. At each fixed matching number
$2k+1\ge5$, there is a related [list of 228 minimal graphs](research/proofs/odd-obstructions.md)
for torsion in degree $k$. Its [multiplicity](research/proofs/odd-rank.md)
is a sum of nonnegative terms computed from smaller matchings,
squares and graphs on seven or ten vertices.

**[PROVED, internal review]** For $p=i+1$ the
[explicit general bound](research/proofs/annihilator-upper.md)
is $b_i\le 2^{2^{200p^3}}$. For planar graphs $2^{2^{1400p}}$ suffices
as an upper bound on the least integer. The proof specifies actual
annihilators by finite products. It uses no computer calculation.
[Eliminating one face at a time](research/proofs/annihilator-lex.md)
improves the general bound to
$$
 \log_2\log_2\max(2,b_i)\le600p^2 .
$$
In fact for all vertex capacities at least $d$ the bound is
$600(p/d)^2$. A second finite test computes the **least** annihilator
itself using actual graphs of bounded order. For constant capacity
$d$ the [planar orders of growth](research/proofs/capacity-realization.md)
for this double logarithm are $\Theta(p/d)$ for multigraphs and
$\Theta(p/d^2)$ for simple graphs as the respective ratios grow.
Use `make check-capacity` for supplemental tests.

**[PROVED, internal review]** In the opposite direction, how
early can torsion occur? For simple graphs at constant capacity
$d\ge3$ it requires $p\ge\lfloor d(d+2)/2\rfloor$ and at least
$d+3$ vertices. [Both bounds are sharp](research/proofs/capacity-threshold.md)
simultaneously for odd $d\ge7$ and even $d\ge10$. The proof
classifies the graphs giving torsion at this size. For odd
$d\ge15$ and even $d\ge18$, every larger size also occurs.

**[PROVED, internal review]** For the least planar annihilator,
$\log\log b_i^{\rm pl}=\Theta(i)$. For every finite nontrivial abelian
group $A$, a [graph of order $O(\log |A|)$](research/proofs/logarithmic-torsion.md)
suffices to realize a Moore space for $A$ as a wedge summand.
Even the lower bound on the annihilator holds on subcubic planar
bipartite graphs of bounded pathwidth with ordinary matchings.

## From a pentagon to arbitrary finite complexes

[39-page paper on planar and regular graphs](output/pdf/planar-and-regular-matching-complexes.pdf) · [Source and scope](paper/universality) · [Internal review](research/reviews/pentagon-girth.md)

**[PROVED, internal review]** For every nonempty finite simplicial
complex $K$ there is a planar bipartite graph $G$ of maximum degree at
most three with $M(G)\simeq \Sigma^s |K|\vee W$. Its girth can be
arbitrarily large. Neither the number of suspensions nor the other
summand is fixed.

The key is a pentagon with two exterior triangles and a leaf.
For an independence graph $H$ on $n$ vertices of degree at most
three and with $m$ edges, replace each vertex by a copy and connect
assigned ports by three-edge paths. The [transfer theorem](research/proofs/universality.md)
splits off $\Sigma^{2n+m}I(H)$. The [full formula](research/proofs/pentagon-splitting.md)
expresses the whole homotopy type using $3^n$ independence graphs.
See [prior work](docs/universality.md) and run `make check-pentagon`
for small checks. The proof does not rely on the computations.

## Torsion in planar graphs

**[PROVED, computer-assisted]** The ordinary matching complex of
the icosahedron is a wedge of 64 three-spheres and a Moore space
$S^3\cup_3 e^4$. Cutting off four alternate corners of a cube gives
a cubic planar graph with $\mathbb Z/2$ in degree four alongside
three free generators. The [full homotopy types](research/proofs/planar-torsion.md)
also include two 4-connected, 4-regular planar graphs, one with
two-torsion and one with three-torsion. Run `make check-planar`
for two different algorithms.

The [census](research/proofs/planar-census.md) proves minimality.
On at most twelve vertices the **only** simple planar graph with
any torsion is the icosahedron. The minimal orders in the
3-connected cubic and quartic planar classes are 16 and 18.
At order 21 exactly 96 of 171,159 quartic polyhedra give torsion.
The [four examples with cyclic torsion of orders four, five and seven](research/proofs/planar-census.md#four-homotopy-types-on-21-vertices)
have full homotopy types and independent checks on all faces.
Run `make check-quartic`.

## Cubic examples

A [three-letter deletion word](research/proofs/cubic-torsion.md)
on a four-row strip gives a 16-vertex 3-connected cubic bipartite
graph with $M(G)\simeq S^4\cup_3 e^5$. Another such graph, on 48
vertices, has $\mathbb Z/27$ as a direct summand in degree 15.
The table gives six full homotopy types. Run `make check-cubic`.

## Four rows

[Proofs, dependencies and verification commands](research/proofs/four-row-guide.md)

**[PROVED, computer-assisted]** For $P_4\square P_n$ the nonzero
reduced homology degrees over the integers and every field are exactly

$$
\left\lceil(4n-4)/3\right\rceil,\ldots,\left\lfloor3n/2\right\rfloor-1 .
$$

The [strip calculation](research/proofs/four-row-support.md) gives a
second depth proof in this width.
For $n=2m$, the [top rank](research/proofs/four-row-top.md) is
$F_{m+1}$, where $F_1=F_2=1$. These classes give actual
[sphere summands](research/proofs/four-row-splitting.md).

At $n=2m+1$, the [rank in dimension $3m$](research/proofs/four-row-odd.md) is

$$
[z^m]\frac{1+7z+21z^2+64z^3+60z^4+11z^5-2z^6}{(1-z^2)(1-z-z^2)^2}.
$$

At $n=3q+1$ with $q\ge2$, the [bottom group](research/proofs/four-row-bottom.md)
is free of rank $2q^2+2q+3$. A [block construction](research/proofs/four-row-bottom-spheres.md)
splits off all but two of these spheres explicitly.
Two [independent transfers](research/reviews/four-endpoints.md) agree on
both formulas. A [stable projection](research/proofs/four-row-bottom-lift.md)
accounts for the last two as well. At every length the
[whole top group](research/proofs/four-row-top-spheres.md) splits off as spheres.

For $n=3q$ the [bottom group](research/proofs/four-row-lower.md)
is free of rank $9,82,376,1123,\ldots$ at $q=1,2,3,4,\ldots$.
From $q=5$ on the rank is a polynomial of degree six.

The [even](research/proofs/four-row-even-second.md) and
[odd](research/proofs/four-row-odd-second.md) series one degree below
the top give the next rank at every length. The highest three
integral groups are torsion-free. The second highest group splits
off as spheres for both parities. The [odd case](research/proofs/four-row-odd-second-spheres.md)
uses a [cellular product test](research/lemmas/product-obstructions.md)
for fourteen remaining pairs.

**[PROVED, computer-assisted]** We have
[wedge decompositions through twenty-three columns and at twenty-five](research/proofs/four-row-extended.md).
At twenty-four the [integral table](experiments/results/four-row-extended.csv)
gives five free groups. The argument still needs sphere representatives
in dimension 33.
For example, the [ranks at twenty](experiments/results/four-row-pair-ranks.csv)
are 257,916, 25,485,879, 1,212,899 and 89 in dimensions 26 to 29.
The [geometric argument](research/reviews/four-geometry.md)
checks how to attach the cells. The ranks alone leave that question
open. A separate [Steenrod square computation](research/proofs/four-row-sq2.md)
gives another proof at thirteen columns. A wedge theorem for all
four-row lengths remains open here.

### Recurrences near the top

**[PROVED, computer-assisted]** Set $d=3n-2k$ for homology in
dimension $k-1$. For fixed $d\ge1$, take $n=2m+(d\bmod 2)$. The
[reduced denominator](research/proofs/four-row-denominator.md) of the
rank series in $m$ over any field is exactly
$$
 (1-z-z^2)^{d+1}(1-z)^{2d-1}(1+z)^d .
$$
Thus the shortest eventual linear recurrence over the rationals has
order $5d+1$. At each fixed $d$ there is a [common annihilator](research/proofs/four-row-uniform.md)
for integral torsion over all lengths. If a given primary cyclic
summand ever occurs, [it must recur](research/proofs/four-row-torsion-propagation.md)
in every larger deficit at all sufficiently long lengths of the
appropriate parity. Existence of any such summand remains open.

### Attaching a graph to the four-row strip

**[PROVED, computer-assisted]** Join the last column to any disjoint
graph $H$ by arbitrary edges. The [return theorem](research/proofs/four-row-returns.md)
gives a family of simultaneous wedge summands. For example, ten
columns guarantee eight copies of $\Sigma^{15} M(H)$ and 339
copies of $\Sigma^{14} M(H)$. The [number of guaranteed factors](research/proofs/four-row-growth.md)
grows exponentially, with factor about 2.285 per column. If $H$
has no edges, each indicated $k$-fold suspension is $S^{k-1}$.

**[PROVED, computer-assisted]** At every fixed distance $j$ below
the top, [two asymptotic terms](research/proofs/four-row-asymptotic.md)
of the rank hold uniformly over all fields. For $n=2m+\epsilon$,
$\epsilon=0,1$, it grows as a constant times
$m^{2j+\epsilon}\varphi^m$, where $\varphi$ is the golden ratio.
The guaranteed spheres account for a proportion tending to one.
In the disjoint union with $H$, [adding joining edges](research/proofs/four-row-attachments.md)
kills at most an $O_j(1/n)$ fraction of the homology $j$ degrees
below the top of the disjoint union, even when $H$ varies with $n$.

**[PROVED, computer-assisted]** To test the worst loss, give each
vertex of the last column a fresh leaf. The [exact answer](research/proofs/four-row-boundary.md)
in the top degree agrees with the guaranteed count for all $n$.
The first five odd-length losses are $1,9,35,99,186$.

### Which spheres persist across the seam?

[57-page manuscript](output/pdf/four-row-closures.pdf) · [Source and guide](paper/four) · [Independent checks](research/reviews/four-row-closures.md)

**[PROVED, computer-assisted]** For $n\ge3$ every top-dimensional
homology generator of the open four-row strip
[splits off as a sphere](research/proofs/four-row-seam-top.md)
after adding **any matching** between the end columns. One choice of
incoming spheres works for all seam permutations. The closed graph
can also have higher homology.

At deficit $2\le d=o(N)$ there is a [formula for the fraction lost](research/proofs/four-row-partial-seams.md)
for every such matching. Only 2413 and 3142 kill a further leading
term beyond the classes killed by all proper subsets of their edges.
The closed ranks for all 208 nonempty seams have their own
formula. For example, at even length $2m$ the two exceptional
permutations have eventual top rank $2F_{m+2}+2$, compared with
$F_{m+1}$ before closure. For straight and reversed seams the
loss at fixed $d\ge2$ has shortest eventual recurrence of order
$6d-8$. Run `make check-four-seams check-four-seams-review`.

### Torsion after closing the strip

**[PROVED, computer-assisted]** At sixteen permutations there
are exponentially many actual Moore summands of order three.
At each fixed deficit $d\ge3$ the number constructed and the
entire multiplicity of the elementary divisor $3$ both have order
$m^{d-3}\varphi^m$, for $n=2m+(d\bmod2)$ and
$\varphi=(1+\sqrt5)/2$. See
[the list, counts and range of uniformity](research/proofs/four-row-moore-growth.md).
The ordinary open strip remains a separate question.

**[PROVED, computer-assisted]** For $n=3q+1$ with $q\ge1$, add the
four edges $(i,n)(5-i,1)$. Then $\pi_{4q}=\widetilde H_{4q}=\mathbb Z/3$
is the [first nonzero group](research/proofs/four-row-cyclic-bottom.md).
The straight closure gives $\mathbb Z^2$, with [both spheres splitting off](research/proofs/four-row-straight-integral.md). The theorem covers
all 24 permutations. In every case with torsion the [Moore space](research/proofs/four-row-moore.md)
$S^{4q}\cup_{3}e^{4q+1}$ splits off as a wedge summand. Its order-three
class survives arbitrary further edges on these vertices. Run `make check-four-lower`.

**[PROVED, computer-assisted]** At nine columns with row reversal the
[homotopy type](research/proofs/four-row-nine.md) is
$$
 \bigvee^{3}S^{11}\vee\bigvee^{3764}S^{12}
 \vee\bigvee^{27}M(3,11)\vee\bigvee^2M(9,11),
$$
where $M(a,d)=S^d\cup_a e^{d+1}$. Two integral calculations
and one over $\mathbb Z/27$ detect both order-nine summands.

**[PROVED, computer-assisted]** For either seam, straight or twisted,
the [trace formula](research/proofs/four-row-trace.md) gives the exact
denominator $(1-z-z^2)^{d+1}(1-z^2)^{2d+1}$ at fixed deficit $d\ge1$.
The shortest eventual recurrence has order $6d+4$. At sufficiently
long lengths the two highest groups are torsion-free.

### As the distance from the top grows

**[PROVED, computer-assisted]** Let $N=(n-d)/2$. At
$d/\sqrt N\to\tau$ the [explicit spheres](research/proofs/four-row-moving-pole.md)
account for a fraction tending to $e^{-\Delta\tau^2}$ of the open-strip
rank, with $\Delta\approx0.85333$. For $d=o(N)$, the [actual losses](research/proofs/four-row-seam-loss.md)
under arbitrary additions at one end are at worst of order $d/N$.
For the four edges closing either seam and $2\le d=o(N)$ the
fraction killed is asymptotic to
$$
 (12-\sqrt5)\frac{d(d-1)}{(20+11\sqrt5)^2N^2}.
$$
At $d=o(N^{3/4})$ the [field ranks](research/proofs/four-row-thresholds.md)
are asymptotically equal, uniformly over the characteristic.

## How much survives adding edges?

**[PROVED, internal review]** In any product of paths on $N$ vertices with
at least two nontrivial factors, an integral sphere class in dimension
$\lceil(N-4)/3\rceil$ stays nonzero even in the complete graph. The
[same proof](research/proofs/detection.md) shows that the whole top group
of an even four-row strip injects after reduction modulo three.

When $mn\equiv2\pmod3$ a [map to ordinary graph cycles](research/proofs/grid-area.md)
detects exactly the cycles with signed area zero modulo three on an
$m\times n$ grid with $m,n\ge4$. The proof uses the winding number of
two moving points and five explicit covers. This gives an image of
dimension $(m-1)(n-1)-1$. There may be other homology classes in the kernel.

## Complete graphs

**[PROVED, internal review]** For $n\ge12$ the
[bottom homology](research/proofs/complete-bottom.md) of $M(K_n)$
in dimension $\lceil(n-4)/3\rceil$ has mod-three dimension

$$
\begin{cases}
\binom{n-1}{2}+1 & n\equiv0\pmod3,\\
1 & n\equiv1\pmod3,\\
3\binom n4-(n-3)\binom n2+2\binom{n-1}2-1 & n\equiv2\pmod3 .
\end{cases}
$$

For $n\equiv2$, the [mod-three representation](research/proofs/complete-modules.md)
is the sign twist of $S^{(n-2,1,1)}\oplus S^{(n-4,2,1,1)}$, a sum
of simple Specht modules. For $n\equiv0$ the module is indecomposable
with exactly five submodules. The [literature comparison](docs/complete-graphs.md)
explains the substantial overlap with Karasuma's December 2026
preprints and the role of the two finite cases in the first proof.
A [second proof](research/proofs/complete-cuts.md) uses sums of
transpositions and requires no numerical rank inputs for these
mod-three formulas.

### The exceptional integral group

**[PROVED, computer-assisted]** The [integral calculation](research/proofs/complete-fourteen.md)
gives

$$
\widetilde H_4(M(K_{14});\mathbb Z)
\cong(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}.
$$

[Jonsson](https://arxiv.org/pdf/1203.5658v2#page=5) obtained the two
prime ranks. [Karasuma](https://doi.org/10.5281/zenodo.25632758)
identified the 5-primary part. An explicit chain bounding 15 times an integral orbit
generator and a [direct proof](research/proofs/complete-cuts.md#4-the-exponent-at-fourteen)
using the five-point identity both give the exponent bound. Check the
[certificate](experiments/results/k14-filling.csv) directly with
`python3 experiments/verification/check_k14_filling.py`. The proof
needs no assumption about which other primes might occur.

The [52-page manuscript](paper/complete) gives the full bottom
calculation without numerical rank inputs. It also determines the
whole primary group on Karasuma's boundary for every odd prime
$p=2r-1\ge5$ and $h\ge r+1$ unused points. For instance
$\widetilde H_8(M(K_{23});\mathbb Z)[7^\infty]\cong(\mathbb Z/7)^{3456026}$.
For every $n\ge2$ there is a homotopy equivalence
$M(K_{n+2})\simeq M(K_{n+2}-e)\vee\Sigma M(K_n)$ for a chosen edge $e$.

## Chessboard complexes

**[PROVED, internal review]** For a board with $t+x$ rows and
$t+y$ columns, use size $t$ of a matching and degree $t-1$.
Let $x,y\ge2$. For every odd prime $p\le x+y-1$, the integral
homology in this degree has $p$-torsion exactly when

$$
 t\ \ge\ \min_{\substack{a+b=p-1\\a,b\ge1}}(bx+ay-ab).
$$

At equality each minimizing pair gives one absolutely simple
summand of an elementary abelian group. In the range $t<xy$ the
group is finite and this test gives **all** its odd prime divisors.
See [the result and example ranks](paper/complete), [the proof of
persistence](paper/complete/chess-support.tex), [the review](research/reviews/chessboard.md)
and [the comparison with Karasuma's question (6)](docs/complete-graphs.md).
For larger primes in the range $t\ge xy$ we have no general exclusion.

## Reproduce the results

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
python3 experiments/verification/check_support.py
python3 experiments/verification/check_graded_series.py
~~~

Python 3.9+ with the standard library suffices. For the complete
short suite, including the torsion and return checks, run `make check`.
To rebuild the manuscript, use `make paper` with [Tectonic](paper).

The first check compares two
enumerations, one by column transitions and one by vertex deletion, against
[the saved tables](experiments/results). The latter method counts
16,841,658,983,944 matchings, including the empty one, by size for $n=17$.

The other checks use labelled chains, a Morse matching and edge attachments.
Larger computations give the [integral ranks through 150](experiments/results/component-ranks.csv).
See [reproducibility notes](experiments/README.md).

## Research record

* [Problem](docs/problem.md), [definitions](docs/definitions.md) and [known results](docs/known_results.md)
* [Strategy](docs/research_strategy.md) and [roadmap](ROADMAP.md)
* [Journal](journal/daily) and [restart notes](memory/PROJECT_CONTEXT.md)

This is an AI-assisted, public research notebook. The proofs and code are
open for scrutiny. No independent human peer review or priority claim is
implied. Source papers are linked and remain with their respective authors.
