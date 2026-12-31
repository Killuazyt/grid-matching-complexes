# Review of the odd second-highest sphere argument

**Internal verification, 31 December 2026.** This audit concerns
[the product test](../lemmas/product-obstructions.md),
[the proof](../proofs/four-row-odd-second-spheres.md), the corresponding
[module](../../experiments/verification/four_row_product.py) and
[verifier](../../experiments/verification/check_four_row_odd_second_spheres.py).
The earlier geometric pair, top and even second-layer arguments and
rank results for odd strips are inputs. Separate AI agents checked
the argument and the code. No human review or formal verification
has taken place.

## Geometric obstruction test

* In the cellular replacement lemma the inclusion of a truncated
  chain complex induces an isomorphism in degrees at most $p-2$
  and a surjection at $p-1$. This holds at each relevant label.
  The sublevel of the mapping cylinder relative to the source
  skeleton has zero homology through degree $p-1$. Both ends are
  simply connected, so the successive relative Hurewicz steps and
  the relative degree-$p$ representation are valid. The lower
  endpoint $p=3$ causes no difficulty.
* With the interval placed first in the orientation of a cylinder
  cell, with its terminal end on the source and its initial end on
  the target, the differential is $(dy-f_\#w,-dw)$ relative to
  the source. The connecting chain is $w$. The proposed relative
  cycle has first component $a(x)+h(dx)$ and indeed has differential
  zero. Removing unwanted open cells only uses injectivity of
  relative Hurewicz in the first possible degree. The source
  skeleton has no $p$-cells, which makes the correction to the first
  component an actual boundary in the target sublevel. This last
  point is essential for continuing the labelled homotopy.
* The construction permits the new attaching maps to depend on
  the target space. It requires no assertion that arbitrary chain
  equivalences between two prescribed attaching systems can be
  realized. Pairing the resulting maps with another factor is
  justified by the labelled chain homotopy equivalences in the
  application. A cellular product map sends a disjoint pair into
  the same allowed subcomplex.
* The sphere test detects the entire Hurewicz kernel in degree
  $n+1$ by mapping into the product determined by a basis of
  degree-$n$ cocycles. The wedge on a homology basis maps to the
  skeleton by an isomorphism in degree $n$. Its mapping-cylinder
  pair is $n$-connected. The product comparison has relative cells
  only in degrees at least $2n$, giving the required injection
  even at $n=3$.
* The missing two-step paths rule out actual visits to the unwanted
  open cells by the specially chosen factor models. This applies
  equally to mixed paths, since every intermediate label is smaller
  by inclusion and still disjoint from its opposite. In each of the
  two same-factor terms the quotient by the opposite face and the
  sphere over one chosen point has degree $\pm1$ at the top by
  product orientation. The resulting suspended class depends only
  on the moving cells and the common dimension of the other factor.
  No independent choice of its value is required. Its coefficient
  is exactly the sum tested by the program. The passage from a
  wedge to its projections and multiplication by degree both lie
  in the required range.

## Ends, exceptional cases and arithmetic

* The state 31 step uses two columns on spaces and the intermediate
  expansion only on chains. The first-hit rule in the initial
  induction consumes at least one column even on a return through
  state 1. Grouping nonreturns of state 97 avoids a separate geometric
  splitting of those internal blocks. The rank conditions on top
  cells at proper and full labels ensure that the projection to
  each designated sphere extends. Each disc projection extends on
  the full label by contractibility and its chain adjustment there
  uses injectivity of the top differential. The cone of the whole
  projection, after the indicated suspension, realizes the kernel
  inclusion without separating its internal blocks on spaces.
* In the exceptional disc branches the kernel computation by
  deleting a full-label top generator has no incoming differential
  in the next degree. The long exact sequence and the equal free
  low ranks on both sides show that the map on the top group to
  the deleted coordinate is surjective. Thus it has a labelled
  chain section.
* The first version of §3 required a normalization correction. An arbitrary map into a disc can have nonzero low coefficients
  on full-label cells. Such coefficients can be removed by a
  labelled homotopy to the upper generator and make no contribution
  to the composite with a map from a disc. The revised text includes
  this normalization. With it, the composition pairing formula
  agrees with the maps in both directions.
* The three unit eliminations in the disc test give constant ranks
  over every field and a free cokernel for the proper-label
  differential. The induced pairing has primitive image by its
  Smith factors. Primitive image is preserved in the orthogonal
  direct sum after splitting each previously selected copy.
  The two incomparable masks exclude cross-composites. Descendants
  two columns later contribute zero and those four columns later
  contribute precisely one copy of the same sign.
* The age-three exception at the grouped end uses a terminal
  vertical edge complementary to the selected mask. In the order
  adding that edge last, the entire sublevel of the selected mask
  is the base of the added cone. This gives the required
  nullhomotopy without the missing full-target Hurewicz hypothesis.
  The upper chain adjustment uses the separately checked vanishing
  in size eight.
* The large-gap condition reserves four columns at each end.
  Later copies are chosen after removing the entire descendants
  of earlier ones. Consequently each counted opposite-disc pair
  gives a distinct primitive summand. The four consecutive
  checks cover the period-four sequence. The short-gap subtraction
  counts precisely the intersection of the two direct sums on
  chains. Keeping the full opposite original end yields the
  deficit-two geometric problem and avoids assuming a splitting of
  any opposite internal block.
* The product verifier reconstructs integral cycles by solving for
  the upper coordinate of each cancelled pair in reverse order, and
  cocycles by pulling back the lower coordinate. The inputs use
  the same nested order as the disjoint-pair generator list.
  The two kinds of mixed path have the same support condition.
  Coefficient tests across distinct translated blocks are necessary
  only when the other block is the very same copy. Repeated identical
  moving copies give identical tests. All these cases are included.
* A translated block can be written with the same internal incidence
  signs by orienting each cell of original degree $a$ with the
  additional factor $(-1)^{as}$ for shift $s$. This accounts for
  the stored differential when sizes are changed directly. The
  disjoint pairing then uses the actual shifted size in the tensor
  sign. The final desuspension, highest-layer retraction and removal
  of the already split top spheres use bounds strictly within the
  indicated connectivity range.

## Reproduction

The checker passed under Python 3.12.14 with the standard
library in 46.67 seconds of wall time, using 222,134,272 bytes of
peak resident memory on this run. It checked 10,512 long-gap
comparisons, all 20,448 short cases and the 1,192 nonempty coefficient
comparisons on the fourteen product cases.

The [extra check](four_product.py) retains all multiplicities of
the grouped end, recalculates its exceptional ranks and independently
tests the disc projection dimensions over $\mathbb F_2$. The second
calculation restricts a full boundary to the kernel condition
before projecting into the proper-label quotient. It does not
assemble the three block matrices from the main verifier. All 292
disc comparisons and eight descendant comparisons passed. The
ranks at age three are 2 and 1360 on the full sublevel and 346
and 6 on each specified proper sublevel, in sizes six and seven.
The extra run took 1.86 seconds with peak resident memory
38,486,016 bytes. This check uses the project's certified state
reader and column transfer. It supplements the integral certificate.

The controls in this script require rejection of a nonempty
two-step path even when the sum computing $d^2$ is zero. They
also require rejection of a same-factor obstruction between
different blocks with zero differentials. A signed pair of cancelling
terms tests the final sum.

A [second order of the product basis](four_product_order.py)
rebuilds the factors of the fourteen exceptional pairs and takes
the tensor with the factors interchanged. It uses the same elimination
code with different ordered matrices. The tensor interchange
$x\otimes y\mapsto(-1)^{|x||y|}y\otimes x$ is cellular with the
product orientations. All fourteen cases pass again, this time with
1,705 nonempty coefficient comparisons. The two constructions
demonstrate that the output counts depend on the choice of basis.

**[COMPUTATIONAL] Failed sufficient condition.** Reverse the
generator order inside each of the two transposed factors as well.
For the $Y,Y$ pair with gap one, this choice gives a mixed path of
two nonzero coefficients between the chosen supports. The script
reproduces the failure. The lemma only requires one suitable choice
of representatives, and both preceding calculations supply one.
This failure gives no nonvanishing homotopy class.

~~~sh
make check-four-product
python3 research/reviews/four_product.py
~~~

The last program uses Python 3.10+ for bit counts. The main verifier
and the transposed test also ran with the standard library alone.
