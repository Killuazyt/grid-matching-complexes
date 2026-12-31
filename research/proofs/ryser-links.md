# Higher uniformity and whole-part links

**[REFUTED] Both proposed implications in general. [PROVED, internal
review]** See [Haxell, Narins and Szabó, §5](https://arxiv.org/pdf/1401.0169v3#page=24)
and their [Definition 1.3 and Theorem 1.4](https://arxiv.org/pdf/1401.0169v3#page=4).

For a finite $(r+1)$-partite $(r+1)$-uniform hypergraph $K$, a
whole-part link deletes one specified part from all edges, keeping
multiplicities. Write $\nu$ for matching number and $\tau$ for minimum
vertex cover size. Call $K$ Ryser-extremal if $\tau(K)=r\nu(K)$.
Call an $r$-uniform $H$ tight if
$\operatorname{conn} M(H)=\nu(H)/r-2$. We consider the analogues
for $r>2$ of the two directions valid at $r=2$.

## 1. A tight partite hypergraph need not be a link

For **every** $r\ge3$ take $r$ disjoint edges $F_1,\ldots,F_r$ of
size $r$ with one vertex each in each of $r$ parts. Add just one
edge $e$ through the vertex of $F_i$ in part $i$ for every $i$.
Then $\nu(H)=r$ and $M(H)$ is a simplex and an isolated point,
so $H$ is tight.

If it were a whole-part link, the $r$ vertices of $e$ would cover
$K$. Extremality would force $\nu(K)=1$. Every pair of lifts of
distinct $F_i$ must intersect in the deleted part. Thus all lifts
of all $F_i$ use a single common vertex, even if multiple lifts are
allowed. This vertex together with any vertex of $e$ covers $K$.
This contradicts $\tau(K)=r$. The argument also works if repeated
link edges are merged.

## 2. An extremal hypergraph can have no tight whole-part link

For every prime power $q\ge3$ put $r=q$. Take the affine plane
$\mathbb F_q^2$. The $q+1$ parts are the parallel classes of
lines. The vertices are lines and an edge consists of the $q+1$
lines through a point. Retain the edges for all points except

$$
 D=\{(x,x^2):x\in\mathbb F_q\}.
$$

Call this hypergraph $K_0$. It is intersecting, since two points
determine a line. One parallel class covers its edges. A cover by
$q-1$ lines would need to cover $q(q-1)$ retained points. Every
line would have to avoid $D$, and the lines would have to be
pairwise disjoint. They would be parallel and the omitted line
of that class would equal $D$. This is impossible since every
vertical line meets $D$ once and every other line at most twice.
Hence $\tau(K_0)=q=q\nu(K_0)$.

After a part is deleted, two retained points yield disjoint
edges exactly when they lie on one line of the deleted class.
The resulting matching complex is a disjoint union of $q$
nonempty simplices, one per such line. For the vertical class
the link matching number is $q-1$. In slope $t$ the deleted
points have intercepts
$x^2-tx$. When $t\ne0$ the inputs $0,t$ have equal intercept.
For $t=0$ in odd characteristic use $1,-1$. In characteristic
two the horizontal class is exceptional too, since squaring is a
bijection. In full generality put $a$ equal to the number of
parallel classes in which every line meets $D$ once. Thus $a=1$
in odd characteristic and $a=2$ in characteristic two. Outside
these classes some line avoids $D$. Each whole-part link has
connectivity $-1$, and the vertical link is already a counterexample.

**All parts, with divisible matching numbers.** To remove the dependence
on a choice of part and on rounding, take $q$ copies of each of the
$q+1$ cyclic relabellings of the parts of $K_0$, with distinct
vertices across copies. Their disjoint union $K$ has $m=q(q+1)$
components of this form and $\tau(K)=qm=q\nu(K)$. For any part,
exactly $aq$ copies have the smaller link matching number. Its
whole-part link $H$ therefore satisfies

$$
 \nu(H)=qm-aq=q(m-a),\qquad
 M(H)\simeq\bigvee^{(q-1)^m} S^{m-1}.
$$

The equivalence follows by joining $m$ copies of a space homotopy
equivalent to $q$ discrete points. In particular its connectivity
$m-2$ strictly exceeds $\nu(H)/q-2=m-a-2$ for **every** part.
The constructions address the proposed equivalence and impose
no restriction on the validity of Ryser's conjecture itself.
