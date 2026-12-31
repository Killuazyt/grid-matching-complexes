# Referee check of the open product and the three-row cylinder argument

This internal AI review concerns the precursor of [Sections 9–12](../../paper/cylinders).
I checked the open product note, the exact cylinder support note and
the associated integer certificate. I found no mathematical defect in
the upper-bound argument or its computer checks. The cylinder theorem
also uses the separately stated connectivity and simultaneous-summand
result for its lower bound. This review treats that result as an input.

## 1. The product and its resolution

For words of lengths $a,b$ and sizes $p,s$, the concatenation sign
$(-1)^{as}$ is associative by bilinearity in additive gradings.
The second differential term has sign $(-1)^{as+p}$ on simplices,
which agrees with $(-1)^{p-a+a(s-1)}$. Thus the algebra uses the
ordinary derivation sign in excess.

In the labelled transition list the offset of a state is its shift
minus the length already built. Before the first return, $A,B,D,G$
have offset $-1$, while $E,J_3,J_6,C$ have offset zero, including
the reflected families. This is preserved edge by edge. The state
$C$ returns to $J_7$ with offset one. All nonreturning states have
unlabelled homology in excess zero or zero homology. The initial
blocked generator forbids every seam edge, so applying further
transfers to the inclusion of a returning sphere is concatenation
with its cycle. The horizontal and vertical reordering signs together
depend only on the two lengths and sizes. A sign per homogeneous
component has no effect on the direct sum isomorphism. The actual
multiplication map is right linear by associativity. Reflection gives
left freeness, since each reflected concatenation again differs by
one sign on each bidegree.

Indivisible words of length $n$ have size at least $n-1$. The quotient
omitting the empty horizontal choice preserves the labelled contractions
because it is the quotient by the empty-choice subcomplex. At length
two the five retained generators have exactly the displayed
differential. The two proper nonzero restrictions are at masks $2$
and $5$, and the length-three vertical operation contributes nothing.
For a path of colored vertices the old color runs give the new
vertices. Each old vertex has exactly two different available colors
and joins the two corresponding runs. The ends and order give the
periodic starting colors in the note. Vertical copies occur for every
outer color. Thus the two path lengths at $n\ge4$ are $n-2,n-3$.
Their outer vertex counts give the stated ranks, including the
degree-zero exception at length four.

The triangular change replacing linear boundaries by full boundaries
preserves internal length. The added terms are decomposable and every
individual factor has strictly smaller length. The decreasing factor
filtration is finite in each length. On associated graded pieces each
discarded tensor summand has a contractible factor. The quotient is
therefore a quasi-isomorphism. In particular the degree-zero algebra
is the free letter algebra modulo the two-sided relation ideal.

For the bimodule resolution the successive differences between
separator positions are an integral basis of the augmentation kernel
on each free word. In the quotient by the marked-letter subcomplex,
only the two outside differentials remain on a marked relation.
The connecting map telescopes the differential of that relation
with positive signs, since all its new factors have degree zero.
The kernel of multiplication in homological degree one is
$$
 \ker((M\otimes B)\oplus(B\otimes M)\to M).
$$
The two types of boundaries from marked letters are precisely
$ma\otimes b-m\otimes ab$ and $ba\otimes m-b\otimes am$.
As the letters generate $B$, dividing by these balances gives
$\ker(M\oplus M\to M)$ with the two actions added. The isomorphism
from $M$ sends $m$ to $(m,-m)$. It is a bimodule isomorphism and
leads to the single-relation embedding used in the cylinder proof.
The Künneth applications are integral because the strip homology is
free. Tensoring the exact sequence preserves exactness by left
freeness, and the three middle terms are free bimodules after
tensoring by right freeness.

## 2. Root changes and the marked complex

In the all-cuts-occupied quotient, each occupied site contains one
or two edges and no vertical is possible. The product orientation
and matching orientation differ at deletion in site $i$ by $(-1)^i$.
The stated cellwise diagonal sign corrects the differential. Integer
height lifts have parity alternating between neighboring sites, so
pointwise minimum and maximum preserve the unit-step condition.
Within a fixed nonextremal winding sector any strict displacement above
the lower bound can be followed uphill to a lowerable local maximum.
All lowerable maxima commute because they are nonadjacent. Thus the
interval attachment is along the union of opposite facets of one
positive-dimensional cube, a contractible subcomplex. The lifted
complex is contractible by the finite interval argument and local
finiteness. The translation by six is the full deck group in such
a sector. This gives ordinary homology only in dimensions zero and
one, sufficient for an isomorphism on excess at least two. The
extremal sectors are isolated vertices.

A rooted rerotation of a prefix of length $a$ and size $p$ past a
suffix of length $b$ and size $s$ changes orientation by
$$
 (-1)^{ps+as+bp+a(n-1)}
 =(-1)^{(p-a)(s-b)} .
$$
Here $a(n-1)\equiv ab$ and reducing the starting column modulo $n$
adds a multiple of the even integer $n(n-1)$. After a full turn the
sign is positive since each pair crosses twice. Positive block
lengths mean that even a periodic word has distinct allowed physical
starting positions until an entire turn has been made. Consequently
one may choose the least cut on each associated graded piece and use
a genuine tensor product there.

For a short additional check of the marking differential, take the
family of forgetful maps $R_s$ indexed by physical columns. On each
fixed positioned cyclic word the possible marks have disjoint,
nonempty sets of columns. The family is therefore jointly injective.
On replacing the marked block by a word, exactly one new mark covers
a specified column that was covered before. The rerooting signs are
those of the unmarked differential. Thus $R_s d=d R_s$ for all $s$,
and joint injectivity implies $d^2=0$ on marked words. Marking all
blocks commutes with substitution and $R_sN=1$. This reasoning also
works in characteristic two and requires no division.

## 3. Projecting the relation positions

For a degree-one cycle $z$, the element $z\otimes1-1\otimes z$ maps
under the separator expansion to a sum over marked generators. Keeping
a marked relation and projecting the two letter runs gives exactly
the single-relation embedding. In higher excess, projecting every
letter gap to $B$ kills boundaries because the replaced relation
occurs inside a letter gap. On products this gives the balanced tensor
of the embeddings. Freeness on both sides of $M$ and $L$ justifies
injectivity one factor at a time.

The letter-marked subcomplex has an open complementary factor and
the relation-marked quotient does as well, with its differential
shifted by one. In excess $j>\lfloor n/10\rfloor$ the former contributes
zero and the latter requires $j=q+1$ and $4\le m\le r$, writing
$n=10q+r$. Projection of the gaps to length-homogeneous bases of $B$
commutes with rerooting. A projected coordinate and its cyclic
rerootings thus have equal coefficients up to the specified Koszul
sign. This permits selection of a maximal relation length in the
collection of all markings.

The adjacent-pair restriction follows by writing
$M^q=M\otimes_B M^{q-1}$ and expanding the first $M$ into
$B\otimes V_1\otimes M^{q-1}$. Once the first two relation lengths
$l,h$ and intervening gap $b$ are fixed, the remaining degree must
be at least $10(q-1)$, giving $l+b+h\le10+r$.

Both projection tests are bimodule projections onto sums of free
outside factors. In the second test the internal gap has fixed
length and left and right multiplication act only on the two outside
gaps. If the kernel of the first restricted map begins above length
$19-m$, its tensor with $M^{q-1}$ begins above $19-m+10(q-1)$.
The same argument uses bounds $21$ or $22$ in the two-relation test,
with $M^{q-2}$. This use of the kernel needs only the graded length
bound and the flatness of the tensor factor. Applying the remaining
embeddings stays injective because the projected outside module is
free. In the length-22 case $m=7,r=9$, so the extra alternative in
the projection indeed violates maximality. For $q=1$ the two ordered
markings have opposite signs. After the length-seven restriction
either both survive or both vanish. The map to unordered pairs
therefore kills the complete collection. This establishes exactly
the contradictions used in the proof.

## 4. Low-degree elimination and an independent computation

The original script enumerates the correct primitive words. Its
linear unit pivots select source generators which can be set to zero
in the differential ideal. A leftover source represents its original
word corrected by a combination of these pivot sources. Restricting
the next matrix to the remaining rows is precisely projection in this
basis. Each lower-variable solution uses only smaller lexicographic
rows, so the substitution pass is well founded.

In a splitting boundary from excess one the two factors have total
excess zero. Terms with a negative-excess factor project to zero.
The two surviving degree-zero factors of lengths $a,b$ have product
correction $(-1)^{ab}$. The higher replacements in eliminating excess
two determine images of discarded relations but do not enter the
differentials of the surviving relation generators. These latter
differentials already involve only degree-zero letters. Presenting
$B$ recursively in a letter times a basis suffix is valid because
all ideal multiples with a nonempty left factor have already vanished
in the suffix quotient.

I independently implemented the calculation in
[the second verifier](cylinder_crosscheck.py). It imports
no routines or data files from the first verifier. It uses sorted
numbered edge simplices and a different ordering of the linear
eliminations. It constructs the explicit images of all primitive
words of excess zero and one. For arbitrary splitting terms the
sign is $(-1)^{a\,\mathrm{size}(\mathrm{right})}$ times the face
sign. It checks the chain identity on 43,947 excess-one generators,
and checks that each of 34,650 excess-two projected boundaries is
in the integral span of the degree-two boundaries of the reduced
free algebra. There are 111,361 primitive words in all four computed
degrees through length twelve.

For the algebra quotient, the independent calculation forms every
two-sided multiple of each relation in raw letter words, performs
integral substitutions and checks that every one of those multiples
reduces to zero. It then uses simultaneous sparse row and column
incidence data for the derivative and the three projection tests.
Only unit pivots are used. The kernel vectors are checked directly
against the original derivative. Both programs gave the following
results.

| Quantity | Values in increasing length |
|---|---|
| $B$ from length zero through twelve | 1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 273, 444, 717 |
| Derivative domain, lengths ten through twelve | 465, 1044, 2251 |
| Derivative kernel | 2, 12, 44 |
| Test 1, cap four | 155, 326, 663, 1332, 2612, 5008 |
| Test 1, cap five | 295, 636, 1315, 2658, 5276 |
| Test 1, cap six | 359, 776, 1625, 3310 |
| Test 2, unbalanced columns | 4, 48, 320 |
| Test 2, independent columns | 4, 44, 268 |
| Test 3, independent columns | 136, 1080, 4940 |

The length-ten through length-twelve right free generator ranks of
$M$ are $2,10,30$. Multiplying by the series of $M$ gives the test
two ranks $4,44,268$ for the balanced tensor square. Equality with
the certified unit-pivot counts therefore establishes the asserted
injections over the integers and every field.

Run the two verifiers from the repository root.

~~~sh
python3 experiments/verification/check_cylinder_support.py
python3 research/reviews/cylinder_crosscheck.py
~~~

The proof could make the joint injectivity of the $R_s$ and the
effect of the degree-two eliminations explicit. Both points already
follow from its definitions and neither requires a change to the
theorem.
