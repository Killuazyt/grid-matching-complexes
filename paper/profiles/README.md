# Hilbert functions modulo powers of a prime

[13-page PDF](../../output/pdf/hilbert-lengths.pdf) · [Main source](main.tex) ·
[Independent manuscript reading](../../research/reviews/three-row-interaction/manuscript/review.md) ·
[Prior results](../../docs/three-row-audit/profiles.md)

**[PROVED, internal review]** This inverse problem arose from §9 of
[the grid manuscript](../README.md). Let $W$ be graded over
$\mathbb Z[u,v]$, with a finite presentation in degrees zero and one
and finite abelian $p$-groups in every degree. How can the first degree
of affine behaviour of the length function change as we pass from
$W/pW$ to $W/p^2 W$ and so on?

It can follow any eventually constant sequence of nonnegative
integers. Even the full vectors of second differences can be prescribed
subject to nonnegativity, finite support and eventual constancy.
The affine parts are unspecified. These are algebraic realizations.
The proof gives no claim that a graph realizes an arbitrary sequence.

| Pages | Argument |
|---|---|
| 1–2 | [Statements, examples and related work](results.tex) |
| 3–5 | [Path counting](paths.tex) and [the discrepancy groups](control.tex) |
| 5–7 | [Realization and minimum number of linear relations](realization.tex) |
| 7–10 | [Cyclic factors](lower.tex) and [separated intervals](intervals.tex) |
| 10–12 | [Adjacent changes](drop.tex) and [optimal constructions](build.tex) |
| 12–13 | [Checks, limitations](checks.tex) and [references](references.tex) |

From the repository root run

~~~sh
make paper-profiles
make check-length-profiles check-length-profile-review
make check-length-adjacent check-profile-manuscript
~~~

Tectonic 0.17.0 compiled the manuscript. For the checks use Python
3.9 or later and no additional packages. The tests use explicit finite
subgroups, walks, modular matrices and integer lattice indices.
The final independent calculation checks 1,046 presentations and
41,167 lengths, separately from the counts in §9. See the
[original notes](../../research/reviews/three-row-interaction/profiles),
[second review](../../research/reviews/three-row-interaction/sharp/report.md),
[shorter lower bounds](../../research/reviews/three-row-interaction/adjacent/report.md)
and [final matrix check](../../research/reviews/three-row-interaction/manuscript/verify_profiles.py).
These are internal AI reviews. No external peer review or priority
claim is implied.
