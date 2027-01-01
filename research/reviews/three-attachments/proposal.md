# A common summand for every right attachment, and an optimal image

**[PROOF-CANDIDATE]** Supplement to Theorem 7.1 of the first manuscript.
Use its §§3–6 as input, including the three suspensions and labelled
realization. Throughout $\ell\ge10$ is fixed. All graphs are finite
and simple. All homology groups below are reduced and integral.

Write $U=\mathcal M(G_\ell)$ and let $P\subset U$ consist of grid
matchings that leave at least one vertex of the last column uncovered.
Choose a vertex of $P$ as a basepoint. Put $V=U/P$ and $q:U\to V$.
Let
$$
A=\bigvee_{1\le j\le\lfloor\ell/10\rfloor}\bigvee^{d_{\ell,j}}
 S^{\ell+j-1}.
$$
For a tail $H$ disjoint from the grid put $T=\mathcal M(H)$ and
$T^\diamond=|S^0*T|$, based at one of the two poles. In particular
$T^\diamond=S^0$ if $H$ is edgeless. Set $A_H=A\wedge T^\diamond$.
It has the type specified in Theorem 7.1. Write $Y_H=U*T$ for the
complex before joining, $X_{H,F}$ for the matching complex after adding
any set $F$ of edges from the last column to $H$, and $i:Y_H\to X_{H,F}$
for the inclusion. We keep the basepoint of $P$ in both. We use the
simplicial join before passing to spaces.

**Claim.** There is one based map $s:A\to U$, independent of $H,F$,
such that the composite
$$
 A*T \xrightarrow{s*1} U*T \xrightarrow{i} X_{H,F}
$$
gives a homotopy wedge summand, using $A*T\simeq A_H$ canonically
in the based homotopy category. Both the section and a left inverse
on $A_H$ can be chosen naturally in that category for all inclusions
of tails and joining sets fixing the grid. No such claim is made for
the complementary wedges or the choice as $\ell$ varies.

For every $H$ the image on homology of the inclusion $i$ contains,
as a direct summand, the indicated copy of $H_*(A_H)$. Adjoin three
isolated vertices to $H$ and join those three vertices separately to
the three vertices of the last column, with no other joining edges.
This leaves $T$ unchanged. Now the whole image equals this summand
in every degree. The equality also holds with arbitrary fixed
coefficients. The bound concerns the image from the unjoined complex,
not all homology of the target or a minimum over $F$ for each vertex
set without allowing isolated vertices.

## 1. The quotient map on the grid

Up to based homotopy equivalences of source and target, $q$ is
$$
 A\vee B \longrightarrow A\vee C
$$
with identity on $A$ and constant on $B$, for finite sphere wedges
$B,C$ (the empty wedge is allowed).

First, $V$ has the type of the matching complex after adding one
private leaf at each boundary vertex. In this larger complex the
subcomplex of matchings whose grid part belongs to $P$ is the union
of the three closed stars of the leaf edges. Every nonempty multiple
intersection is the star of the corresponding simplex, because
the three edges are pairwise disjoint and compatibility is pairwise.
The union is contractible by the nerve theorem or iterated gluing.
Collapsing it gives $V$. This also identifies the inclusion of $U$
with $q$ up to postcomposition by a homotopy equivalence. In
particular $V$ is simply connected by the matching number bound
of §6.

Apply the §6 zigzag between the labelled realization of the grid and
the wedge of terminal states. Each level equivalence induces a
homotopy equivalence on the union of proper levels, by gluing along
subcomplexes and their intersections (intersections of levels are
levels). It induces an equivalence on the corresponding quotients
as well. On the grid this union is $\mathcal S P$. Collapsing the
interval over the chosen basepoint before the two outer suspensions
gives the ordinary threefold reduced suspensions of $U,P$ compatibly.
Thus the quotient arrow under consideration is $\Sigma^3 q$.

On a single state the quotient retains just the cells of label 7
and the basepoint. The attaching maps become constant. In each
state all its full-label cells, if present, are in the same degree.
A terminal $J_7$ gives the identity on its sphere. A terminal $J_3$
or $J_6$ gives the zero map. The states $C_k,D$ are contractible
after forgetting the labels. In $A_k,B_k,G$ all full-label cells
have degree two before shifting, whereas all ordinary homology is
in degree one. In $E$ the corresponding degrees are one and zero.
The maps from the ordinary spheres representing homology can be
made cellular, hence land in the proper part in these cases.
This proves the claimed form of $\Sigma^3q$ on the entire wedge.
It works equally for reflected inputs.

For a path of length $\ell$ ending at a state $X$, with $j$
positive-time visits to $J_7$, the sum of shifts is $\ell+j-a(X)$,
using §7's potential, and $j\le\lfloor\ell/10\rfloor$. Restoring
the common shift of two, then subtracting three, the surviving
spheres from $J_7$ have dimensions $\ell+j-1$ with $j\ge1$.
Their multiplicities are exactly $d_{\ell,j}$. All other full-label
cells have resulting dimension $\ell+j$ (including $C_0$).
Thus $\Sigma^3 V$ is a wedge in dimensions at least $\ell+3$.
Since $V$ is simply connected, $V$ is $(\ell-1)$-connected by
successive Hurewicz isomorphisms. Similarly $U$ is $(\ell-2)$-connected.

Let $t=\lfloor\ell/10\rfloor$. The unsuspended source and target
sphere dimensions are at most $\ell+t-1$ and $\ell+t$, respectively.
They are within the bijective Freudenthal ranges $2(\ell-2)$ and
$2(\ell-1)$, respectively. Lift the two wedge equivalences, sphere
by sphere, through three suspensions. They are equivalences by
homology and simple connectivity. Their square with $q$ commutes
up to based homotopy because its threefold suspension does, and
suspension on each source sphere into $V$ is injective throughout
this range. This proves the claimed form of $q$ without suspending.

Fix the resulting $s:A\to U$ and the projection $p:V\to A$.
Then $pqs\simeq 1_A$. Furthermore $q$ factors up to based homotopy
through $qs$, via the projection of $U$ to $A$.

## 2. Natural maps

In $X_{H,F}$ collapse the subcomplex $Z$ of matchings whose grid
part belongs to $P$. Every face using a joining edge lies in $Z$,
and $Y_H\cap Z=P*T$. This gives a quotient map
$$
 q_F:X_{H,F}\longrightarrow (U*T)/(P*T)
     \cong V\wedge T^\diamond .
$$
Indeed the join uses a cone on $|T|$ for each point of $U$, with
common base $|T|$. Collapsing $P*T$ also collapses that base.
For the empty realization of $T$ the formula is $U/P$ directly.
The pole from the common base is the basepoint. Inclusion from an
edgeless $H$ takes the other pole to the cone apex.

For a based grid space $W=U,A$, write
$\rho_W:W*T\to W\wedge T^\diamond$ for the quotient collapsing
the join of its basepoint with $T$. This is a based homotopy
equivalence by contractibility of that subcomplex, also for empty
realization of $T$. The maps respect inclusions and
$q_F i=(q\wedge1)\rho_U$. All inverses to natural isomorphisms in
the based homotopy category are natural there. Hence
$$
 s_F=i\,(s*1)\rho_A^{-1},\qquad
 p_F=(p\wedge1)q_F
$$
satisfy $p_Fs_F\simeq1$ naturally. If the joining edges are the
three private leaf edges specified above, $Z$ is contractible by
the same star cover. Now $q_F$ is an equivalence. Since the map $q$
is identity on $A$ and zero on the complement in wedge coordinates,
the map $i$ factors up to homotopy through $s_F$ in this case.
This gives the claimed image equality and proves sharpness.

## 3. Wedge, not just retract

As in §7 put $X=X_{H,F}$ and take $a,c,h,r$ from that proof.
For each fixed $H,F$ the mapping cone $C_{s_F}$ is $c$-connected,
and $A_H$ is $a$-connected. Compress the map $(p_F,\pi)$ into
$A_H\vee C_{s_F}$ where $\pi:X\to C_{s_F}$ is the cone projection.
One can require its restriction along $s_F$ to be the first wedge
inclusion. Indeed work on the mapping cylinder of $s_F$ with the
copy of $A_H$ at the free end. On the cylinder use the homotopy
$p_Fs_F\simeq1$ and the cone nullhomotopy. The dimension needed
is at most $\max(\dim X,\dim A_H+1)$ after cellular approximation.
It is at most $h+r-1<a+c+2$ since
$\ell+\lfloor\ell/10\rfloor+1\le h$. With $H$ edgeless use the
same inequality with $r=0$. Relative cellular compression for the
product-wedge pair is therefore available. The two projections
induce a homology isomorphism from $X$ to the wedge, as in §7.
Simply connectedness gives an equivalence with the prescribed
incoming wedge inclusion, and its first projection is $p_F$.
