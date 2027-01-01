# A fixed three-vertex tail and the minimum number of vertices

## Statements and conventions

Fix the tail $H$, with its vertex set and all its edges. Allow **all** boards $F$ from the last column of the grid to these vertices, ordered by inclusion. The functor of interest is the actual image
$$
 I(F)=\operatorname{im}\!\left(\widetilde H_*(M_\ell*\mathcal M(H))
                   \longrightarrow \widetilde H_*(X(H,F))\right)
$$
as a graded subgroup of the target homology. A retraction is a natural family of degree-preserving homomorphisms onto these subgroups restricting to their identities.

1. For $H=P_3$, $I$ is a natural retract exactly for $1\le\ell\le7$. In those lengths the old source injects at every board. At $\ell\ge8$ the obstruction already occurs in simplicial degree $\ell$.
2. For $H=K_3$, $I$ is a natural retract for every positive length. This concerns the image, without requiring the whole source to inject.
3. Over **integral homology in all degrees**, the minimum number $m(\ell)$ of vertices of a fixed tail for which the retraction fails is
$$
 m(\ell)=
 \begin{cases}
 2,&\ell=1\text{ or }\ell\ge11,\\
 4,&2\le\ell\le7,\\
 3,&8\le\ell\le10.
 \end{cases}
$$
The first two statements hold with every nonzero abelian coefficient group as well. The last statement counts isolated vertices as part of the fixed tail. Its lower bound concerns every degree, so different degrees for the various obstructions cause no issue.

Use the paper's augmented chains in size degrees, with exterior edges first. For a terminal state $W$, denote its extension by $C(F)$ and its old extension by $C_0=C(\varnothing)$. A terminal state translated by $r$ contributes normalized size degree $i$ in simplicial degree $r+i-1$. The labelled chain decomposition transports the whole arrow from $C_0$ and is natural in $F$. Thus it transports the actual image as a direct sum of its state images. For a negative result, restrict a putative retraction to one state and project onto that state's old image. For a positive result, assemble the retractions for the separate states. This argument includes the short lengths.

For $P_3$ and $K_3$ the tail matching complex is a nonempty discrete set. If $W$ has ordinary homology only in normalized size degree $q$, then $C_0$ has homology only in degree $q+1$, given by the old homology times reduced zero-cycles of that discrete set. Here $q=0$ for $J_3,J_6,J_7,E$, and $q=1$ for $A_k,B_k,G$, including reflections. The states $D,C_k$ have zero old image. All restriction calculations below are integral, with free groups in the stated layers, and work after tensoring with any abelian coefficient group.

## 1. Positive result for the path through length seven

Write $a=zx$, $b=zy$ for the two edges, with $z$ the center. It suffices to give old dual cocycles on the extension at the full board of nine joining edges. Their restrictions to all subboards recover the same full old coordinates on $(a-b)u$ for old cycles $u$. This proves both injectivity and a compatible retraction by multiplying these recovered coordinates by the corresponding actual old classes.

Through length seven the only states with ordinary homology are $J_3,J_6,E,A_k,G,B_0$ and their reflections. Including $J_7$ in the following argument is harmless. Indeed the earliest visit to $J_3$ or $J_6$ is at length three. Passing through $D,E,G,B_0$ takes four further steps. No earlier exit from the $A$ family is possible, since $s_0=0$.

Let $\lambda$ be an integral degree-$q$ cocycle on the old state $W$. For every exterior edge $e$ define
$$
 \tau(a)=1,\qquad \tau(b)=0,\qquad
 \tau((r,u))=\mathbf 1_{\{u=y\}} .
$$
On each allowed $e t$ with $t$ an old degree-$q$ generator set
$$
 \Theta(e t)=\tau(e)\lambda(t).
$$
Set the values on old degree-$(q+1)$ cells to zero. When $q=1$, initially also set all values on two exterior edges over a vertex to zero. Only values on joining pairs in $G,B_0$ will need adjustment.

Here are all the cocycle checks.

* Old cells give zero. On $e R$ for an old degree-$(q+1)$ generator $R$, the result is zero by $\lambda(\partial R)=0$.
* On $e e' t$ with $t$ of degree $q$, the condition is
  $$
   \Theta(e e'\partial t)=\Theta(e t)-\Theta(e't).
  $$
  A tail edge and a compatible joining edge have the same $\tau$. The two tail edges are incompatible. For $J_a,E$ the degree-zero cells use at least two rows, and for $A_k$ each degree-one cell uses two rows, so no pair of joining edges occurs in this check for those states.
* For $G$ take $\lambda=-e_2^*$. Its vertex is $v=x_0$. Its singleton-mask fillings of $v$ are $t_1=e_1,t_2=e_2$, with no $t_4$. For $B_0$ take $\lambda=\gamma_1^*+R_3^*$. Its vertex is $v=v_0$. The singleton-mask fillings are $t_1=\alpha_0,t_4=\gamma_1$, with no $t_2$. These functionals vanish on all old top boundaries and evaluate to one on the chosen old generator in the respective state. For each ordered joining pair $f,g$ whose unused row $i$ has a filling, set
  $$
   \Theta(fg v)=\Theta(f t_i)-\Theta(g t_i).
  $$
  This is the single required equation for that pair. The other degree-one generators use two rows and impose no condition on this value. Reflections just relabel the rows.
* The only remaining check is on triples over old vertices when $q=1$. A matching containing a tail edge cannot contain two joining edges, since the tail has three vertices. In $A_k$ the pair values are zero. In $G,B_0$ every joining triple has exactly one pair with an unassigned value, namely the pair whose unused row has no filling. Every pair belongs to precisely one possible triple on the full three-by-three board. Choose its free value to make the alternating sum zero, which is possible over $\mathbb Z$ because its coefficient is $\pm1$. No equation for another triple is changed.

This exhausts the differential in degree $q+2$. For the other states use a cocycle for each dual basis element, available since the old homology is free. The restriction of every $\Theta$ to $(a-b)u$ is $\lambda(u)$. This proves the assertion for the entire graded functor through length seven.

## 2. A fixed $B_1$ obstruction for the path from length eight on

For **every** $\ell\ge8$, stay in the $A$ family up to $A_{\ell-7}$, then take
$$
 A_{\ell-7}\longrightarrow J_3\longrightarrow D\longrightarrow E
 \longrightarrow G\longrightarrow B_0\longrightarrow B_1.
$$
The exit multiplicity $s_{\ell-7}$ is positive. This gives a $B_1$ with translation $\ell-1$, since the path has no return. Thus it is enough to use a single small state, independently of the length.

In $B_1$ set $v=v_1$, $t_1=\alpha_1,\ t_2=\beta_1,\ t_4=\gamma_2$. Each $t_i$ has mask $i$ and boundary $v$. The old classes satisfy
$$
 [t_2-t_1]=w_0,\qquad [t_4-t_1]=w_1.
$$
The old functional $\lambda=\gamma_2^*+R_3^*$ kills the three top boundaries $\alpha_1-\beta_1+\gamma_1,\ \alpha_1-L_6,\ \gamma_2-R_3$. It takes $w_1$ to one and $w_0$ to zero.

Begin at the board consisting of $g=(2,z)$. The two enlarged boards add $f=(1,x),h=(4,y)$ or $f=(1,y),h=(4,x)$. At the initial board take the cycle
$$
 \eta=(g-b)(t_4-t_1).
$$
In either enlargement,
$$
 \partial(fghv-fg t_4+fh t_2-gh t_1)
   =h(t_2-t_1)+f(t_4-t_2)-g(t_4-t_1).
$$
All products are allowed by the singleton masks. A joining edge at $y$ can be replaced by $a$ on the cycle it multiplies, since the two edges are disjoint and the cycle avoids its row. A joining edge at $x$ can likewise be replaced by $b$. Hence the two images of the starting class are **old** and equal, respectively, to
$$
 (a-b)w_0,\qquad (a-b)(w_1-w_0).
$$

To distinguish them it suffices to preserve the single $w_1$ coordinate in both enlargements. In each use the rule $\Theta(e t)=\tau(e)\lambda(t)$ of Section 1, with one change. Set $\tau(g)=\tau(f)$, which is allowed since $g$ conflicts with both tail edges. Set all other degree-two values to zero. This is a cocycle. For a tail edge and a compatible joining edge the $\tau$ values agree. Of the two cells supporting $\lambda$, $R_3$ permits no joining pair and $\gamma_2$ permits only $f,g$, whose $\tau$ values agree. The old top equations follow from $\lambda$, and the triple equation is zero. Thus the two functionals agree on the image of every old class from the starting board, since both evaluate on the old source as its $w_1$ coordinate.

Any natural retraction must fix the two displayed images. Its value on $[\eta]$ at the initial board would therefore have old $w_1$ coordinate both zero and one. With an arbitrary coefficient $d\ne0$ the forced values are $0,d$. This proves the obstruction in normalized degree two, hence in simplicial degree $\ell$. It requires no assertion about injectivity on other coordinates or states.

## 3. The triangle in every length

Put $H=K_3$. For each board let $C_j$ be the subcomplex of $C(F)$ using at most $j$ joining edges. In this section $C_0$ is again the old source, and $C_3=C(F)$. In a quotient $C_j/C_{j-1}$ each specified joining matching contributes the allowed old restriction tensored with the augmented chains of the unused tail and raised by $j$. These formulas also give the maps under inclusions of boards.

For one joining edge there is exactly one remaining tail edge. Its matching complex is a point, so $C_1/C_0$ is acyclic. With two or three joining edges there is no remaining tail edge. For $J_a,E$ no old cell allows a pair, giving an isomorphism from the old homology. We now treat $A_k,G,B_k$ and reflections, whose old extension has homology only in normalized degree two.

Write $R=C(F)/C_0$. The natural map to $C(F)/C_1$ induces an isomorphism on homology. The pair layer is a sum of $W(i)[2]$ for the unused singleton rows $i$, and the triple quotient is a sum of $W(0)[3]$. The needed restrictions are as follows.

| State | Homology of the singleton restrictions |
|---|---|
| $A_k$ | Only vertices, all unfilled, with the prescribed mask of $v_0$ in residue one |
| $G$ | Rows 1 and 2 are acyclic. Row 4 has the unfilled vertex $x_0$ |
| $B_k$ | Rows 1 and 4 are acyclic. Row 2 has just $v_0$ if $k\equiv0\bmod 3$, and is acyclic otherwise |

For $B_k(1)$ the cumulative $a_i$, $i\ge l$, give a filling basis. For $B_k(4)$ use $\gamma_{i+1}$, $i\ge l$. The exceptional $\gamma_1$ in residue one has label 5 and is absent from both singleton levels. At row 2 the $\beta_i$ fill precisely the vertices indexed by $I$. All entries in the table are in unshifted size degree zero.

Thus the exact sequence of the pair and triple layers is
$$
 0\longrightarrow H_3(R)\longrightarrow
 \bigoplus_{\text{triples}} W(0)_0
 \xrightarrow{\delta}
 \bigoplus_{\text{pairs}} H_0(W(i))
 \longrightarrow H_2(R)\longrightarrow0.
$$
Here $W(0)_0$ is the group on zero-mask vertices. The map $\delta$ sends a vertex to its signed projections in the three pair layers. Every joining pair has exactly one possible completion to a triple on the full board, so different triples have disjoint sets of pair coordinates.

### The $A$ states

On each triple $\delta$ is a split injection, as seen by projecting onto the pair leaving row 1. The zero-mask vertices are precisely the vertices in that singleton restriction. The relative degree-three homology is zero, and the relative degree-two group is free. Consequently the old inclusion at the full board is injective with free cokernel in degree two. Choose a retraction there and precompose with the inclusion from each subboard. This gives a natural retraction on the whole diagram since the old source is fixed and injects everywhere.

For arbitrary coefficients the same argument can be implemented by integral cocycles realizing the old dual functionals after the chosen retraction at the full board. Such cocycles exist by the universal coefficient theorem. Evaluation on cycles with coefficients in the given group and restriction to each board then recover the old coordinates.

### The $G$ and $B$ states

The group $H_2(R)$ is zero unless the singleton table has an unfilled vertex. In the zero case the old image is all of $H_2(C(F))$, and the identity in that degree suffices. In the other cases let $v$ be the unfilled vertex at row $k$. The other two rows $i,j$ have fillings $t_i,t_j$ of $v$ of exactly their singleton masks. For $G$ these are $e_1,e_2$, and for $B_{3m}$ they are $\alpha_0,\gamma_1$.

The pair generators of $H_2(R)$ are exactly the joining pairs $f,h$ in rows $i,j$ whose unique completing joining edge $g$ in row $k$ is absent. Indeed a completed triple maps $v$ to its one pair coordinate up to sign, and the other zero-mask vertices project to zero. Let $e_g$ be the unique **tail** edge disjoint from the possible $g$. It is defined even when $g$ is absent. For each uncompleted pair use the cycle
$$
 Z_{fh}=-fhv+f t_j-h t_i+e_g(t_i-t_j).
$$
Its differential is zero, and its projection to the relative group is the corresponding pair generator with sign $-1$. Once $g$ is added the same cycle bounds, since
$$
 \partial\bigl(fghv-fg t_j-gh t_i-e_g g(t_i-t_j)\bigr)=Z_{fh}.
$$
All products are permitted. In particular $e_g$ in the last term must avoid only $g$ among the joining edges. These formulas also hold for reflections.

It follows that the map $H_2(C(F))\to H_2(R)$ has a **natural** section, using the indicated signs. If a pair remains incomplete the cycle is unchanged, and when it becomes complete both its relative generator and the chosen lifted class go to zero. Subtract the section composed with the quotient map from the identity. Its image is the kernel, which is the actual old image by exactness. Use zero in every other degree of this state. This does not require choosing representatives in any possibly nonfree quotient of the old homology. The same integral formulas work with arbitrary coefficients, since the relative presentation has only disjoint unit pivots for the completed pairs.

## 4. Minimum number of vertices over integral homology

For an edgeless tail on at most one vertex all boards have no disjoint pair. In $J_a,E$ the target degree zero is generated by old classes. In $G,B_k$ the same assertion in degree one follows because each two-bit restriction has zero degree-zero homology. In $A_k$ the relative groups from single joining edges have no degree-two homology and free degree-one homology. Thus the old inclusion at the largest board is injective with free cokernel in degree one, and a retraction there restricts to every board. These checks give a retraction at every length.

For edgeless tails on at least two vertices, use the supplied varying-board splitting for $2\le\ell\le10$, including the two short lengths. For $\ell=1$ and every $\ell\ge11$ there is a terminal $A_0$. The standard obstruction uses only two exterior vertices. Begin with $g$ in row 2, and enlarge by adding either a top or a bottom edge ending at the other vertex. The class $[\nu-\mu]=[\nu-gv]+[gv-\mu]$ survives in both enlargements, while each summand dies in one of them. This gives $m(\ell)=2$ in these lengths.

If the tail contains just one edge, its matching complex is a point and there is no old reduced homology. This handles all other tails on at most two vertices. On three vertices the remaining cases are precisely $P_3$ and $K_3$, already settled for the entire graded image. Thus $P_3$ gives the minimum of three at lengths eight through ten. Through lengths two to seven every tail on at most three vertices admits a retraction, and the fixed $C_4$ construction of the companion report gives failure with four vertices. This proves the formula.
