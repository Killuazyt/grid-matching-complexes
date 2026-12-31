# Internal checklist for the integral series and geometric realization

**AI-assisted internal review, 31 December 2026.** This checklist was
prepared in a separate review of the [chain calculations](../proofs/graded-series.md)
and [geometric argument](../proofs/homotopy-type.md). The two clarifications
below have been incorporated. See also the [finite, coefficient-by-coefficient
audit](../lemmas/transition-audit.md). This is a record of scrutiny within
the project, with no external peer review.

**Scope.** The review covered the drafts of *Integral homology in all lengths* and
*From labelled chains to the homotopy type*, including the conventions in
their proofs and the small-length connectivity argument to which they refer.
The section and equation numbers refer to those drafts.

**Finding.** No unresolved gap was identified in this review.
The essential geometric observation is the vanishing on the *specific*
sublevels in which top cells are attached. A cellular boundary matrix in
three consecutive dimensions can otherwise miss a nontrivial homotopy
class. The vanishing in these transitions suffices. The check works over
the integers and does not rely on extrapolating numerical experiments.

## Two points clarified during review

1. In the comparison with matching complexes, the arc joining the new
   vertex to the base pole is a subcomplex of the standard triangulation
   of the simplicial join. In the coarser suspension CW description with
   one cell per matching, it is half of a closed one-cell. Invoke the
   triangulation for the cofibration and quotient argument. Each actual
   sublevel is a simplicial subcomplex in that triangulation. One can
   avoid any concern about cellularity of the comparison by defining
   the reduced-cone operation also on continuous based maps preserving
   all sublevels. The proof that it preserves level equivalences uses
   only the homology sequences, simple connectivity and naturality.
   Cellular maps remain useful for identifying the cellular chains of
   the operation.
2. For the natural absolute and relative Hurewicz maps in the realization
   lemma, cite Hatcher's [Theorem 4.37](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=380)
   in addition to [Theorem 4.32 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).
   The latter identify the groups and give the Whitehead criterion.
   The limiting issue here is the boundary square for *specified* maps.
   The action quotient in Theorem 4.37 is trivial because the lower
   skeleton is simply connected. Sending an oriented relative disc to
   its fundamental class and restricting to the sphere with its boundary
   orientation proves commutativity of that square directly.

Neither clarification changes a formula or requires a further hypothesis.

## Integral calculation

- [x] **Size and initial state.** Augmented chains in degree $q$ encode
  homology in dimension $q-1$, including the empty matching. $J_7$ permits
  only the empty horizontal choice at the initial step. Its two vertical
  copies give $A_0$, and $h(J_7;t)=1$ gives the intended constant term.
- [x] **Labels survive the functor.** A label-decreasing map takes
  $X(H^c)$ into the corresponding subcomplex of its target. For a
  homogeneous map of degree $a$, the two horizontal deletion terms in
  the graded commutator cancel because their signs differ by $(-1)^a$.
  On vertical copies the factor $(-1)^a$ cancels the term from the cone
  base. This checks homotopies as well as chain maps. For the stated
  unsigned translation convention the factor $(-1)^{r|H|}$ is exactly
  the change required on a horizontal choice of cardinality $|H|$.
  There is no extra sign on the subsequent vertical cone.
- [x] **Horizontal reduction, equation (1).** Basis changes within an old
  restriction can be made independently on each horizontal copy because
  all its terms have the same new mask. Free integral homology and the
  splitting of free boundary groups allow a unimodular basis of
  representatives, lifts and boundaries. Replacing $d_X\ell$ by $d\ell$
  changes the basis triangularly in $|H|$, with correction labels
  strictly smaller. The inverse is triangular as well. For the upper
  triangular differential with off-diagonal entry $f$, the section
  $z\mapsto(-h_K fz,z)$ is a chain map since
  $d_K f+fd_Z=0$. The homotopy $(k,z)\mapsto(h_Kk,0)$ has graded
  commutator equal to identity minus section followed after quotient.
  All three maps preserve masks. Replacing an old degree-zero boundary
  by its corrected horizontal contribution has sign $+$, since the
  filling has old degree one. Replacements strictly increase old degree,
  leaving precisely the two terms in (1). Degree-one projection is the
  class of $u-hd_Xu$. In particular an arbitrary degree-one chain cannot
  simply be treated as a cycle.
- [x] **Separating a pair.** Since $dy=-dz$, injectivity in degree
  $m-1$ supplies $a$ inside $K(S)$. Surjectivity in degree $m$ supplies
  $b$ with $z+a-b=dw$. Then $d(y-a+b)=0$ and
  $d(u-w)=y-a+b$. All additions to $y$ have allowed labels, and $u$
  has full label. Adding these corrections simultaneously is triangular.
- [x] **Parameter endpoints.** For $k=3r,3r+1,3r+2$ the respective
  triples $(p,l,s_k)$ are $(2r,0,2r)$, $(2r+1,1,2r+1)$,
  $(2r+1,0,2r+2)$. The case $l=1$ always has $p\ge1$. Empty ranges at
  $k=0$ are legitimate. The exceptional index $0$ in $I$ occurs only
  in the third triple.
- [x] **Family $A_k$.** Eliminating $\beta_i$ for $i\ge1$ is integral
  by the coefficient $-1$ in each corresponding relation. The triangular
  filling basis $a_i$ gives (3), and
  $\beta_i-a_i\equiv g_{i-1}-a_{i-1}$ gives (4). Restrictions $3,6$
  have all allowed degree-zero generators filled. Restriction $5$ has
  the residual $v_0$ exactly for residue zero. On the negative pair
  representatives the second term of (1) gives the filling at the
  *smaller* bit minus that at the larger bit. At residue zero this gives
  $D a'_0=w_0-z$, $D b'_0=w_0$, $D g'_0=z$. At residue one only
  $b'_0$ is present at index zero. At residue two the identity with
  $w_{-1}$ applies. The alternating boundary of the negative triple is
  $a'_i-b'_i+g'_i$. No old degree-one terms exist at the singleton
  horizontal masks. Both vertical sets occur over exactly $M$, since
  the residual $z$ has label $2$. The two retained terminal generators
  together with the corresponding relation generators fill the
  degree-zero groups bijectively for masks $3,6$. Every other vertical
  generator can be made a cycle by subtraction within its own mask.
- [x] **Family $B_k$.** The relations (6) independently eliminate
  $\beta_i$ for $i\ge1$, $L_6$ and $R_3$. When $l=1$ the convention
  $a_0=v_0=0$ makes $\gamma_1$ a cycle of mask $5$ and yields
  $w_0=[\gamma_1]$. This cycle is absent from restriction $6$ as
  required. The difference chains for masks $3,6$ each map to an
  integral basis. In mask $6$ the adjacent differences connect every
  consecutive pair in the ordered basis and the extra $-w_l$ fixes
  the remaining basis direction. Restriction $5$ omits $w_{-1}$ exactly
  when that class exists. Masks $1,4$ are acyclic, and mask $2$ contributes
  the residual point just in residue zero.
- [x] **Signs of (7) and (8).** The first signs on the triple at
  $6,5,3$ are $+,-,+$. The subsequent projected chains at $1,2,4$ are
  $\beta_i-g_i,g_i-a_i,a_i-\beta_i$. The negative representatives for
  $e_j$ give precisely (7). For residue zero the choice of $L_6$
  at the residual $v_0$ yields $Dz=[a_0-L_6]=0$ and changes the first
  projection of $-g_0$ to $-w_0$. The first deletion still contributes
  $-z$ in (8). The new basis at the first vertex in that residue uses
  $\gamma'_1=-z$, agreeing with the label and zero differential.
  The other two index shifts in the table account for the presence or
  absence of $\beta'_0$. At $k=0$ both vertical pairs are retained,
  one at each end. For larger $k$, orientation changes of the upper
  cells of the other pairs are allowed when applying the separation
  criterion. These pairs contribute exactly $s_k$ of each orientation.
- [x] **Family $C_k$.** For $C_0$ only the restriction at $3$ has
  nonzero homology. The new singleton label is $4$, and the vertical
  cell above it has full label. For all $k\ge1$ each proper restriction
  is a forest. The runs avoiding one colour are the vertices of the
  new incidence graph. Two adjacent letters share one run, while three
  consecutive letters cannot share one. Thus the path has $k$ edges.
  At $k=1$ its word is $1,2$. The initial words for $k=1,2,3,4$
  are $4$, $1,2$, $2,4,1$, $4,1,2,4$. The cycle advances correctly,
  including the final label. Of the $k+1$ new vertices exactly
  $\lceil k/3\rceil$ have colour $2$, so retaining one vertical gives
  $k-\lceil k/3\rceil=\lfloor2k/3\rfloor$ extra generators. All
  subtractions use full label on their source.
- [x] **Finite transitions.** For $TJ_3$, subtracting $e_4$ is allowed
  in label $6$. For $TD$, the only old masks with homology are $0,1,2$,
  giving $7,6,5$ horizontally with boundary $6-5$. For $TE$, the
  singleton horizontal labels are $1,2$, and subtracting $e_1$ is
  allowed in label $3$. For $TG$, the surviving old masks are $7,3,6$
  in degree one and $4,0$ in degree zero. The pair of labels $7,3$
  has unit coefficient from the deletion of bit $4$. The rest is the
  subcomplex $B_0[1]$, whose restriction at $3$ maps isomorphically
  on homology. No cancellation of the possible second-order terms is
  needed before applying the pair criterion.
- [x] **Generating functions.** The first differences of
  $s_k=\lfloor(2k+2)/3\rfloor$ yield $(x+x^2)/L$ and
  $c_k=s_{k-1}$ for $k\ge1$. The normalizing factor $(x/t)^m$ cancels
  the common shift along each infinite family. Substitution gives
  $F=1+xb+2x^2sU$ and
  $(1-x-x^3)U=1+x^2+x^3+x^4(b+(1+2xs)C)$ with $C=xtcF$.
  Expanding and independently checking the polynomial identities by
  symbolic cancellation gave zero differences for both $P$ and $R$.
  The final denominator is a unit in the $x$-adic ring. Its expansion
  also proves the absence of negative excess without assuming it at
  any intermediate stage.

## Geometric realization

- [x] **Why the width-two condition suffices.** For a state in degrees
  $d,d+1,d+2$, the bottom skeleton is a wedge of $d$-spheres and
  $d\ge2$. The middle cells have attaching maps prescribed by degree
  vectors. At a label of a top cell, vanishing of $H_d$ is already true
  in the $(d+1)$-skeleton. The skeleton is $(d-1)$-connected, so it is
  $d$-connected by Hurewicz. Its $(d+1)$-cycles are actual top classes.
  Hence the desired top boundary has a based spherical representative.
  A top attachment with zero cellular boundary has no additional
  undetected homotopy class there.
- [x] **Realization of the chain equivalence.** A target $Y$ can have
  cells in many more dimensions. The sublevel homology isomorphism
  implies vanishing below $d$ in all target sublevels. Their $d$-skeleta
  are simply connected and have the same groups below $d$. Successive
  Hurewicz therefore realizes each prescribed bottom cycle, with exact
  cellular chain since there are no incoming boundaries in that
  skeleton. For each extension of dimension $i$, the lower skeleton is
  $(i-2)$-connected. In the top case this uses $H_d$ at precisely the
  attaching label. Cellular approximation makes the skeleton pair
  $(i-1)$-connected. Relative Hurewicz applies with simply connected
  lower skeleton, including the smallest case $d=2,i=3$. Equality of
  cellular boundaries identifies the absolute homology classes in
  degree $i-1$ since this is the top dimension of the lower skeleton.
  By the natural boundary square the relative representative then has
  the correct boundary up to based homotopy. Inserting the homotopy on
  a collar changes no relative chain. Each extension is made inside the
  cell's allowed target sublevel. No choice on an incomparable sublevel
  has to be extended simultaneously.
- [x] **Direction and size of the equivalence.** The realization argument
  requires a labelled chain map *from* the small model *to* the generally
  larger cone model. The contractions above give labelled chain homotopy
  inverses, so such a map exists. A level equivalence does not need a
  globally label-preserving homotopy inverse. The construction only uses
  a zigzag, and each new edge preserves level equivalences in either
  direction.
- [x] **Reduced cone convention.** With the cone coordinate first the
  boundary is $z-e\,dz$ after orienting the copy at the base positively.
  At a sublevel $U$ containing $e$ the compatible old faces comprise
  $Y(U\setminus e)$. At other sublevels there are no new cells.
  Reduced cones on wedges split as wedges of reduced cones. Forgetting
  a bit takes the previous sublevel allowing that bit. All spaces used
  here retain the basepoint with all nonbase cells of dimension at
  least two. This gives simple connectivity at every sublevel.
- [x] **Edge order and translation.** Installing horizontals $4,2,1$
  puts their cone coordinates first in increasing bit order. Permuting
  these past an old cell of dimension $q$ introduces
  $(-1)^{q|H|}$. This produces the horizontal differential of the
  integral proof, and the remaining vertical coordinate stays first.
  An additional state shift is handled by the unsigned translation
  isomorphism already checked.
- [x] **The augmented empty face.** Before the two outer suspensions,
  the second pole represents the empty face. The other cells are the
  open prisms on nonempty faces. The starting empty graph gives $S^0$
  there, hence $S^2$ after the two suspensions. The arc quotient agrees
  with the reduced cone even for the compatible complex
  $\{\varnothing\}$. In this extreme case it collapses one of the two
  segments of the cone on the two poles. At a level excluding the new
  edge it restricts to a homeomorphism. At a level admitting the edge
  it collapses a contractible subcomplex of a triangulation. Reduced
  suspension commutes with the reduced cone by the quotient models.
  The fictitious mask $7$ blocks all three initial horizontals before
  being forgotten.
- [x] **Transition check on the entire output.** For $J_7$ the range
  is $[0,1]$. For $J_3,E$ it is $[0,2]$ with top mask $7$ and
  $H_0=0$. For $A_k,G,B_k$ it is $[1,3]$ with top mask $7$ and
  $H_1=0$. In particular $C_0[2]$ has nonzero *cells* in both $2,3$
  and zero total homology. Its top cell has label $7$. For $D,C_k$
  the ranges are $[2,3]$ and $[1,2]$. These bounds still hold when a
  multiplicity vanishes. Taking the common shift at least two permits
  the realization lemma in every case. Arbitrary repeated transitions
  are handled by applying the functor to the wedge one summand at a
  time, so the increasing spread of dimensions over the whole strip
  creates no new obstruction.
- [x] **Spherical state homology.** A simply connected CW complex with
  reduced homology free in a single degree $r\ge2$ is $(r-1)$-connected
  by induction with Hurewicz. Sphere representatives of a basis give
  a homology equivalence and hence a homotopy equivalence. The acyclic
  case follows by applying homological Whitehead to the point.
  For $n\ge1$ the matching complex is nonempty. Collapsing the meridian
  at a chosen vertex of its unreduced suspension identifies the result
  up to homotopy with the reduced suspension. This remains valid for
  the disconnected two-point complex at $n=1$.

## Removing the suspensions and checking the endpoints

- [x] The cases $n=1,2$ are explicit. For $n=2$ each of the three
  triangles has a free edge because a two-edge matching has at most one
  completion. Their removal leaves a connected graph with seven vertices
  and eight edges, hence two independent cycles. For $n=3$ the separate
  edge order in the connectivity argument gives connected attaching
  links at each step. For $n\ge4$ the matching-size induction supplies
  simple connectivity.
- [x] For $n\ge3$ the series gives vanishing below $n-1$. Simple
  connectivity and Hurewicz imply $(n-2)$-connectivity. Hatcher's
  [Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369)
  gives surjectivity for $i\le 2(n-1)-1=2n-3$. The upper bound
  $\lfloor3n/2\rfloor-1\le2n-3$ is an equality for $n=3,4$.
  Injectivity at equality is unnecessary. After $a$ suspensions the
  required index is $i+a$ and the surjectivity bound is $2n-3+2a$.
  This proves surjectivity of all three successive suspensions in the
  claimed degrees. The chosen lifts represent a homology basis by
  naturality of homology suspension. Homological Whitehead applies to
  the resulting wedge map.
- [x] **Support and leading rank.** The series $P/Q_0$ has positive
  coefficients by the transition formula $1+xb+2x^2sU(x,0)$.
  The series $R/Q_0$ is coefficientwise nonnegative with initial term
  $2x^{10}$. Thus the rank at $n=10j$ and excess $j$ equals $2^j$,
  and every excess in the stated interval occurs. No subtraction of
  a torsion correction or choice of coefficient field is involved.
