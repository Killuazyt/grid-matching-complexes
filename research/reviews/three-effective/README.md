# Least annihilators and simultaneous retractions

**1 January 2027.** These are internal mathematical reviews of
additions to the [39-page draft](https://github.com/Killuazyt/grid-matching-complexes/tree/a2346a15b75f05fe336897a403ddd34abddd7610/paper).
They use its labelled chain equivalences and the fixed-attachment
calculations. All readers were AI agents. They worked separately,
with one follow-up check of the new short-grid proof. None of the
reports is an external peer review.

## Computing integral map groups

The [proposal](packet/effective.tex) and the
[support corollary](../three-row-a2346a1/packet/sharp.tex) are the
original drafts, before the clarifications here. See the
[coefficient review](coefficients/report.md) and the independent
[second calculation of the connecting image](independent/effective.md).
The latter continues the [integral section review](../three-row-a2346a1/integral/report.md).
The proposed texts were supplied as supplements. References to the
earlier manuscript concern the frozen draft recovered by
[this patch](../three-row-a2346a1/packet/reviewed.diff) or its revision
at `a2346a1`. In particular that revision had already removed a remark
about cancelling factors.

**[PROVED, internal review]** Keep a fixed inclusion of attachments.
For each of the two matching complexes, their relative pair and the
kernel, image and cokernel of the map between them, take all strip
lengths and all degrees. The least integer killing torsion is
computable for each of these six groups and for all of them together.

* Let $M$ be the number of matchings of the larger exterior, including
  the joining edges and the empty matching. Integral calculations
  through length $3M+16$ suffice for the prime set. For each prime
  test the presence of factors of order at least $p^a$ in the
  $p$-primary parts of the two absolute and the relative groups through
  length $3aM+16$. Stop at the first negative test. The uniform
  annihilator theorem proves termination.
* At exponent $e$ of a prime in the resulting least common integer,
  the elementary divisor multiplicities have numerator degree at most
  $6eM+16$ in $x$ over $Q-tR$. For the cokernel $3eM+16$ suffices.
  One needs actual integral kernels. For a chain map $f:S\to T$ the
  connecting map at size $i$ is from $H_{i+1}(S/p^a)$ to $H_i(T/p^e)$.
  In the pullback calculation freeness of the chain groups makes
  division of a lifted boundary by $p^a$ unambiguous. On positive-length
  strips reduction into the target is injective on $p$-primary torsion
  by the exponent bound. The argument does not assume this for an
  arbitrary isolated terminal state.
* For a **nonzero** statistic the reduced bivariate denominator is
  exactly $Q-tR$. At sufficiently large excess $j$, positivity holds
  exactly for $n\ge10j+c$. Both the offset and the starting value of
  $j$ are computable. A zero series, for instance the kernel for an
  identity inclusion, has no such support. One return gives eventual
  constancy of each least annihilator in the length variable, allowing
  the degree to vary.

## The entire image when the added vertices are independent

**[PROVED, internal review]** Fix the length $\ell$ and allow all
finite joining boards under inclusion. One can choose sphere
representatives of the old grid and natural retractions to the
surviving coordinate wedges in the based homotopy category exactly
when $2\le\ell\le10$. This is also the range for natural retractions
of the actual integral homology images.

The [proposal](packet/split.tex) includes the obstruction and the
longer positive cases. The [topology reader](splitting/report.md)
also gives the two short positive cases for spaces. A [second
reader](short/report.md) checked these arguments, worked out the
three-column case on the original simplices and exhibited a failure
with poorly chosen loops at two columns. The proof requires these
clarifications.

* On a surviving $J_a$ or $E$ take a fixed based homotopy inverse
  of the chosen representative. An orientation reversal would fail.
* At two columns take a free basis of the fundamental group. Merely
  specifying homology classes does not suffice.
* At three columns the levels on zero or one allowed row have
  nontrivial fundamental group. The construction handles these
  levels directly. In the short relative calculation, vanishing in
  degree one refers to the **unshifted** two-bit restriction.

These statements concern the edgeless exterior diagram. The common
summand in the theorem for arbitrary exterior graphs has different
quantifiers.

## Checks

~~~sh
make check-three-effective-review
~~~

The three Python programs require only the standard library and passed
on 3.9.6 and 3.12.14. The programs check finite data independently of
the general proofs.

* [Mixed coefficients](coefficients/check.py) compares direct integral
  calculations with 2,780 pullbacks for 879 maps, including nonsplit
  homology extensions and seven actual matching-complex pairs.
* [Support](coefficients/support.py) compares six series for an
  asymmetric example through length 125, including direct grid
  calculations through four. After the review we initialized the
  previous colour explicitly and added the coefficient identity
  for $K-(1-x)^{-5}$, the stronger return inequality and forward
  differences for offsets zero through six. Here $K=R/(2x^{10}Q)$.
* [Short grids](short/check_small.py) checks all 4,096 boards with
  four labelled exterior vertices at each of the first three lengths,
  then 2,988 inclusions between three-column boards with nonzero image.

We standardized Markdown delimiters, whitespace and guards against
disabled assertions. The numbered mathematical proposals are preserved.
