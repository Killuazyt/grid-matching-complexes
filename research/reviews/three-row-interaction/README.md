# A smaller simultaneous cutoff in the three-row paper

**[PROVED, internal review]** If the larger exterior has $M$ matchings
including joins and the empty matching, a sufficient length for
computing all six series in [§9](../../../paper/uniform.tex) is

$$
 N(M)=\max\{16,15+\lfloor(M-1)/2\rfloor\}.
$$

These include all integral elementary divisors of the two homology
groups, the relative group, and the kernel, image and cokernel of the
inclusion on homology. The same length works for coefficient homology
over $\mathbb Z/p^a$ for every prime and exponent, including the three
map statistics over these coefficients. At $M=100$ this changes the
sufficient length from 316 to 64. This is an upper bound. The number
of exterior matchings can itself be exponential in the number of edges.

## Subsequent improvement for simple joins

**[PROVED, internal AI review]** For the same six groups one may
also use the bound $15+\lceil8M/19\rceil$, or take the minimum
with the bounds above and below. At $M=100$ it gives 58. This
separate argument is unnecessary for Theorem 9.6.

1. [Four disjoint counts](cuts/further.md) in the first two families
   together with an incidence estimate in the third give
   $\max\{16,15+\lfloor6M/13\rfloor\}$.
2. [Periodic relations](cuts/periodic.md) replace the third count
   by conditions on a path of groups. Whole periods control the
   possible kernels and a twelve-node cycle gives shorter returns.
3. [An independent reader](periods/report.md) checked both steps.
   Counting the end fragments before rounding eliminates most of the
   boundary cost. For simple joins the only remaining possibility
   at the proposed bound is $M=26,k=11$, handled separately in §7.
4. [A second reader](last-cut/review.md) verified the classification
   of that exceptional configuration. In the final summation the
   third family enters twice, with combined multiplier
   $x^6 S(L+2xS)$ of degree twelve. Using only the indirect term
   would incorrectly lower the stated bound by one.

Run `make check-three-periodic` with Python 3.9 or later. The five
tests use the standard library. See the [extra matrix checks](cuts/further.log),
[period comparisons](cuts/periodic.log), [cut calculations](periods/checks.log),
[integral cone checks](periods/cone.log) and [small cases](last-cut/checks.log).
A parallel-join variant of the count is discussed separately in
the first report. The bound is a sufficient inspection length.

## Which argument was read

All the reports are internal AI work from 1 January 2027.
The [51-page input](https://github.com/Killuazyt/grid-matching-complexes/tree/f2c3644d5b09a23bc815b37199492f1272580816/paper)
at `f2c3644` includes the original lemma on homogeneous presentations
and the $3M+16$ bound. Earlier reviews are [here](../three-row-cutoff).

1. [Reduced lists](limits/further.md) replace selected acyclic parts
   of the terminal chains by quotients, compatible with every face
   restriction and with the two segment maps. This gives an earlier
   intermediate estimate.
2. [Independent review](refined/report.md) first checks the 51-page
   text, then challenges the reduced lists. Part III extends free
   lists through an extra degree zero and improves the cutoff to
   $\max(16,3\lfloor M/2\rfloor+13)$.
3. Our [proposed replacement](cut.tex) adds a different argument. A
   subquotient measuring interaction between the coefficients of
   $u$ and $v$ bounds the first affine degree. Counting the rows and
   columns through which these coefficients can meet gives $N(M)$.
   This file is the exact reviewed fragment. Insert it at the proof of
   Theorem 9.6 in `f2c3644`, up to the heading on orders of torsion,
   with the new bound in the theorem statement. Its SHA-256 is
   `e2981f8757fbec0c7eca33951a543c447c712db8ba7822f017fbf7f959a57ad0`.
4. [Matrix and graph audit](cuts/report.md) checked every mask, the
   mixed presentation, common-column omissions and rounding, starting
   again at the original state lists. The revision spells out the
   total-degree convention and the strict threshold on the exponent
   used to recover rational dimensions. The argument applies after
   decomposing the strip into terminal states. It does not require
   that the new quotients commute with the operation of adding a column.
5. [Independent algebraic analysis](relations/report.md) gives two
   proofs of the shifted estimate and a more precise description of
   the lengths using finite abelian groups and paths in linear
   relations. The [first algebra referee](profiles/review.md) and
   [second algebra referee](sharp/report.md) checked §§1–10 of that
   report. The grid proof is independent of the following extensions.

## A separate inverse problem

**[PROVED, internal AI review]** The [coefficient analysis](profiles)
prescribes the second differences in graded degree of all the Hilbert
lengths modulo $p^j$ at once, with the least possible exponent. For
scalar starting indices with positive maximum $S$ the least number
of degree-one columns is $S+1$. A [cyclic construction](sharp/moving.md)
reduces the number of generators in some examples. See the
[comparison with classical results](profiles/literature.md).

For [separated intervals](profiles/intervals.md) there is a complete
list of minimal four-tuples. The [second proof](sharp/report.md)
uses only finite groups for the extra lower bound. A
[drop from $S$ to $r$ followed by permanent recovery](sharp/valley.md)
requires $S+\lfloor S/(r+1)\rfloor$ generators, or $2S-r$ if one
additionally requires a single nonzero second difference of size one
at each active level. Here $1\le r<S$. These are results about
abstract modules. Realization by grid attachments remains a separate
question.

## Reproduction

~~~sh
make check-three-interaction
make check-length-profiles
make check-length-profile-review
~~~

Use Python 3.9 or later with the standard library and assertions enabled
from the repository root. The first nine programs test the intermediate
arguments and the replacement. The two direct graph checks are
[cuts/check_cut.py](cuts/check_cut.py) and
[cuts/check_lengths.py](cuts/check_lengths.py). The former constructs
matrices for 2,437 nested-attachment tests, including all $3^7$ choices
for two exterior vertices with the possible internal edge. It checks
419,091 presentations, 266,600 row partitions and 169,204 column
partitions. The latter compares 6,426 mixed or ordinary homology vectors
with direct images on the unreduced states and checks the beginnings
of 25,164 affine second differences. The
[relation program](relations/verify.py) tests all 5,422 subgroups
of $X^2$ across ten small abelian groups $X$, then tests non-diagonal
blocks, prescribed profiles and changes of coefficients.

The additional targets check [4,110 explicit presentations](profiles)
and independently check [13,106 subgroups](sharp/run.log), two scalar
constructions and 244 interval examples. For the adjacent levels the
[extra run](sharp/valley.log) covers 74 walk and 215 matrix tests.

Counts are reproducible checks on the proofs. No human review or Lean
verification of this extension is claimed.

The [third algebra review](adjacent/report.md) supplies a shorter proof
of the lower bounds after a drop. The integral shifted block gives
a stronger inequality at the eventual level. Its [integer lattice
calculation](adjacent/audit.py) uses Bézout operations and runs as
`make check-length-adjacent`. See [the recorded counts](adjacent/checks.log).
