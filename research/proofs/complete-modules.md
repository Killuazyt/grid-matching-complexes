# The symmetric group action in bottom degree

**[PROVED, internal review]** We give an elementary module calculation
for the [bottom homology theorem](complete-bottom.md). It needs neither a
classification of simple modules nor a semisimplicity assumption. All
arguments work over any field $F$ of characteristic three. In particular,
the simplicity assertions below are absolute.

Let $n=|V|\ge12$, $\nu_n=\lceil(n-4)/3\rceil$, and put

$$
B(V)=\operatorname{sgn}_V\otimes
          \widetilde H_{\nu_n}(M(K_V);F).
$$

The sign twist removes the determinant appearing in the flow coordinates.
To recover matching homology, twist the following descriptions by sign
once more. All modules and maps are for the full permutation group $S_V$.

* If $n\equiv1\pmod3$ then $B(V)$ is the trivial line, by Bouc's
  theorem and the triple-product generators.
* If $n\equiv2\pmod3$ then

  $$
  B(V)\cong S^{(n-2,1,1)}\oplus S^{(n-4,2,1,1)}.
  $$

  Both Specht modules are simple.
* If $n\equiv0\pmod3$ then $B(V)$ is indecomposable and has exactly
  five submodules. Write $A=\ker(F^V\xrightarrow{\sum} F)$,
  $\mathbf1$ for the all-ones vector, and $U=A/F\mathbf1$.
  Its unique minimal nonzero submodule $E$ is isomorphic to $U$,
  and

  $$
  B(V)/E\cong \bigwedge^2 U\oplus F,
  $$

  where the two summands are simple and nonisomorphic. The two
  maximal proper submodules are described explicitly below.

In the 14-point case this describes only the mod-three group.
[Karasuma's Corollary 3.3(2)](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=10)
concerns the 5-primary part.

## 1. Edge flows

Regard $[a,b]$ as $e_a\wedge e_b$ in $\bigwedge^2 F^V$.
Use the pairing on graph flows that sums the products on one
orientation of each edge. It is independent of the orientation.
Write $Z$ for the circulation space and $Y$ for the gradients
$g(a,b)=u_a-u_b$. The orthogonal complement of $Z$ consists precisely
of gradients. Indeed vanishing around each triangle gives
$g(a,b)=g(a,o)-g(b,o)$ by fixing a vertex $o$. Also
$Z=\bigwedge^2 A$, since triangles are
$(e_a-e_c)\wedge(e_b-e_c)$ and span both spaces.

For any flow $g$ take the signed sum of its translates under all
permutations of a chosen triple $a,b,c$. The result is

$$
2\langle g,T_{abc}\rangle T_{abc}.
\tag{1}
$$

Edges using fewer than two of the three points cancel by transposing
two unused points. Each oriented contribution on the triangle occurs
twice after the edge signs are included. Thus any submodule of the
edge space containing a nongradient contains every triangle and hence
all of $Z$.

The divergence of the gradient of $u$ is $n u_a-\sum_i u_i$ at $a$.
If $3\nmid n$, the only gradient in $Z$ is zero, so (1) proves that
$Z$ is simple. Its Specht description in all characteristics under
consideration is given below.

If $3\mid n$, the space $W_1$ in the bottom theorem is $Z+Y$.
All gradients have constant divergence and some have divergence one.
The intersection $E=Z\cap Y$ consists of gradients of vectors in $A$,
so $E\cong U$. In exterior coordinates $Y=\mathbf1\wedge F^V$ and
$E=\mathbf1\wedge A$. Therefore $Z/E=\bigwedge^2 U$. Every nonzero
submodule of $Y$ contains $E$. Given a nonconstant potential, subtract
its translate by a transposition of two unequal values. This produces
the gradient of a nonzero multiple of $e_a-e_b$, whose translates
span $E$.

It follows from (1) that a submodule of $W_1$ either lies in $Y$
or contains $Z$. The former possibilities are $0,E,Y$ because
$Y/E$ is a line, and the latter are $Z,W_1$ because $W_1/Z$ is a
line. This proves the five-element lattice assertion. In particular
$Z/E$ is simple, $E$ is the unique simple submodule, and the module
is indecomposable. There is no equivariant section of the constant
divergence map to $F$. A permutation-invariant flow vanishes on
each edge by transposing its endpoints.

## 2. A section of row divergence

Suppose $n\equiv2\pmod3$. In the notation of the bottom theorem
there is a short exact sequence

$$
0\longrightarrow D(V)\longrightarrow W_2(V)
  \xrightarrow{\ \mu\ } Z\longrightarrow 0 ,
$$

with $D(V)$ the skew 2-cycles. For $g\in Z$ define on disjoint edges

$$
s(g)(uv,ab)=-g(u,a)+g(u,b)+g(v,a)-g(v,b),
$$

where a pair of letters in an array argument denotes a directed
edge. Set the entry to zero when the two edges intersect. This is
equivariant and has the required antisymmetries. Its row divergence at
$w$ off $uv$ is

$$
-(n-2)(g(u,w)-g(v,w))-2g(u,v)=g(u,v).
$$

Indeed in the sum over $x\notin\{u,v\}$ the term $x=w$ gives zero by
the formula, and $\sum_{x\ne u,v} g(u,x)=-g(u,v)$. The last equality
uses both $n\equiv2$ and characteristic three. Hence $s$ is a
section and $W_2(V)\cong D(V)\oplus Z$.

## 3. Simplicity of the skew 2-cycles

Continue to assume $n\equiv2\pmod3$. We prove simplicity directly. For $A_4$ an ordered list of four
vertices and $B_2=(b_1,b_2)$ a disjoint pair, define $p_{A_4,B_2}$
on disjoint directed edges by

$$
 p_{A_4,B_2}(xy,zb_i)=(-1)^i\operatorname{sgn}_{A_4}(x,y,z,w),
 \qquad \{x,y,z,w\}=A_4.
\tag{2}
$$

Extend by reversal and skew signs, with all other entries zero.
Here $\operatorname{sgn}_{A_4}$ is relative to the specified order.
For a first edge in $A_4$ the row sums cancel over the two choices
of $i$ or over the two choices of the third vertex of $A_4$. For an
edge between $A_4$ and $B_2$ the row is a signed triangle. Thus
$p_{A_4,B_2}\in D(V)$.

Pair arrays by summing products over unordered pairs of disjoint
edges, choosing both orientations and the order once in each term.
As with edge flows the choices have no effect. We claim that any
$d\in D(V)$ orthogonal to all the arrays (2) is zero.

For $b\in V$ put, on triples in $V-\{b\}$,

$$
h_b(x,y,z)=d(xy,zb)+d(yz,xb)+d(zx,yb).
$$

This is alternating. Summing over $z$ gives zero. The first term
sums to zero by the row divergence at $b$, and the other two by
column divergence at $y$ and $x$. In simplicial notation this is
$\partial h_b=0$, using the standard orthonormal basis of oriented
simplices with one orientation each.

Let $\delta$ denote simplicial coboundary here. Orthogonality to
$p_{A_4,(b_1,b_2)}$ says that $(\delta h_{b_1})(A_4)$ and
$(\delta h_{b_2})(A_4)$ agree. Indeed, group the pairing by the unused
vertex $w$ of $A_4$. The three possible pure edges on the other three
vertices give the three summands of $h_{b_i}$. Moving $w$ to the last
place gives the alternating sign of the tetrahedron boundary up to a
common minus sign.

Sum $(\delta h_b)(A_4)$ over $b$ outside $A_4$. On each triple of
$A_4$, summing $h_b$ over all $b$ off that triple gives zero by row
divergence. The sum over $b$ outside $A_4$ therefore yields the
negative of the term with $b$ equal to the omitted fourth point.
The alternating sum of these four omitted terms is zero. In fact,
for every partition of $A_4$ into two edges, interchanging the
edges preserves the vertex permutation sign and negates the array
entry. Each choice of which edge is second occurs twice, with the
same sign after orienting the edges. Hence
$(n-4)(\delta h_b)(A_4)=0$. As $3\nmid n-4$, this gives $\delta h_b=0$.

The full simplex on $V-\{b\}$ satisfies
$\partial\delta+\delta\partial=(n-1)I$ in this degree. In the
alternating description, insertion and deletion of different points
cancel in pairs, and each point contributes once to the diagonal.
Since $3\nmid n-1$, we get $h_b=0$. Finally,

$$
 h_b(x,y,z)-h_z(x,y,b)=2d(xy,zb)
$$

by skew symmetry, proving the claim.

It follows by finite-dimensional duality that the span of the arrays
(2) is all of $D(V)$. Indeed pairing with their span is injective on
$D(V)$ and that span is contained in $D(V)$. For any nonzero $d$ choose
a nonzero pairing. The alternating sum of the translates of $d$ by
$S_{A_4}\times S_{B_2}$ equals

$$
 2\langle d,p_{A_4,B_2}\rangle p_{A_4,B_2}.
\tag{3}
$$

Terms using fewer than three points of $A_4$ or no point of $B_2$
cancel by a transposition of unused points. The remaining positions
are a single orbit on the unsigned coordinates. The stabilizer of
a position has order two, generated by reversing the pure edge inside
$A_4$. Its permutation sign is cancelled by the reversal sign. Since
(2) is alternating under both groups, this gives (3) at each position.
There is no division by the order of the group. Any nonzero submodule
therefore contains a nonzero array (2), all its translates and thus
all of $D(V)$.

## 4. Identification with Specht modules

Recall that the permutation module of shape $\lambda$ has basis the
row tabloids, which specify the sets of entries in each row of a
tableau. The signed sum of a tabloid over permutations within the
columns is its polytabloid. The Specht module $S^\lambda$ is the span
of these polytabloids. These definitions fix the convention between
Specht modules and their duals.

For shape $(n-2,1,1)$ put the coefficient $g(c,d)$ at the tabloid
with last two rows $c,d$. This equivariant injection takes each
oriented triangle to the polytabloid with that first column, up to
sign. Hence $Z\cong S^{(n-2,1,1)}$.

For shape $(n-4,2,1,1)$ use the map to the permutation module
specified by the coefficient

$$
 d(ac,bd)+d(bc,ad)
$$

at the tabloid whose second, third and fourth rows are
$\{a,b\},\{c\},\{d\}$. This is symmetric in $a,b$ and equivariant.
For the array (2), the image is twice the polytabloid with first
column $A_4$ and second column $B_2$. To see this, the last three
rows of any nonzero term must use three points of $A_4$ and one of
$B_2$. If both second-row entries lie in $A_4$ their transposition
fixes the tabloid and negates the coefficient. Thus a nonzero term
has one second-row entry from each column. All such tabloids are
obtained by the column permutations, with trivial stabilizer there.
For $A_4=(x,a,c,d)$ and $B_2=(y,b)$ the two summands are each $+1$.
The remaining signs follow by alternation.

The image therefore equals the Specht module by the spanning statement
in §3. The map is nonzero and its source is simple, so it is injective.
This proves the claimed descriptions. $\square$
