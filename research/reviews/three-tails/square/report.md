# Natural retractions of the actual image in degree n

Internal AI review of the two proposed obstructions. I used the chain conventions in
**paper/chains.tex**, the first state in **paper/states.tex**, the extension in
**paper/exterior.tex**, and the scope statements in **paper/patterns.tex** and
**paper/continuations.tex**. These files are identical at
4b80ea697aad8a39ab4fb1fac03e420e94b2868f and
156c55368f614fc8b61239b65f9d7d3107f88496. The arguments below include an independent
proof directly on the original graph. They do not claim human review or priority.

## Verdict and quantifiers

[PROOF-CANDIDATE] Both proposed obstructions work, subject to the distinction about
injectivity below. The length-one exception for the fixed four-cycle is genuine.
For a fixed nonzero abelian coefficient group $K$, write

$$
 Y_H=M(G_n)*M(H),\qquad X_{H,F}=M(G_n\sqcup H+F),\qquad
 I_{H,F}=\operatorname{im}\big(\widetilde H_n(Y_H;K)\to
              \widetilde H_n(X_{H,F};K)\big).
$$

Here $G_n=P_3\square P_n$ with open boundaries. Only edges joining the final
column to $H$ occur in $F$. All maps are inclusions fixing the grid. Retractions
are additive maps onto $I$ restricting to the identity there, natural for these
inclusions. The conclusions apply in particular to linear retractions over fields.

| Diagram | Length | Natural retraction |
|---|---:|---|
| Both $H$ and $F$ may vary | $n\ge 1$ | No, already with one fixed two-edge $F$ and three choices of $H$ |
| $H=C_4$ fixed, all $F$ | $n\ge 2$ | No, already with three choices of $F$ |
| $H=C_4$ fixed, all $F$ | $n=1$ | Yes exactly when $3K=0$ |

The first two negative results only require two arrows with common source. The
last row uses a larger diagram. For $K=\mathbb Z$ every entry is negative.
For a field the last row is positive precisely in characteristic three.
The zero group always has the trivial retraction.

**Scope.** The theorems on a common retained summand are compatible with these
conclusions. A natural retraction onto the entire varying image is stronger.
The fixed four-cycle is one specified tail. The result does not classify every
individual tail or every smaller subcategory. A single fixed tail giving failure
for all $n$ and all nonzero coefficients is $C_4$ with two additional isolates.
For $n\ge2$ ignore the isolates. For $n=1$ join the middle row to one isolate,
then add either outer row to the second isolate. The grid cycle $V-U$ decomposes
as $(V-g)+(g-U)$ with $g$ the middle join. The two terms die in opposite branches
and the old class survives in both, as seen from the two components of each
resulting grid matching complex. Joining the whole diagram with $M(C_4)\simeq S^0$
shifts this argument by one in reduced homology.

**Convention.** Juxtaposition of oriented matching chains means the signed join.
The empty face has size zero. A size-$q$ chain represents simplicial dimension
$q-1$. Deletion starts with sign $+$ and
$\partial(xy)=(\partial x)y+(-1)^{|x|}x\,\partial y$ for homogeneous chains.
Only valid matching products occur in chain formulas. Cochains below use a
separate exterior algebra convention explicitly stated in Section 4.

## 1. Varying H with two fixed joining edges

Use five exterior vertices $z,x,y,w,u$ throughout. The central edges are
$a=zx,b=zy$. The two branches add $yu$ and $xu$ respectively. The fixed joining
edges are $f=(1,w)$ and $g=(4,z)$, with row bits from top to bottom $1,2,4$.
Let $U_i,V_i$ be the top and bottom verticals in column $i$. Put
$B=\prod_{i<n}(V_i-U_i)$, $T=U_n$, $D=V_n$ and $v=(T-f)B$.
The empty product is the augmented empty face. Changing the order of whole
factors or reversing all vertical differences only changes harmless signs.

The old cycle $z_0=(a-b)(T-D)B$ satisfies

$$
 (a-g)v+(g-b)v-z_0 = \partial\big((a-b)DfB\big).
$$

The products are legal because $D$ avoids row 1 and $T$ avoids row 4.
The edge $yu$ cones off $(a-g)v$. The edge $xu$ cones off $(g-b)v$.
The old class is primitive. Take the alternating vertical matching ending
in $T$ and adjoin $b$ in the first branch, $a$ in the second. These matchings
are maximal in the respective branches. Their uncovered grid vertices
alternate between the outer rows. The selected tail edge blocks $g$, both
old tail choices as additional edges, and the new branch edge. The last
vertical blocks $f$. Each indicator is therefore a cocycle pairing to $\pm1$
with $z_0$.

Both branch maps are injective on the **actual central image**. Let $Z$ be the
common subcomplex with $a,b,f$ and all the grid edges. In the first branch send
both $g$ and $yu$ to $a$, fixing $Z$. In the second send both $g$ and $xu$
to $b$, fixing $Z$. These are simplicial maps. The two identified vertices
may occur together, which is allowed. All other adjacent vertices remain
compatible with the image vertex. The central source map factors through
$Z$. A class represented in $Z$ which becomes zero in either branch was
already zero in $Z$, hence zero at the center. Naturality would therefore
send each of the two summands of the displayed decomposition to zero at
the center, contradicting the retraction on $[z_0]$. For coefficients $K$,
multiply all chains by any fixed nonzero element of $K$.

**Necessary correction to a stronger reading.** Injectivity from the full
unattached source into the center or the branches is false in general.
At $n=3$ the translated summand $J_6[3]$ occurs in the grid. Its generator
avoids the top row. Its join with $a-b$ bounds by coning with $f$. What is
used above is injectivity after forming the central image. Even the single
alternating coordinate would suffice.

## 2. The fixed four-cycle and the pair identities

Write the parts as $\{p,q\},\{r,s\}$ and set

$$
 a=pr,\quad b=ps,\quad c=qr,\quad d=qs.
$$

The tail matching complex consists of two intervals $[a,d]$ and $[b,c]$.
Start with $g=(2,p)$ and $h=(4,q)$, then add $f=(1,r)$ or $f=(1,s)$.
Abbreviate $(e_1,e_2,e_4)=(f,g,h)$. Whenever $\partial t_j=v$ and $v$ is a
cycle avoiding the three joining rows, put

$$
 L_{jk}=t_j-t_k,\qquad x_{jk}=e_jt_j-e_kt_k-e_je_kv .
$$

For $n\ge2$ each $t_j$ avoids its own joining row. At length one the special
choice $t_2=gv$ requires omitting the repeated product $e_2t_2$. Its
formal differential $t_2-e_2v$ is zero. In both cases signed deletion gives

$$
 \partial x_{jk}=L_{jk},\qquad
 x_{24}=x_{14}-x_{12}-\partial(fghv).
$$

If $z$ is a tail edge compatible with $x_{jk}$, then
$x_{jk}-zL_{jk}=\partial(zx_{jk})$.
The edges available for $(x_{14},x_{12})$ are respectively $(b,d)$ in the
$r$ branch and $(a,c)$ in the $s$ branch. For $n\ge2$ set
$y=x_{24}-aL_{24}$. The precise branch equalities are

$$
\begin{aligned}
 y-(b-a)L_{14}
   &=\partial\big(bx_{14}-dx_{12}-fghv+daL_{12}\big) &&(r),\\
 y-(a-b)L_{12}
   &=\partial\big(ax_{14}-cx_{12}-fghv+cbL_{12}\big) &&(s).
\end{aligned}
$$

Thus a natural retraction would send the central class of $y$ to an old
class whose two branch images equal the two displayed old classes.
It suffices to find branch cocycles agreeing on all old chains and taking
value one on their difference

$$
 \Delta=(b-a)(L_{14}+L_{12}).
$$

Indeed the two evaluations on any candidate old lift must agree. The difference
of the required evaluations would be one. Over $K$ this gives a contradiction
by using any nonzero coefficient in the cycle.

## 3. Audit of the proposed proof through the labelled states

This argument needs only the labelled chain equivalences and their natural
extension. The realization theorem for lengths at least four plays no role.
Fix the equivalence for the grid once. Apply the extension on each exterior
matching with compatible edge orders. The direct sum decomposition is then
natural simultaneously for the unattached sources, targets and their maps.
In particular, after passing to images, a retraction on the full diagram
would give one on any fixed summand by inclusion and projection. No arbitrary
retraction has to preserve summands by itself.

The path staying in the $A$ family gives $A_{n-1}[n-1]$. For $n\ge2$ the index
$i=1$ exists in every residue. The label of $v_1$ is zero. The fillings
$t_1=g_1$, $t_2=\beta_1$, $t_4=a_1$ have supports in masks $6,5,3$.
The relations from **states.tex** give $[L_{14}]=w_1$ and
$[L_{12}]=w_1-w_0$. Thus the difference on the old summand is
$(b-a)(2w_1-w_0)$. Its coefficient at $w_0$ is a unit in every characteristic.

Here is a precise proof of the asserted injectivity on this summand. Discard
the translation by $n-1$, so the homology under consideration has size degree
two. In the relative complex modulo all faces with no joins, let $R_j$ use
at most $j$ joining edges. For a choice $J$ of exactly $j$ joins the layer is
the tensor product of the augmented chains of the tail with their exterior
endpoints removed and the state restricted to the remaining rows, raised
by $j$. This follows directly by deleting edges other than joining edges.
Permutation of the factors only changes standard orientation signs.

* In $R_1$ each remaining tail is a two-edge path with matching complex $S^0$.
  The state restrictions at masks $6,3$ are acyclic. At $5$ homology can
  occur only in degree zero. Hence $R_1$ has homology only possibly in degree two.
* In $R_2/R_1$ the choices $12,14$ leave a single tail edge and give contractible
  augmented chain factors. The choice $24$ leaves no tail edges and contributes
  the degree-zero vertex group of $A_{n-1}(1)$ shifted to degree two.
* In $R_3/R_2$ the state is $A_{n-1}(0)$ in degree three after shifting.
  The composite
  $$
    H_3(R_3/R_2)\longrightarrow H_2(R_2)
      \longrightarrow H_2(R_2/R_1)
  $$
  has $24$ component the identity up to sign, by deletion of $f$.
  Indeed $A_{n-1}(0)=A_{n-1}(1)$, including in residue one.

The first two layers give $H_3(R_2)=0$. The displayed composite forces
$H_3(R_3)=0$. The long exact sequence now gives injectivity of the old size-two
homology into both branches. The same proof works for $A_0$, also after
exchanging rows 1 and 4 with $A_0(4)=A_0(0)$. All the split layer calculations and
the final identity survive tensoring by any coefficient group. This proves
exactly the needed injectivity. It makes no assertion for other terminal states.

## 4. Independent proof for all n at least two, on the original grid

This section supplies a second proof and an explicit detector, independent of
all labelled reductions.

### Raw chains

Let $U',V'$ denote the penultimate verticals and $U,V$ the final ones. Write
$H,M,L$ for the upper, middle and lower horizontals from the penultimate
to the final column. Here $H$ is a single horizontal edge. Set

$$
 B=\prod_{i=1}^{n-2}(V_i-U_i),\qquad v=(V'-U')B,\qquad
 t_1=Vv,\quad t_4=Uv,\quad t_2=(U'L+LH+HV')B .
$$

The three terms in parentheses give a path from $U'$ to $V'$ in the matching
complex. This verifies all the hypotheses in Section 2.

### A grid cochain recurrence

Use the exterior algebra on graph edges modulo monomials containing incompatible
pairs. A degree-$k$ monomial is the basis cochain on its oriented size-$k$
matching. The coboundary is left multiplication by the sum of graph edges.
Right multiplication differs only by $(-1)^k$ and tests closedness equally
well. Write $\Omega$ for the sum of grid edges. A restriction avoiding rows
$J$ drops every term meeting a final vertex in $J$. All restrictions commute
with the product when applied to both factors.

The symbols $P,R,Q,A,D$ below are raw cochains, unrelated to the paper's
state names and series. At one column take $P=1$, $R=Q=A=0$. At every length
put $D=PV$. Use primes for the shorter prefix. For $n\ge2$ define

$$
 \begin{aligned}
 P&=P'(V'+H), & R&=A'+P'M, & Q&=A'+R'H,\\
 A&=QV+P'(H+M)L .
 \end{aligned}
$$

The degrees of $P,R,Q$ are $n-1$ and those of $A,D$ are $n$. The following
identities hold. A subscript here names the rows **avoided**. The state
tables in the paper record which rows remain.

$$
 \begin{gathered}
 A\Omega=D\Omega=0,\qquad A_{\{4\}}=0,\\
 (P\Omega)_{\{2\}}=A_{\{2\}},\qquad
 (P\Omega)_{\{1\}}=D_{\{1\}},\qquad
 (R\Omega)_{\{1\}}=A_{\{1\}},\qquad
 (Q\Omega)_{\{2,4\}}=0 .
 \end{gathered}
$$

At one column these follow from $U,V$ being incompatible. For the induction
write $\Omega=\Omega'+U+V+H+M+L$. Every term of $A$ uses the last bottom
vertex. On avoiding row 1, $P$ reduces to $D'$ and
$P\Omega$ reduces to $D'V$ because $D'\Omega'=D'M=D'L=0$.
On avoiding row 2, the value of $P\Omega$ is

$$
 (D'-P'\Omega')H+P'HL=P'HL.
$$

The first term vanishes by the shorter restriction avoiding the top row.
On avoiding row 1, the value of $R\Omega$ is

$$
 A'V+(A'-P'\Omega')M+P'ML=A'V+P'ML.
$$

Here $A'L=0$ and the shorter middle-row identity applies. On avoiding 2 and 4
the value of $Q\Omega$ is $(A'-R'\Omega')H=0$. Multiplication by $V$
requires avoidance of 2 and 4. It follows that $D\Omega=(QV)\Omega=0$.
Finally

$$
 \big(P'(H+M)L\big)\Omega=P'\Omega'(H+M)L=0 .
$$

The terms involving new edges cancel or are prohibited. For the factor
$HL$ the shorter top-row identity reduces $P'\Omega'$ to $D'$, which
uses the bottom vertex. For $ML$ the middle-row identity reduces it to
$A'$, with the same bottom obstruction. This completes the induction.

### Two compatible branch cocycles

With $\epsilon=(-1)^{n+1}$ set

$$
\begin{aligned}
 C_r&=(b+c)A+\epsilon\big(cgP+bfR+hfR-ghQ\big),\\
 C_s&=(b+c)A+\epsilon\big(cgP+cfR-gf(P-R)-gh(P-Q)\big).
\end{aligned}
$$

Use $f=(1,r)$ in $C_r$ and $f=(1,s)$ in $C_s$. Both restrict on the old
source to $(b+c)A$. For clarity, check right multiplication by the sum of
all edges. Put $z=b$ in the first branch and $z=c$ in the second.
The old term contributes $(-1)^n(cg+zf)A$. This cancels the product of
$\epsilon(cgP+zfR)$ with the grid sum. Its product with exterior edges
contributes $bfhR$ and $cgf(P-R)$ respectively.

The remaining two terms in each branch give zero against the grid sum by the
displayed restriction identities. Their products against exterior edges are

$$
 \begin{aligned}
   &bhfR+hfgR-ghfQ &&(r),\\
   &-cgf(P-R)-gfh(P-R)-ghf(P-Q) &&(s).
 \end{aligned}
$$

The first terms cancel the previous residuals. On avoiding all three rows
both $Q,R$ restrict to $A'$, so the remaining triples cancel as well.

The recurrence shows that no term of $A$ or $R$ consists only of verticals. The only purely vertical
term of $P'$ is $\prod_{i=1}^{n-2}V_i$ with coefficient one. Consequently
$A(t_1)=A(t_4)=0$ and $A(t_2)=-1$. The sign comes from $LH$ against $HL$.
Indeed $U'L$ misses every term of $A$. The possible $HV'$ contribution
would require a purely vertical term in $R'$, and moving $LH$ past the
whole prefix has even sign.
In particular $(b+c)A$ evaluates to one on $\Delta$. This proves the
obstruction of Section 2 directly on the original complexes.

### Why a fixed two-column detector cannot just be prefixed

The tempting shortcut would require a two-column branch cocycle supported
on matchings covering one prescribed vertex of the first column. No such
cocycle can detect $\Delta$ in either branch. Indeed take the quotient by
all matchings avoiding that vertex. Its chain groups split by the unique
incident edge selected, with each summand a shifted link. The term deleting
the selected edge is zero in the quotient.

For $n=2$, contract the grid factor
$2V(V'-U')-U(V'-U')-U'L-LH-HV'$ of $\Delta$ at the indicated edges.
An overall sign from the exterior factor is immaterial.

| Deleted edge | Link coefficient | Homologous expression | Row avoided at the right |
|---|---|---|---:|
| $U'$ | $2V-U-L$ | $2(V-L)$ | 1 |
| $V'$ | $-2V+U+H$ | $U-H$ | 4 |
| $H$ | $L-V'$ | $L-V'$ | 2 |
| $L$ | $U'-H$ | $U'-H$ | 4 |
| $M$ | $0$ | $0$ | |

The first two simplifications use the compatible pairs $UL,VH$ in the
relevant links. Replace $b-a$ by a homologous difference avoiding the
exterior endpoint of the indicated join. Either of the two tail components
has an edge avoiding any one specified endpoint. Coning by that join kills
the link coefficient. Thus all three relative projections vanish integrally.
The recurrence above supplies the missing corrections across the cut.

## 5. One column and the characteristic-three exception

The grid has two edges $U,V$. Put $A_*=d=qs$, $B_*=c=qr$ and use
$g=(2,p)$ at the starting object. Write

$$
 u=(A_*-B_*)(V-U),\qquad \eta=(A_*-B_*)(g-U).
$$

The old reduced $H_1$ is a single copy of $K$ represented by $u$.
Use $v$ the empty face and $t_1=V,t_2=g,t_4=U$ in Section 2.
In particular $x_{24}=-hU-gh$ and $x_{12}=fV-fg$. At the next object
adjoin $h=(4,q)$ and form $y=x_{24}-A_*L_{24}$. In the two branches

$$
 \begin{aligned}
 y+u&=\partial(bx_{14}-A_*x_{12}-fgh+B_*bL_{14}),\\
 y-(u-\eta)&=\partial(ax_{14}-B_*x_{12}-fgh+A_*aL_{14}).
 \end{aligned}
$$

The old class injects in each branch by Section 3. An elementary check
independent of that proof is given below. Thus every intermediate old
image also identifies with $K$. Naturality and additivity, evaluated on
chains with any coefficient $k\in K$, give the same value for $r(y k)$
at the two branches, identified with the old copy of $K$. Equating
$-u k$ with $u k-r_g(\eta k)$ forces $r_g(\eta k)=u(2k)$. Run the same inclusion diagram with rows 1 and 4
interchanged. This only uses a second collection of allowed inclusions.
It requires no equivariance under a row permutation. The object with
the single edge $g$ is unchanged, while $u$ becomes $-u$ and $\eta$ becomes
$\eta-u$. This yields $r_g(\eta k)=u(-k)$, forcing $3K=0$.

**Elementary branch injection.** Label $a,d$ by 1 and $b,c$ by 0. Give
$V$ and all top joins weight 1, $U$ and all bottom joins weight 0, and
the middle join any integer weight. Define the coefficient from a tail
edge $z$ to a compatible nontail vertex $t$ as its label times the weight
of $t$. For compatible joining edges with endpoints in opposite parts
use the weight difference times the label of the unique remaining tail
edge. On the same-part pair $g,h$ choose its coefficient to make the
single joining triangle closed. No tail edge is compatible with both.
Use zero elsewhere and antisymmetry on reversed orientations.
Every triangle with two tail edges uses equal labels. A triangle with
one tail edge is closed by the weight difference rule, including the
case of a grid edge and a join of equal weight. The unique all-join
triangle is closed by construction. This integral cocycle evaluates to
one on $u$ in each of the four branches.

**Sufficiency when $3K=0$.** On the full graph of all twelve joins put

$$
 \sigma(pr)=\sigma(qs)=1,\qquad \sigma(ps)=\sigma(qr)=-1,\qquad
 \phi(V)=\phi(f_{1x})=1,\quad
 \phi(U)=\phi(f_{4x})=0,\quad \phi(f_{2x})=-1.
$$

For a compatible tail edge $z$ and nontail vertex $t$ assign
$C(z,t)=\sigma(z)\phi(t)$. For two compatible joins $f_{ix},f_{jy}$
with endpoints in opposite parts assign
$\sigma(xy)(\phi(f_{jy})-\phi(f_{ix}))$. Use antisymmetry and zero
on all remaining pairs. Triangles containing a tail edge are closed
over $\mathbb Z$ for the same reason as above. A triangle with no
tail edge must consist of three joins. Two endpoints $x,y$ lie in the
same part and the third $z$ in the other. Up to sign the defect is

$$
 \sigma(xz)(2\phi_k-\phi_i-\phi_j)=3\sigma(xz)\phi_k.
$$

It vanishes on $K$. Since $C(u)=2$ and $4k=k$ for every $k\in K$,
sending a cycle $z$ to the old class with coefficient $2C(z)$ defines
a retraction. This construction
restricts from the full complex, so all joining-set inclusions commute.
Let $B_r,B_s$ be the two displayed branch fillings and let
$B'_r,B'_s$ be their row reflections. Then
$\partial(B_r-B_s)=2u-\eta$ and $\partial(B'_r-B'_s)=-u-\eta$.
Their difference therefore bounds $3u$ integrally in the full complex. The cocycle modulo three shows that $u$ has exact
order three there over $\mathbb Z$.

## 6. Finite verification

[COMPUTATIONAL] Run from this directory with Python 3.9 or later.

    python3 -B verify.py

An optional integer sets the maximum length. The default is six. The program
uses only the standard library and no project imports. It constructs the
actual graph edges, enumerates matchings, and takes alternating signed
deletions. The variable-tail check verifies the explicit boundary identities,
maximal matchings, and the two simplicial maps. At one column it verifies
all four branch fillings, branch injectivity by both solved and explicit integral
cocycles, a 28-term
filling of $3u$, and the mod-three formula on all 78 edges and 68 triangles
of the full matching complex. At two columns it also produces integral
relative fillings for all six choices of branch and prescribed left vertex.

For longer four-cycle checks the program first solves an independent matrix
problem. Give the two branches independent variables except on the common
old source. Use one equation per size-$(n+2)$ matching, imposing zero
evaluation on the signed boundary. Eliminate pivots exactly, find a free
coordinate combination evaluating to one on the old difference, and verify
the resulting integral cochain against every original signed deletion in
both branches. Separately the recurrence of Section 4 is evaluated as a
quotient exterior product and checked again against every signed boundary.
No homology ranks from the manuscript enter.

| $n$ | Distinct equations | Rational rank | Support of solved dual | Formula support on old source | Formula support on branch $r$ | Formula support on branch $s$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 98 | 90 | 14 | 4 | 8 | 10 |
| 3 | 572 | 470 | 43 | 12 | 26 | 29 |
| 4 | 3,267 | 2,511 | 101 | 30 | 63 | 68 |
| 5 | 18,904 | 13,846 | 216 | 64 | 136 | 144 |
| 6 | 109,802 | 77,757 | 433 | 130 | 275 | 288 |

The solved support counts shared old variables once. Formula support in each
branch includes the old variables. The finite computations check signs and
small cases. Sections 1 to 5 provide the arguments for unbounded lengths.


As a check on sensitivity, six separate in-memory perturbations each triggered
an assertion. They substituted a tail edge for a new coning edge, changed the
sign of $ghv$ in the pair chain, reversed the final link term in the branch
filling, omitted the $ghQ$ correction in the first branch, used middle weight
$+1$ in the mod-three detector, and omitted $M$ from the final summand of
the recurrence for $A$. The original file was unchanged by these tests.
