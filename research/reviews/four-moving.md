# Internal audit of the four-row moving pole and seam loss

This review covers the [moving pole theorem](../proofs/four-row-moving-pole.md)
and [seam loss](../proofs/four-row-seam-loss.md), including the trace
theorem, six-end denominator, return count and top boundary calculation.
The checks found no remaining gap in the analytic arguments or the
two-boundary convolution.

## Moving pole and comparison

* At each fixed coefficient of the auxiliary variable the inverse has
  finite Laurent support growing at most linearly with the coefficient
  index. Subtraction of the three periodic blocks preserves this estimate.
  Direct upper bounds by chain ranks give a uniform exponential bound for
  the complementary matrices. Around their Laurent inverse at zero the
  geometric expansion gives the same bound for the inverses on every
  fixed compact annulus. A single choice of the small auxiliary radius
  therefore works for all fields and threshold counts.
* The three displayed constant blocks show that the only small-annulus
  determinant zeros are the simple zeros above the positive Fibonacci
  root. The other root has modulus greater than one. The principal
  cofactor for the ordinary end is nonzero at each small zero. With the
  endpoint grading the determinant and principal cofactor descend
  separately to the new variables. This justifies implicit differentiation
  at fixed new auxiliary variable even though the substitution uses
  square roots.
* In the trace argument one may choose the exterior gap larger than
  every inverse exponent through the desired degree. Replacing the
  derivative coefficient by the counting factor for two exterior lengths
  subtracts a constant times a positive-length coefficient of the identity.
  After substitution of the central block formula, the two singly truncated
  products each vanish by that same identity. The doubly truncated product
  is too short. This proves the logarithmic derivative identity through
  an affine cutoff and suffices throughout the stated slope range.
* On the descended positive block the derivative at fixed original
  auxiliary variable is $2z\partial_z+v\partial_v$. Its application to
  $-\log(p(v)-z)$ has pole amplitude $2-vp'(v)/p(v)$ and regular part
  $-2$. The negative block has no pole on the chosen annulus. Both closures
  have the same leading amplitude. No choice of a complex logarithm on
  the whole annulus is necessary.
* Expanding the reciprocal in the new variables introduces one factor
  $z^{-1}$ at deficit two. The expressions for the two quadratic
  displacements follow by substituting the exponential parameterization
  of the root. The sign of the difference of the two displacements is
  positive.
* The power-series real-part estimate uses the weighted sum of squares
  of the indices. Uniform analytic bounds on a fixed disc give an
  $O(s^2)$ bound on that tail. On the integration circle the amplitude
  divided by its value at the positive saddle is $1+O(|t|)$ even with a
  fixed zero of order $h$. Interpolation between the two exponents is
  justified by their simultaneous real negative quadratic bounds.
  Its integrated error is $O(1/d)$ before division by the main Gaussian
  integral. The outer contour error is exponentially smaller uniformly
  for growing $d$ of sufficiently small slope. Bounded $d$ instead yields
  the falling factorial in the ratio. Interpolation of the saddle rate
  cancels the derivative of the saddle radius and gives the claimed
  comparison at order $d^2/N$.

## Two independent boundaries

* Kernel dimensions have the stated direct-sum and tensor properties.
  In particular, over a field, taking the intersection of the two separate
  kernels commutes with tensoring by an extra homology group, by choosing
  a homogeneous basis of that group. The projections all descend under
  labelled maps and homotopies. For the seam quotient the optional-edge
  filtration works on the same graph whenever the four new edges are a
  matching. The composite on the original graph is exactly the projection.
* In the double phase calculation, fixing the two outside phases leaves
  precisely the two inner phases as matrix indices. On the first side a
  marked occurrence cuts off an ordinary pairing on its left. On the
  second side it cuts off one on its right. These orders explain the
  factors $I+G_x K_x$ and $I+K_y G_y$. Multiplying back in those orders
  gives (5), since $G_x^{-1}(I+G_xK_x)=G_x^{-1}+K_x$ and
  $(I+K_yG_y)G_y^{-1}=G_y^{-1}+K_y$. The same argument covers an empty
  gap at either exterior end. Complete complementary periods imply the
  length bound separately in each factor, since neither factor contributes
  negative weight.
* For a selected central subset the left exposed model of the first
  selected product faces the outer left gap. The right model of the
  last selected product faces the outer right gap. Recording the right
  factor first in the separated statistic accounts for the trace order.
  Inserting the two ordinary matrices around the coefficient $E_{t,s}$
  gives the inner product of matrices in the draft. The substituted
  exterior lengths are $b-s,b-t$, with nonnegative sum at most $4b$.
  The all-complement vanishing still applies after increasing the linear
  cutoff. This proves (4) with the stated exponentially bounded Laurent
  remainder.
* Symmetry and a simple determinant zero give a rank-one normalized
  residue $M$ with $M_{JJ}=1$. Thus $Mee^{\mathsf t}M=M$, so taking the
  two independent limits of the separated statistic gives exactly the
  residue ratio in (6). Analyticity after division at either moving zero
  allows extracting the first nonzero coefficient at the fixed positive
  zero. The leading normalization changes by $r^{-h/2}$ on returning
  to $v$. In particular, the two odd strip factors supply $xy=r$ when
  $h=2$, cancelling the change of normalization.
* On a product the two projection kernels are independent. The kernel
  requiring both ends is their sum and the intersection is their tensor
  product. For a single edge the defective subcomplex is the tensor
  product of the two missing-endpoint subcomplexes. Its homology image
  has the asserted product dimension. For arbitrary attachments the
  common factorization through the leaf quotient gives the bound on
  the sum of kernels, also when the attached graph varies.

## Finite calculation and the first vanishing coefficient

For odd $m$ in (7), the residual lengths after disc starts of lengths
four and six are respectively three and one modulo four. The multiplicities
per sign are five and four. The roles of the two residual types reverse
for even $m$. The equality in the boundary proof implies all remaining
summands have zero kernel, including in positive characteristic. For the
generating vector, the tail of $QX$ after degree four is periodic. At
$r$ the earlier terms telescope to $r^4 X_4+r^5 X_3$ and
$r^4=r^5+r^6$, proving (8). The product differential has the required
Koszul sign. All 351 unordered pairs reduce integrally in the three
calculations. Summing its eleven nonzero upper triangular entries with
their symmetric multiplicities gives $1+8r+10r^2=12-\sqrt5$.

The argument also proves eventual exact vanishing of the seam kernel in
deficit one. Use a fixed outer buffer at least five columns long. The
cost-zero homology of $T^h E_\pm$ is zero against $J$, and the cost-zero
leaf kernel of $T^h C$ vanishes by the labelled splitting of $T^2J$
and the zero loss at even length. The only way that both end kernels in
a product can have total $u$-degree two is therefore degree one on two
disc ends. Equality in the boundary argument forces all such disc kernels
to come from the four-column loops applied to the two base cases.
Otherwise a length-four or length-six start in an ordinary odd strip
would improve its exact lower bound. The terminal states in these two
base cases are $19,62,63$ and $24,110$ for one sign, and $21,64,65$
and $25,112$ for the other. All have zero rows in the seam table.
Reflecting a disc exchanges the two signs. Thus every selected central
term vanishes, and the all-complement term vanishes for sufficiently
long strips by the same estimate as before.

## Reproduction

Under Python 3.12.14 on the audit host, the scaling, trace and seam
verifiers passed in 0.02, 0.18 and 1.15 seconds, respectively, including
interpreter startup. The respective maximum resident sizes were
21,626,880, 24,117,248 and 39,354,368 bytes as measured with
`/usr/bin/time -l`. These times are for the three individual scripts.
The separate verification of prerequisite results is outside these totals.
