# Integral homology in all lengths

**[PROVED, internal review]** See the [review notes](../reviews/first-review.md)
and [coefficient checks](../lemmas/transition-audit.md). This calculation also supplies the input to
the [homotopy classification](homotopy-type.md). The letters for the
chain complexes below are local to these two pages and differ from
those for the six auxiliary graphs in [the support proof](support.md).

**Theorem.** Let $M_n$ be the matching complex of the rectangular grid
$P_3\square P_n$ for $n\ge1$. Its reduced integral homology is free
abelian. Put $\beta_i(n)=\operatorname{rank}\widetilde H_i(M_n;\mathbb Z)$
and use a constant term of one at $n=0$. Then

$$
F(x,t)=1+\sum_{n\ge1}\sum_{j\in\mathbb Z}\beta_{n+j-1}(n)x^nt^j
=\frac{P(x)}{Q_0(x)-t R(x)},
$$

where

$$
\begin{aligned}
L&=(1-x)(1-x^3),\\
P&=L(1+x^2)(2x^8+x^7+x^6-3x^5+3x^4+x^2-2x+1),\\
Q_0&=L^3(1-x-x^3),\\
R&=2x^{10}(1+x+x^2+4x^3+5x^4+3x^5+x^6).
\end{aligned}
$$

In particular, for $j\ge0$ the series for excess $j$ is
$P R^j/Q_0^{j+1}$. Negative excess never occurs.
The proof below uses only integral changes of basis, contractions and
formal power series.

## 1. Appending a column

Use augmented chains graded by matching size. Their degree $q$ homology
is the reduced homology in dimension $q-1$. Use the three bits $1,2,4$
for the top, middle and bottom vertices of the last column. A mask records
the occupied subset. The empty mask is $0$, and $7$ is the full mask.
In mask operations, $\subseteq$ denotes bit inclusion and $H^c=7-H$.

Work with finite based free integral chain complexes whose generators have
masks. The differential, maps and homotopies must carry each generator
to terms labelled by subsets of its mask. Write $X(S)$ for the subcomplex
with labels contained in $S$. Write $X[r]$ for the translation of all
degrees up by $r$ with matrices unchanged, $\overline X$ for reflection
interchanging bits $1,4$, and $J_S$ for a single degree-zero generator
labelled $S$. All equivalences below are chain homotopy equivalences
respecting masks.

The operation $T$ of appending a column has two parts.

1. For the horizontal edges, take a copy of $X(H^c)$ for each subset $H$
   of the three rows. An element $(x,H)$ has label $H$ and degree
   $q+|H|$, where $q=\deg x$. Its differential is

   $$
   d(x,H)=(d_Xx,H)+(-1)^q\partial(x,H).
   $$

   Here $\partial$ deletes one bit of $H$ with alternating signs beginning
   with $+$ in increasing bit order. Each term uses the inclusion of the
   old subcomplex into the next one. Call the resulting complex $Y$.
2. For each vertical edge $V=3,6$, add a copy $v_V y$ for $y\in Y(V^c)$,
   in degree $\deg y+1$ with label $V\cup\operatorname{label}(y)$ and

   $$
   d(v_V y)=y-v_V d y.
   $$

   The vertical edges meet, so there is no term using both.

This is the simplicial differential with the vertical edge first, then
the old matching, then the new horizontals. At the first step $J_7$
forbids all horizontal edges. Thus $T^n J_7$ is the augmented matching
complex in chain form, with the stated size grading.

The construction preserves direct sums and labelled homotopy equivalences.
For the horizontal part lift a map of degree $a$ by acting on $x$ and
keeping $H$ fixed. The terms involving $\partial$ cancel in
$d f-(-1)^a f d$. For the vertical part lift it on a vertical copy by
$v_V y\mapsto(-1)^a v_V f(y)$, which gives the same cancellation.
These rules preserve compositions and identities. They apply to maps of
degree zero and to the homotopies of degree one. Translation by $r$
commutes with $T$ up to the isomorphism multiplying the horizontal copy
indexed by $H$ by $(-1)^{r|H|}$ and extending that isomorphism to the
vertical copies. Reflection commutes as well, with the sign of the
reordering of horizontals.

### The horizontal calculation

Here is a reduction that retains the terms from deleting two horizontal
edges. For every unshifted input state below, each $X(S)$ has free homology in old
degrees $0,1$ only, allowing either group to vanish. In every such
complex choose integral representatives of a homology basis and split
the remaining generators into pairs $\ell,d_X\ell$. These choices exist
by splitting the boundary and homology sequences of free abelian groups.
Write $i$ for the representatives, $\pi$ for projection onto them, and
$h$ for the inverse on boundaries, extended by zero on the representatives
and on the chosen lifts $\ell$. In old degree zero, $h$ chooses a filling
of the boundary part of a chain. On a degree-one chain $u$, projection
is the class of $u-h d_Xu$.

Make these choices separately in each horizontal copy. We can replace
$Y$ by the complex with generators

$$
H_q(X(H^c))\quad\text{in degree }q+|H|\text{ and label }H
$$

and differential

$$
D=(-1)^q\pi\partial i+\pi\partial h\partial i.
\tag{1}
$$

The second term vanishes for $q=1$. All projections, representatives and
fillings refer to the copy at the corresponding stage of the formula.

To prove (1), replace each $d_X\ell$ in the basis by $d\ell$. This is
triangular in $|H|$ and preserves masks in both directions. The span
of the pairs $\ell,d\ell$ now forms a contractible subcomplex $K$.
Quotienting by it is a labelled homotopy equivalence. Indeed in the
graded splitting $K\oplus Z$ the differential has diagonal blocks
$d_K,d_Z$ and upper right block $f$. If $h_K$ contracts the pairs,
the quotient map has chain section $z\mapsto(-h_K fz,z)$. Its composite
with projection is homotopic to the identity by $(k,z)\mapsto(h_K k,0)$
because $d_K f+f d_Z=0$.

In this quotient, each old boundary $d_X\ell$ is replaced by
$-(-1)^{\deg_X\ell}\partial\ell$, and each lift $\ell$ is zero.
Every replacement increases old degree by one. Terms of old degree
at least two consequently disappear after all replacements, since that
range has no representatives. Starting at old degree zero, the first
replacement has positive sign. This proves (1), including its sign.
Apply the vertical construction to this reduced horizontal complex.

### Separating a pair

We will use one elementary splitting criterion. Suppose a subcomplex
$K$ is enlarged by $y$ in degree $m$ with label $S$ and $u$ in degree
$m+1$ with label $7$, with $d y\in K$ and $d u=y+z$, $z\in K$. Assume
$K(S)\to K$ induces an injection on $H_{m-1}$ and a surjection on $H_m$.
Then this enlargement is isomorphic to the direct sum of $K$ and a
pair with differential $u'\mapsto y'$ and the indicated labels.

Indeed $d y=-d z$ bounds in $K$, so there is $a\in K(S)$ with
$d a=d y$. The class of $z+a$ has a cycle representative $b$ in $K(S)$.
Take $w\in K$ with $d w=z+a-b$. Then $y'=y-a+b$ and $u'=u-w$
give the asserted integral basis change. The same argument works for
several pairs at once when all correction terms lie in $K$.

## 2. The transitions

Use the sequences, indexed by $k\ge0$,

$$
s_k=\left\lfloor\frac{2k+2}{3}\right\rfloor,\qquad
b_k=s_k+1,\qquad
c_k=\left\lfloor\frac{2k}{3}\right\rfloor .
$$

We will construct three families $A_k,B_k,C_k$ and three intermediate
complexes $D,E,G$. The equations to prove are

$$
\begin{aligned}
T J_7&=A_0,\\
T A_k&\simeq A_{k+1}[1]\oplus(J_3\oplus J_6)^{\oplus s_k}[2],\\
T J_3&\simeq D\oplus J_6[1],\\
T D&\simeq E[2],\\
T E&\simeq G\oplus J_3[1],\\
T G&\simeq B_0[1]\oplus C_0[2],\\
T B_k&\simeq B_{k+1}[1]\oplus(C_0\oplus\overline C_0)^{\oplus s_k}[2],\\
T C_k&\simeq C_{k+1}[1]\oplus J_7^{\oplus c_k}[2].
\end{aligned}
\tag{2}
$$

Their reflected versions are implicit. Upon forgetting all masks,
$A_k$ and $B_k$ have homology $\mathbb Z^{b_k}$ in degree one,
$G$ has $\mathbb Z$ in degree one, $E$ and $J_S$ have $\mathbb Z$ in
degree zero, and $C_k,D$ are acyclic. There are no further groups.

For $A_k,B_k$ use the common parameters

$$
\lambda=k\bmod 3,\qquad p=\left\lfloor\frac{2k+1}{3}\right\rfloor,
\qquad l=[\lambda=1],\qquad
I=\{1,\ldots,p\}\cup\bigl(\{0\}\text{ if }\lambda=2\bigr).
$$

Thus $|I|=s_k$ and $p+1+[\lambda=2]=b_k$.

## 3. The family $A_k$

In degree zero use $v_0,\dots,v_p$ with label $0$, except that $v_0$
has label $2$ when $\lambda=1$. In degree one use the following list.

| Generator | Indices | Label | Differential |
|---|---|---:|---|
| $\alpha_i$ | $1\le i\le p$ | $3$ | $v_i-v_{i-1}$ |
| $\beta_i$ | $i\in I$ | $5$ | $v_i$ |
| $\gamma_i$ | $1\le i\le p$ | $6$ | $v_{i-1}$ |
| $\mu$ | | $3$ | $v_p$ |
| $\nu$ | | $6$ | $v_p$ |

In degree two use $r_1,\dots,r_p$ with label $7$ and
$d r_i=\alpha_i-\beta_i+\gamma_i$. This includes the case $p=0$.
The two vertical edges alone give exactly $A_0=T J_7$.

Use the fillings of $v_i$ given by

$$
a_i=\mu-\sum_{j=i+1}^p\alpha_j,\qquad
g_i=\begin{cases}\gamma_{i+1}& i<p,\\ \nu&i=p.\end{cases}
$$

Write $M=H_1(A_k)$. The elements

$$
w_i=[g_i-a_i]\quad(0\le i\le p),\qquad
w_{-1}=[\beta_0-a_0]\quad(\lambda=2)
\tag{3}
$$

form an integral basis of $M$. Indeed, eliminate the $\beta_i$ for
$i\ge1$ using $d r_i$, then use the $a_i$ as a basis mapping
isomorphically onto degree zero. The remaining cycles are (3).
This also gives vanishing in every other degree. For every $i\in I$,

$$
[\beta_i-a_i]=w_{i-1}.
\tag{4}
$$

For $i\ge1$ use $a_i-a_{i-1}=\alpha_i$ and $d r_i$.

The restrictions with masks $3$ and $6$ are acyclic, with filling
bases $a_i$ and $g_i$, respectively. In mask $5$ the $\beta_i$ fill
all allowed vertices except $v_0$ when $\lambda=0$. The restrictions
to $0,1,4$ consist of $v_l,\dots,v_p$ only. In mask $2$ all vertices
occur and nothing else does.

By (1) the horizontal reduction has the following basis.

| Degree | Label | Copy |
|---:|---:|---|
| 1 | 0 | $M$ |
| 1 | 2 | $z=v_0$ if $\lambda=0$ |
| 2 | 3 | $a'_i$ for $l\le i\le p$ |
| 2 | 5 | $b'_i$ for $0\le i\le p$ |
| 2 | 6 | $g'_i$ for $l\le i\le p$ |
| 3 | 7 | $r'_i$ for $l\le i\le p$ |

In degrees two and three use the negatives of the representatives
$(v_i,H)$. For projection to $M$ use the filling $a_i$ in the full
complex. When $\lambda=0$, use $w_{-1}=z$ as a convention in the
following display. Then

$$
\begin{aligned}
D a'_i&=w_i-w_{i-1},& D b'_i&=w_i,& D g'_i&=w_{i-1},\\
D r'_i&=a'_i-b'_i+g'_i .
\end{aligned}
\tag{5}
$$

In fact the fillings for horizontal singleton masks $1,2,4$ are
respectively $g_i,\beta_i,a_i$ whenever needed, with filling zero
for the residual $z$ in mask $2$. For a negative pair representative
with horizontal bits $u<v$, the second term of (1) gives the projection
of the filling at $u$ minus the filling at $v$. Formula (4) gives
the first three entries of (5) for $i\ge1$, and also for $i=0$
when $\lambda=2$. For $\lambda=1$, only $b'_0$ occurs at index zero
and it maps to $w_0$. For $\lambda=0$, the first term of (1) gives
$-z$ on $a'_0$ and $+z$ on $g'_0$. The second term gives $w_0$ and
zero there. In degree three, ordinary alternating deletion gives the
last entry of (5).

After a translation down by one, the new vertices in order are

| $\lambda$ | Vertices at the next step | New residue |
|---:|---|---:|
| 0 | $z,w_0,\dots,w_p$ | 1 |
| 1 | $w_0,\dots,w_p$ | 2 |
| 2 | $w_{-1},w_0,\dots,w_p$ | 0 |

Thus (5) is precisely the part of $A_{k+1}$ preceding the two terminal
generators $\mu,\nu$. In the first and third rows the new index for
$i$ in (5) is $i+1$. In the middle row it is $i$.

Each vertical edge adds one generator over every basis vector of $M$,
with differential that vector. Keep the two over $w_p$ as the new
$\mu,\nu$. The generators of $A_{k+1}$ with label $3$ in its degree one
map bijectively as a basis onto the vertex group, and the same holds
for label $6$. From each remaining vertical generator subtract the
combination of the retained generators of the same label having its
differential. No higher differential contains that vertical generator.
This splits off $b_k-1=s_k$ copies each of $J_3[2]$ and $J_6[2]$,
proving the $A_k$ equation.

## 4. The family $B_k$

In degree zero use $v_l,\dots,v_p$ with label $0$. For $\lambda=1$
set $v_0=0$ as a convention. In degree one use the following list.

| Generator | Indices | Label | Differential |
|---|---|---:|---|
| $\alpha_0$ | only if $l=0$ | $1$ | $v_0$ |
| $\alpha_i$ | $1\le i\le p$ | $1$ | $v_i-v_{i-1}$ |
| $\beta_i$ | $i\in I$ | $2$ | $v_i$ |
| $\gamma_i$ | $1\le i\le p+1$ | $4$ except below | $v_{i-1}$ |
| $L_6$ | | $6$ | $v_l$ |
| $R_3$ | | $3$ | $v_p$ |

When $\lambda=1$, the generator $\gamma_1$ has label $5$ and
differential zero. All degree-two generators have label $7$.
Their differentials are

$$
\alpha_i-\beta_i+\gamma_i\quad(1\le i\le p),
\qquad \alpha_l-L_6,\qquad \gamma_{p+1}-R_3 .
\tag{6}
$$

Put $a_i=\sum_{j=l}^i\alpha_j$, $g_i=\gamma_{i+1}$ for $0\le i\le p$,
using $a_0=0$ if $l=1$. Again $M=H_1(B_k)$ has the basis (3)
and identity (4) holds. Eliminate all $\beta_i$ with $i\ge1$, $L_6$
and $R_3$ using (6), then use the basis of fillings
$a_l,\dots,a_p$. This proves the assertion over the integers and
shows that there is no other homology.

We need the maps from the restrictions to $B_k$.

* On mask $3$, the $a_i$ for $i\ge l$ fill the vertices. The remaining
  cycles $\beta_i-a_i$ for $i\in I$ and $R_3-a_p$ map to the basis
  $w_{i-1}$ and $w_p$.
* On mask $6$, the $g_i$ for $i\ge l$ fill the vertices. The remaining
  cycles $\beta_i-g_i$ for $i\in I$ and $L_6-g_l$ map to
  $w_{i-1}-w_i$ and $-w_l$. The consecutive differences and the one
  indicated basis vector form an integral basis.
* On mask $5$, the $a_i$ for $i\ge l$ fill the vertices. The remaining
  cycles $g_i-a_i$ for $0\le i\le p$ map to $w_0,\dots,w_p$.

Thus the first two restrictions give homology isomorphisms, and the
third has image $M'=\langle w_0,\dots,w_p\rangle$ in degree one.
Masks $1,4$ are acyclic. Mask $2$ has only the class of $v_0$ in degree
zero if $\lambda=0$, and is acyclic otherwise. Mask $0$ consists just
of the vertices.

The horizontal reduction from (1) has the following generators.

| Degree | Label | Copy |
|---:|---:|---|
| 1 | 0 | $M$ |
| 2 | 1 | $e_1(M)$ |
| 2 | 2 | $e_2(M')$ |
| 2 | 4 | $e_4(M)$ |
| 2 | 5 | $z=(v_0,5)$ if $\lambda=0$ |
| 3 | 7 | $u_i=(v_i,7)$ for $l\le i\le p$ |

Use the indicated homology inclusions to name the three copies $e_j$,
and take the negative of the old degree-one representative in each.
Then $D e_j(w)=w$. For the copies with horizontal masks $6,5,3$
choose the respective fillings $a_i,\beta_i,g_i$ of $v_i$, with
$\beta_0$ interpreted as the zero filling when the residual $z$ occurs.
For projections onto old degree-one homology at horizontal masks
$1$ and $4$, use fillings $g_i$ and $a_i$ respectively, with one
exception. When $\lambda=0$, fill $v_0$ at horizontal mask $1$ by
$L_6$ in place of $g_0$. This is allowed because $L_6$ lies in
$B_k(6)$ and $d L_6=v_0$. In this case $D z=[a_0-L_6]=0$
by (1) and (6).

For $i\in I$ the resulting differential is

$$
D u_i=e_1(w_i-w_{i-1})-e_2(w_i)+e_4(w_{i-1}).
\tag{7}
$$

Indeed the first deletion at mask $7$ has signs $+,-,+$ at masks
$6,5,3$. The second deletion therefore gives the cycles

$$
\beta_i-g_i,\qquad g_i-a_i,\qquad a_i-\beta_i
$$

at masks $1,2,4$ before the sign change defining the $e_j$. Equations
(3) and (4) give (7). When $\lambda=0$ there is one further differential

$$
D u_0=e_1(w_0)-e_2(w_0)-z .
\tag{8}
$$

The first deletion supplies $-z$. For the second term of (1), the three
chains before projection are $-g_0,g_0-a_0,a_0$. At mask $1$ the
special filling gives $[-g_0+L_6]=-w_0$ in $M$. At mask $2$ the class
is $w_0$, and at mask $4$ projection yields zero. This proves (8).

To identify $B_{k+1}[1]$, order its vertices as follows.

| $\lambda$ | Vertices at the next step | New residue |
|---:|---|---:|
| 0 | $w_0,\dots,w_p$ starting at index $1$ | 1 |
| 1 | $w_0,\dots,w_p$ starting at index $0$ | 2 |
| 2 | $w_{-1},w_0,\dots,w_p$ starting at index $0$ | 0 |

For any new vertex $v'_j$, the new $\alpha$ at the first vertex is
$e_1(v'_j)$ and at later vertices it is $e_1(v'_j-v'_{j-1})$.
Use $\beta'_j=e_2(v'_j)$ where prescribed and
$\gamma'_{j+1}=e_4(v'_j)$. In the first row take $\gamma'_1=-z$.
These are integral bases, since consecutive differences together with
the first vector have determinant one in absolute value. In the last
row $w_{-1}$ is excluded from $M'$ exactly as required for the missing
$\beta'_0$. Now (7) and (8) are the first set of relations in (6),
using index $i$ in the middle row and $i+1$ in the other two.

For every basis vector $w$ of $M$ the vertical edge with mask $6$ adds
a generator $v_6 w$ of label $6$ with differential $w$ and a generator
$v_6 e_1(w)$ of label $7$ with differential $e_1(w)-v_6 w$.
The vertical edge of mask $3$ does the same with $e_4(w)$.
Keep the first pair for mask $6$ and the last for mask $3$.
They supply the missing end generators and relations of (6).
The retained subcomplex is now $K=B_{k+1}[1]$.
For every remaining pair negate the higher generator so that the
coefficient on the lower one is $+1$. The other terms then lie in $K$.
Each such pair separates by the criterion of §1 with $m=2$,
since $K(3)$ and $K(6)$ both map isomorphically on homology to $K$.
Each removed pair is a copy of $C_0[2]$ or its reflection, where $C_0$
is the two-term complex with label $7$ mapping by $1$ to label $3$
in degree zero. There are $b_k-1=s_k$ of each, proving the $B_k$
equation.

## 5. The path family $C_k$

Take $C_0$ as defined at the end of §4. For $k\ge1$ take a path on $k$
vertices, in order, labelled by the first $k$ entries of a cyclic list
with period $1,2,4$. The starting label is $4,1,2$ according as
$k\equiv1,2,0\pmod 3$. Each vertex has degree zero. Each path edge
has degree one, label the union of its endpoint labels, and differential
the difference of its endpoints. Add one degree-one generator of label
$7$ with differential any chosen vertex. The choice of vertex is
immaterial by adding path edges to this generator. Each $C_k$ is acyclic.

For $C_0$, the only nonzero restriction homology occurs at mask $3$.
The horizontal reduction is a single degree-one generator with label
$4$. Its vertical copy with label $7$ gives $C_1[1]$.

For $k\ge1$, the full restriction is acyclic. For any proper mask the
restriction is the path induced by the allowed vertices, with degree-zero
homology freely generated by its connected components. Consequently
the horizontal reduction has only the following terms.

* A singleton horizontal label $a$ gives a degree-one generator for
  each maximal nonempty run avoiding colour $a$.
* A two-bit horizontal mask $H$ gives one degree-two generator for each
  vertex of colour $H^c$. Its differential is a difference of the two
  run generators containing this vertex, one for each bit of $H$.

There are no higher terms in (1). This incidence graph is a path with
$k$ edges in the order of the original vertices. Indeed two successive
old vertices share exactly one run, avoiding the third colour.
No three successive vertices can lie in one run, and nonconsecutive
old vertices share no run. Each edge has two distinct endpoints, and
every run occurs. For $k=1$ the resulting path has labels $1,2$.
For $k\ge2$, if the old word is $q_1,\dots,q_k$, the first new label
is $q_2$, the interior labels are the missing colours of successive
pairs, and the last label is $q_{k-1}$. Thus the start advances by
one place in the cyclic list and the word has length $k+1$, as required.

Each new vertex of colour $1$ or $4$ receives one vertical generator of
label $7$ mapping to it. The number of vertices of colour $2$ in the
new word is $\lceil k/3\rceil$, by the three choices of starting colour.
There is at least one vertical generator. Retain one and subtract it
and suitable path edges from every other one to give those generators
zero differential. This leaves $C_{k+1}[1]$ and
$k-\lceil k/3\rceil=c_k$ copies of $J_7[2]$, as claimed.

## 6. The finite transitions

Define $D,E,G$ by the following lists. When only one generator of a
given label occurs in a list, its subscript denotes its label.

* $D$ has a degree-zero point $x_0$, two degree-one generators $e_4,e_3$
  mapping to $x_0$, and a degree-two generator with label $7$ mapping
  to $e_4-e_3$.
* $E$ has degree-zero generators $x_5,x_6$ and one degree-one generator
  with label $7$ mapping to $x_6-x_5$.
* $G$ has a degree-zero point $x_0$, three degree-one generators
  $e_1,e_2,e_6$ mapping to $x_0$, and a degree-two generator with label
  $7$ mapping to $e_1-e_6$.

The ordinary homologies stated in §2 follow immediately from the lists.
We check each remaining transition.

1. For $J_3$ the horizontal complex has $x_0$ and $e_4$ mapping to it.
   The vertical with mask $3$ completes $D$. The other vertical adds a
   generator with label $6$ mapping to $x_0$. Subtract $e_4$ to split
   off $J_6[1]$.
2. The restriction $D(S)$ is acyclic if $S$ contains $4$ or contains
   both bits of $3$. Otherwise it consists of the point alone. The
   horizontal reduction therefore has labels $5,6,7$ with differential
   $7\mapsto 6-5$ in the notation of the labels. No vertical copy is
   allowed. This gives $E[2]$.
3. The only nonzero restriction homologies of $E$ are a single
   degree-zero class each in masks $7,5,6$, with inclusions inducing
   isomorphisms into the full complex. The horizontal reduction gives
   $x_0,e_1,e_2$. The vertical with mask $6$ completes $G$.
   The vertical with mask $3$ gives a further generator mapping to $x_0$,
   from which one can subtract $e_1$ to split off $J_3[1]$.
4. For $G$ the degree-one homology of the full complex is generated by
   $[e_1-e_2]=[e_6-e_2]$. Masks $3,6$ each give a copy mapping
   isomorphically onto it. Masks $4,0$ give one degree-zero class
   each, and the remaining masks are acyclic. The horizontal reduction
   has a degree-one generator in label $0$, two degree-two generators
   of labels $1,4$ mapping to it after sign choices, one more degree-two
   generator $y$ of label $3$, and a degree-three generator $u$ of
   label $7$. The coefficient of $y$ in $D u$ is $+1$ from the deletion
   of bit $4$. Both vertical edges together with the generators of labels
   $0,1,4$ give $K=B_0[1]$. Since $K(3)\to K$ is a homology isomorphism,
   the pair $u,y$ separates by §1 as $C_0[2]$. This accounts for any
   second-order terms on $u$ or $y$ without assuming they vanish.

This proves (2). In particular it gives an integral direct sum
description at every length by induction, proving freeness.

## 7. Summing the transitions

For any state $X$ put

$$
h(X;t)=\sum_q\operatorname{rank} H_q(X)\,t^q,\qquad
\Phi_X=\sum_{m\ge0}(x/t)^m h(T^m X;t).
$$

These are formal series in $x$ with Laurent polynomial coefficients
in $t$. A shift by $r$ multiplies $\Phi_X$ by $t^r$, and reflection
does not change it. We have $\Phi_X=h(X;t)+(x/t)\Phi_{TX}$, and the
chosen grading gives $F=\Phi_{J_7}$. Use $s,b,c$ for the ordinary
generating functions of $s_k,b_k,c_k$. Their first differences give

$$
s=\frac{x+x^2}{L},\qquad b=s+\frac{1}{1-x},\qquad c=xs.
$$

Writing $U=\Phi_{J_3}$ and $C=\Phi_{C_0}$, the three infinite families
in (2) yield

$$
\Phi_{A_0}=tb+2xtsU,\qquad
\Phi_{B_0}=tb+2xtsC,\qquad
C=xtcF.
$$

The finite transitions give

$$
\begin{aligned}
F&=1+(x/t)\Phi_{A_0},\\
U&=1+xU+(x/t)\Phi_D,\\
\Phi_D&=xt\Phi_E,\\
\Phi_E&=1+xU+(x/t)\Phi_G,\\
\Phi_G&=t+x\Phi_{B_0}+xtC .
\end{aligned}
$$

Thus

$$
F=1+xb+2x^2sU,\qquad
(1-x-x^3)U=1+x^2+x^3+x^4\bigl(b+(1+2xs)C\bigr).
$$

Substituting $C=xtcF$ and clearing $L^3$ gives the displayed theorem.
Explicitly the numerator and the coefficient of $-t$ in the denominator
are respectively

$$
\begin{aligned}
P&=L^3\bigl((1+xb)(1-x-x^3)+2x^2s(1+x^2+x^3+x^4b)\bigr),\\
R&=2x^7L^3sc(1+2xs).
\end{aligned}
$$

All transitions have been verified uniformly over the integers.
No initial segment of the Betti sequence is used as a recurrence
hypothesis.

### Reproduction

The [polynomial checker](../../experiments/verification/check_graded_series.py)
clears the denominators, verifies the specialization at $t=-1$, expands
the direct sum rules, and compares all ranks with the integral calculation
through length 150. The finite part of this check can detect transcription
errors. It is independent of the proof that the transitions hold for all
indices.
