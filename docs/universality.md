# Matching complexes, graph suspensions and torsion

Source check on 31 December 2026 UTC. The
[transfer theorem](../research/proofs/universality.md) gives a wedge
summand of the ordinary matching complex of a simple planar bipartite
graph of maximum degree three. In particular the **input** complex
can be any finite complex. The suspension count depends on the input.

## Independence complexes

* Jakob Skwarski, [*Operations on a graph G that shift the homology of
  the independence complex of G*](https://www.math.kth.se/xComb/skwarski.pdf#page=25),
  Section 5.1, studies planarization. The convention here for the
  planarization result follows the next reference.
* Jonathan Ariel Barmak, [*Star clusters in independence complexes of
  graphs*](https://doi.org/10.1016/j.aim.2013.03.016), 2013. In the
  [preprint, Section 7](https://arxiv.org/pdf/1007.0418#page=19)
  Proposition 7.2 treats suspension over a subgraph. Theorem 7.3
  credits Skwarski for the planar realization, while Theorem 7.5
  gives a maximum-degree-three realization. Both are for
  independence complexes up to iterated suspension. We use the
  construction for two crossing edges, the special case of a
  complete bipartite subgraph, and plane vertex splittings.
* Türker Bıyıkoğlu and Yusuf Civan, [*Bounding Castelnuovo-Mumford
  regularity of graphs via Lozin's transformation*](https://arxiv.org/pdf/1302.3064#page=7),
  2013 preprint, Proposition 3.4. Replacing a vertex by a four-vertex
  path with the old neighbours distributed between its ends suspends
  the independence complex. This also explains the shift of matching
  complexes upon a three-vertex edge subdivision, by using line graphs.

These results do not by themselves put the final independence
complex on a line graph. The pentagon construction transfers the
independent-set conditions to such a graph with a geometric section.
The [full splitting](../research/proofs/pentagon-splitting.md) gives
the other summands by modifying the independence graph locally.

## The graph class and the degree must be specified

The [planar comparison](../research/proofs/planar-torsion.md#prior-work-and-scope)
discusses Bayer, Jelić Milutinović and Vega's conjecture and
[Xu's 2026 counterexample](https://doi.org/10.5281/zenodo.23437631).
The pentagon result supplies an existence proof for torsion in
planar matching complexes without a Smith form. The small
[polyhedral examples](../research/proofs/planar-torsion.md)
give much smaller graphs for the primes two and three.

[Karasuma's December 2026 preprint](https://doi.org/10.5281/zenodo.25632758),
Theorems B and C, studies all odd primes for complete and complete
bipartite graphs. See the [source comparison](complete-graphs.md).
Those families have special symmetry. The independent-set transfer
does not answer the corresponding questions for either family.
Multiple chessboard complexes with capacities, as studied for example
by [Limonchenko and Yu](https://arxiv.org/abs/2610.37827), also have
different input restrictions.

[Miyata and Ramos, *The graph minor theorem in topological
combinatorics*](https://doi.org/10.1016/j.aim.2023.109203),
[preprint Corollary 4.4](https://arxiv.org/pdf/2012.01679#page=23),
bound torsion in a fixed degree and for fixed capacity and graph
first Betti number. Their genus parameter counts graph cycles.
Planarity places no constant bound on this number.

[Jiangdong Ai, Eric Ramos and Yongtang Shi, *The categorical graph
minor conjecture and matching complexes*](https://arxiv.org/abs/2611.27657v2),
v2, 6 December 2026, [Theorem 1.6(ii)](https://arxiv.org/pdf/2611.27657v2#page=4),
give one annihilator $b_i$ for fixed homological degree $i$, uniformly
over all graphs and all degree capacities. See their
[Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25) about
effectivity. The dimension of the summand in the pentagon construction
grows. There is no conflict with this fixed-degree result.

## Search limitations

The review included searches of arXiv full text, the open web, the
OpenAlex works index and the references of the papers above. Queries
combined matching complexes with torsion, planar graphs, wedge
summands, Moore spaces, suspension, universality, line graphs,
claw-free graphs, Skwarski, Lozin and Steenrod operations.
Examples of the [suspension search](https://api.openalex.org/works?search=%22matching%20complex%22%20AND%20%22suspension%22%20AND%20%22planar%20graph%22)
and [the wedge search](https://api.openalex.org/works?search=%22matching%20complexes%22%20AND%20%22wedge%20summand%22)
can be rerun. They returned nine and six records respectively.
These checks did not locate the matching-complex transfer in (4)
of the proof. In particular the index may miss recent deposits or
equivalent results in other language. No claim of priority or
external mathematical review is made.

## Question 8.1 revisited

We checked the precise generality of Theorem 1.6(ii) against
[v2, pp. 3–4, 17 and 25](https://arxiv.org/pdf/2611.27657v2#page=3).
The paper points out the lower bound supplied by Bouc. Its upper
bound is existential. The [first-degree proof](../research/proofs/first-torsion.md)
and [general bound](../research/proofs/annihilator-upper.md) treat
the two requests in Question 8.1 separately. The search included
the exact title, the authors with the question number, the expressions
“first homology”, “torsion” and “annihilator”, and the 7-vertex and
13-edge cases. [Karasuma, §5](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=13)
is particularly relevant. His calculation includes the smallest
example in our characterization. We did not find a general
first-homology classification or an effective answer to Question 8.1
in these searches. This is a limited search finding.

## Size of a prescribed Moore summand

For the [quantitative result](../research/proofs/logarithmic-torsion.md)
we use [Juntao Jin, Zhun Xiao, Xuting Li and Jingtao Lei,
*Torsion in flag complexes and the size of Moore spaces*](https://arxiv.org/abs/2612.38458v1)
(23 December 2026), specifically Lemma 4.1 in their Section 4.
The two-loop binary model, its flag triangulation and the 46-vertex
layer bound are theirs. We use the intermediate layered complex to
keep the independence graph local by a succession of complete
bipartite replacements. Their main minimization problem concerns
the size of a flag complex in a fixed dimension. We seek a
suspended Moore summand in the matching complex of a small planar
graph and allow the dimension to grow. [Andrew Newman, *Small
simplicial complexes with prescribed torsion in homology*](https://arxiv.org/abs/1707.09271v2),
Section 3, describes the earlier doubling telescope idea.

## Simultaneous realization, geometry and width

The [simultaneous result](../research/proofs/simultaneous.md)
uses a six-vertex replacement on **each** edge of a wall. To compare
the claim with the literature, look for one bounded-width graph on
$O(t)$ vertices with exponentially many different cyclic orders at
one time, followed by the cyclic group of order
$\operatorname{lcm}(1,\ldots,2^t)$. Separate examples for each
prime have different quantifiers. Likewise, a link in the ordinary
matching complex of a rectangle differs from its full matching
complex and from a complex built only from perfect matchings.

A further search on 2026-12-31 combined matching complexes, line
graphs, torsion, exponent, bounded width, cubic bipartite planar
graphs, Barnette graphs, Hamilton cycles, regular graphs, girth,
grid links and suspension by vertex splitting. No result with these
simultaneous conclusions was located. The constructed graphs have
explicit Hamilton cycles. There is no assertion here about
Hamiltonicity of arbitrary cubic bipartite polyhedra.

## Suspensions and the comparison with claw-free graphs

[The iterated suspension theorem](../research/proofs/suspension.md)
uses the same contractible star cluster as Barmak's Lemma 3.2 and
the connectivity arguments in his Section 5. His
[Theorem 5.5 and Corollary 5.14](https://arxiv.org/pdf/1007.0418#page=14)
give connectivity bounds. The present slice proof identifies a
quotient with a smash product. It also distinguishes the question
of a space being a suspension from that of finding another space
in a graph class *after* suspending. [The homotopy type comparison](../research/proofs/claw-free.md)
gives the page and source for the two classes question. The search
on 31 December covered suspension, desuspension, cup products,
co-H-spaces, matching complexes and claw-free independence complexes.
It located the earlier connectivity bounds but no prior version of
the general suspension thresholds. Priority remains uncertain.

## Second homology

[Wachs and Shareshian, Theorem 1.7(i)](https://arxiv.org/pdf/math/0409054#page=5)
includes the five-by-five chessboard with second homology of order
three. The adjacent table lists the complete graph on nine vertices
with eight cyclic factors of order three. Neither example is new.
The [second-degree result](../research/proofs/second-torsion.md)
is the common upper bound, including all incomplete graphs, repeated
edges, loops and arbitrary uniform capacities. A 31 December search
of arXiv full text and web indexes combining bounded degree complexes,
matching complexes, second integral homology, torsion exponent,
matching number, Moore spaces and Ai–Ramos–Shi located no earlier
such bound. This does not settle priority.

## High girth and regularity

The [high-girth result](../research/proofs/high-girth.md) concerns
prescribed summands at a prescribed order. Its graph construction
uses elementary edge exchanges, two regular cores and path
attachments. It makes no claim to maximize girth for unrestricted
regular graphs. For comparison see Elias Badalov,
[*Girth above the 4/3 benchmark for regular graphs of every fixed
degree*](https://arxiv.org/abs/2612.47368), 29 December 2026.
The abstract states a larger logarithmic coefficient along a
sequence of orders. The homotopy calculation here uses the
subdivision specialization of [Bıyıkoğlu and Civan's Proposition
3.4](https://arxiv.org/pdf/1302.3064#page=7).
The 31 December 2026 UTC follow-up search for matching complexes,
high girth, torsion, suspended complexes, Hamiltonian regular
bipartite graphs and prescribed order included arXiv full-text
search. No previous joint result was found, with priority uncertain.

## Unrestricted annihilator growth

Rechecked the identifier, author combination, Question 8.1 and
variants of uniform torsion, annihilator, degree constraint and
graph minor on 31 December 2026 UTC. The original source is
[Ai, Ramos and Shi, v2](https://arxiv.org/pdf/2611.27657v2#page=25).
A [probabilistic choice of ranked neighbours](../research/proofs/annihilator-rankings.md)
gives a finite family simultaneously for all degree constraints.
Its conclusion needs a single choice of rankings that works after
*every* deletion of at most $p$ columns in an arbitrary incomplete
incidence graph. This is stronger than a random preference result
on a complete board for a single deletion set. The search did
not locate an earlier quantitative bound of this form.

A subsequent [deterministic argument](../research/proofs/annihilator-lex.md)
eliminates one initial segment at a time and improves the double
logarithm to $O((p/d)^2)$ with minimum capacity $d$. It also gives
an effective algorithm for the least annihilator in the original
uniform setting. A renewed search of the arXiv text index and
the web on 31 December 2026 combined the title, author combination,
Question 8.1, torsion, uniform and effective bounds, capacity
and bounded degree complexes. It returned the categorical minor
paper, work on special graph classes and generalized chessboard
complexes. No independent proof of these bounds was located.
The literature check is incomplete.

## First torsion as the capacity varies

On 31 December 2026 UTC we checked the source statements and
searched the arXiv text index and web for bounded degree complexes,
higher matching complexes, degree $n-3$, simple graphs, Alexander
duality, torsion and threshold variants. In
[Jonsson (2013)](https://doi.org/10.4153/CJM-2013-008-4)
the underlying complete graph has a loop at each vertex.
[Singh, Theorem 1.1](https://arxiv.org/abs/2006.13632)
deals with capacity $n-2$ for a complete simple graph.
[Jonsson, Theorem 3](https://arxiv.org/pdf/1203.5641#page=3)
on ordinary complete graph matching complexes supplies the
three-torsion range used in the equality criterion.
We did not locate the [minimum-order and threshold formulas](../research/proofs/capacity-threshold.md)
in these searches. This does not establish novelty.
