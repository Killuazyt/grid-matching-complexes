# A direct triangular order on the fourth diagonal

The individual pairs of the unit-pairing construction can be put in triangular order without changing any cochain or sphere. This gives a geometric proof of the wedge summand by deleting the marked facets. The finite certificate is **check_order.py**.

Let $L$ denote either of the ten-column pairs with its right column covered, using the markings of **extension.ten**. Let $R$ denote the corresponding reversal, with its left column covered. The two choices in either orientation distinguish each other in both directions. Let $K_0,\ldots,K_{139}$ be the thirteen-column pairs in the order returned by **extension.check()**. Delete the eight prescribed products in **extension.fixed()** from this list to form $J$, leaving the original indices on its 132 members. Finally, let $U_h$ for $h\ge2$ denote the double-end pairs at width $10h+3$. Their markers cross the cut ten columns from each end.

At $j=0$ use the four pairs of **extension.three()**. At $j\ge1$ take the following two groups of pairs.
$$
 \begin{array}{ll}
 L^p U_h R^q, &h\ge2,\quad p+q=j-h,\\
 L^p K_i R^q, &p+q=j-1,\quad K_i\in J\text{ if }q>0.
 \end{array}
$$
With $q=0$ the second group uses all 140 indices. All ten-column choices are independent. The seams are legal since every $L$ covers its right column and every $R$ covers its left column. These are precisely the expanded individual pairs of the recursive construction. The eight extra choices at $q=0$ are the words $L^j H$ with $H$ one of the four three-column pairs.

**First group.** Put the first group first and order it by decreasing $h$, treating the second group as $h=1$ for the following comparison. For two distinct triples $(h,p,q),(h',p',q')$ with $h\ge h'$, either $p<p'$ or $q<q'$. In the first case the earlier central marker crosses the cut after $10(p+1)$ columns, where the later word has a seam. In the second case use the cut $10(q+1)$ columns from the right. For equal triples use the triangular order within the central list. Different ten-column choices at identical positions already separate the supports.

**Second group.** Give each pair $K_i$ the weight $w_i$ recorded by the following string, one digit per index in order.

    00005511663311001144344535443634455466664545220011114533443335545456665665661221445566664456456521125566665566666622336655555555666666666666

Order these words by increasing $2p+w_i$, breaking ties arbitrarily. To verify the rule, first compare positions $p,p'$ with $p'\ge p+2$. In the word with the longer left prefix, the $(p+2)$-nd $L$ starts three columns earlier than the first $R$ in the other word. The latter exists since $p+q=p'+q'$. In the seven-column overlap each marker has an edge absent from its opponent. These two exclusions for each sign choice are checked directly. A missing horizontal crossing the boundary of an opposing factor cannot be provided by an adjacent factor, since words have no crossing at a seam. Thus positions differing by at least two separate in both directions.

At identical positions the only remaining comparison is between $K_i,K_{i'}$, since any difference among the other factors already separates the supports. For $p'=p+1$, after any common-ten comparisons the two local words are
$$
 K_i R,\qquad L K_{i'},
$$
with $K_i\in J$. There are just four choices for the two extra ten-column factors. In either comparison write $d=p'-p$, so $d$ is zero or one. Whenever the first local marker is contained in the second local support the weights satisfy
$$
 w_{i'}+2d<w_i.
$$
Whenever the second local marker is contained in the first support they satisfy the reverse strict inequality. Here an identical pair at the same position is omitted from the comparison. The script enumerates exactly 352 distinct strict inequalities and checks every one. Each possible support containment therefore puts the containing pair first. This proves triangularity and also shows why tied scores are harmless.

The weights can be recovered from the inequalities alone. Start all weights at six. For each constraint $w_i<w_{i'}+2d$ replace $w_i$ by $\min(w_i,w_{i'}+2d-1)$. The script makes 140 passes and then checks the resulting weights directly. Correctness uses only the final inequalities.

**Count.** The two groups have combined cardinality
$$
 4\cdot2^j+132j\,2^{j-1}
 +\sum_{h=2}^j(j-h+1)2^{j-h}(700+500(h-2))2^{h-2}.
$$
It equals $B_j-(j+1)2^j$ by the same second-difference calculation as in the contraction proof. The $(j+1)2^j$ invisible products give the complementary upper bound. Thus individual marked spheres attain the full marker rank in a single triangular family on this diagonal, over every field and integrally. The marked-facet deletion proof applies directly.
