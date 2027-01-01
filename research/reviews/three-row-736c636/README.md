# Independent review of the revised three-row paper

**31 December 2026 UTC.** Two fresh AI readers examined a frozen 22-page
candidate. Neither identified a blocking mathematical error. The
[algebra report](algebra/report.md) checks the integral transitions
and their application. The [topology report](geometry/report.md) checks
the realization, desuspension and attachments, taking the labelled
equivalences in Proposition 4.1 as input. Each checked both
counterexamples and wrote new programs. They had no earlier reports
or project code and worked separately. These are internal reviews
with the possibility of correlated mistakes. There is no human
referee decision.

The [first round](../three-row-ade4516) concerned an earlier paper.
[Priority](../../../docs/three-row-audit) is separate. SCOPE had
already given a counterexample at ten columns before our project.

The [second response](response.md) addresses these reports in the
23-page revision dated 1 January 2027.

## What the new tests add

- In [deletion.py](geometry/deletion.py) the search tries the first
  four and the last four remaining edges. An independent traversal uses
  the actual edge sets, with no target coefficients. At ten it uses
  402 distinct internal nodes and obtains $273z^{10}+2z^{11}$, in
  the grading by matching size. The two integral cycles in
  [markers.py](geometry/markers.py) force the sole possible cellular
  differential to vanish. The two attaching maps into the wedge of
  nine-spheres are then null by Hurewicz. This proof through ten
  bypasses Proposition 4.1.
- In [check_lifts.py](algebra/check_lifts.py) the maps go **from** the
  small models **to** the uncompressed column complexes. All 308
  test cases through index 100 have a contractible mapping cone
  through cancellations preserving the exact masks. The test uses
  288,721 raw cells and 69,411 output cells. It also passes 115
  repetitions with different horizontal orders.
- In [check_counts.py](algebra/check_counts.py) an edge construction
  without the state equations checks all eight restrictions in each
  of the first 22 columns. At length 22 and masks 0 and 2 there are
  residual blocks without visible units. A unimodular matrix can
  have this property. Euclidean reduction finds four further unit
  invariant factors in each restriction. The whole-space ranks and
  all freeness claims tested agree. This does not justify treating
  a general nonunit residual as zero.
- [arithmetic.py](geometry/arithmetic.py) checks the attachment
  inequalities including the strict bound needed to split the wedge.
  The [topology report](geometry/report.md) gives failure tests using
  a two-level filtration of a complex built from $\mathbb{CP}^2$ and
  the product $S^3\times S^2$. These explain why vanishing at individual
  labels and the last strict dimension inequality matter.

## Clarifications

For the residue-zero cycles the two respective lifts to the horizontal
complex are

$$
 (v_0,2)-(a_0,0),\qquad
 (v_0,5)-(a_0,4)+(L_6,1)-(r_L,0)
$$

where $d r_L=a_0-L_6$ in the second expression. Direct differentiation
gives zero. First returns have weight

$$
 (2x^2s)\frac{x^3}{t(1-x-x^3)}
 \bigl(xt(1+2xs)\bigr)(xtc)=t\frac RQ .
$$

These four factors end at the first $J_3$ or $J_6$, the first $G$
or its reflection, the first $C_0$ or its reflection, and finally
$J_7$. The Laurent monomials within a path give exactly one excess
degree at a first return.

The cone coordinate points from apex to base and comes first in the
orientation. The cone arc in the ten-column CW construction can end
in any component of the deletion. The literal inclusions at ten give
explicit summands of the types in Theorem 7.1. We do not identify these
maps with a particular choice of desuspensions.

## Versions and commands

The [published revision](https://github.com/Killuazyt/grid-matching-complexes/tree/736c636acb95ba02da07dac4b663957585100502/paper)
has four presentation differences from the referee files. They concern
the order of two citations, the wording and display of Theorem 5.1,
the page break before §7, and double hyphens in command flags. The
[difference file](candidate.diff) takes that revision back to the exact
files used for line references. The [digests](SHA256SUMS) include the
candidate PDF. From a clone with that commit, Git, patch, shasum and
Tectonic 0.17.0, rebuild in a temporary directory with

~~~sh
sh research/reviews/three-row-736c636/rebuild.sh
~~~

The coordinator reproduced all digests. For the checks alone run

~~~sh
make check-three-revision
~~~

The five programs use Python 3.9 or later with assertions enabled.
Their [combined output](verified.txt) was identical on Python 3.9.6
and 3.12.14. The two examples with no visible units can depend on
iteration order. The tests concern finite cases. Both reports also
give mathematical reasoning for unbounded parameters.
