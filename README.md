# Matching complexes of three-row grids

[中文摘要](README.zh-CN.md) · [Proof](research/proofs/euler.md) · [Status](STATUS.md) · [Literature](docs/literature_review.md)

For the open rectangular grid $P_3\square P_n$, take one vertex for each
grid edge and one simplex for each matching. Is this space always a wedge
of $(n-1)$-spheres? This is [Chauhan, Sharma and Shukla, Conjecture 4.1
(2026)](https://arxiv.org/pdf/2609.27366v1#page=22).

**[REFUTED]** At $n=17$ the reduced Euler characteristic is $-320$.
A wedge of $16$-spheres has nonnegative reduced Euler characteristic.
A [six-state calculation](research/proofs/euler.md) gives a short proof
that can be checked by hand. The answer leaves room for a wedge with
spheres in several dimensions. The [Lean 4 formalization](formalization/lean)
checks the signed face enumeration and the six-state recurrence from
the endpoint constraints.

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

**[PROOF-CANDIDATE]** We have a [uniform integral chain calculation](research/proofs/graded-series.md)
and a [geometric realization argument](research/proofs/homotopy-type.md).
Together they predict a wedge of spheres, with the number of spheres of
dimension $n+j-1$ equal to

$$
[x^n]\frac{P(x)R(x)^j}{Q_0(x)^{j+1}}.
$$

The three explicit polynomials are at the start of the chain calculation.
For example, at length 17 this gives 6,352 spheres of dimension 16 and
6,672 spheres of dimension 17. The difference is the sign obstruction above.
The rank formula agrees with every computed entry through length 150.
Its proof and the separate geometric step are under review.

## Reproduce in a few seconds

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
python3 experiments/verification/check_support.py
python3 experiments/verification/check_graded_series.py
~~~

Python 3.9+ with the standard library suffices. The first check compares two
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
