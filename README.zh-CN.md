# 网格图与完全图的匹配复形

[English](README.md) · [论文 PDF](output/pdf/three-row-matching-complexes.pdf) · [简短反例](research/proofs/euler.md) · [研究状态](STATUS.md) · [文献核查](docs/literature_review.md)

在三行 $n$ 列的普通矩形网格上，每条边代表复形的一个顶点。
任意一组两两不共端点的边构成一个单形。这个空间是否总与若干个
$(n-1)$ 维球面的楔和同伦等价？这是 [Chauhan、Sharma 和 Shukla
于 2026 年提出的猜想 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)。

**结论**　猜想恰在 $1\le n\le9$ 成立。所有长度的同伦型、各维球面个数的公式和证明，见[英文论文和源码](paper)。论文的主证明不依赖有限样本的外推。

**允许球面维数不同，答案变为肯定。** [MathDB 条目 je01aed97bfe](https://mathdb.com/p/je01aed97bfe/wedge-of-spheres-conjecture-for-matching-complexes-of-3-n-gr)明确提出这一问题，范围为 $n\ge2$。第一篇的定理 1.1 给出了所有长度的证明和每一维的重数。该条目进度摘要停在 2026 年 9 月，开放标记不能证明优先权。[三个问法的原文对照](docs/three-row-audit/questions.md)

**本项目回答的另一个问题**　[Goyal、Shukla 和 Singh 于 2021 年提出的第 20 问](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)要求给出三行网格匹配复形同伦型的闭式公式。该文[已撤稿](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16)。这里独立证明了球面楔和分解，给出[两种无递推的有限二项式求和](research/proofs/finite-multiplicities.md)，可直接求任意列数和维数的重数。按允许有限求和的含义，这回答了第 20 问。紧接着的第 21 猜想涉及任意行数，仍超出这份证明的范围。

[三份独立 AI 审稿报告](research/reviews/three-row-ade4516)逐段核查了第一篇论文的反例、完整分类和外接图定理，均建议小修。[修订说明](research/reviews/three-row-ade4516/response.md)逐项列出改动。[另两位 AI 审稿人](research/reviews/three-row-736c636)独立复核了修订稿，其中一位用另一种删边法重新确定了十列的同伦型。[第二轮修订](research/reviews/three-row-736c636/response.md)在此前 23 页稿中补全两个循环的提升、首次返回的计数和形式验证的适用范围。[第三轮独立审稿](research/reviews/three-row-d8f3c69)检查了该版正文，两套新删边算法都从网格得到相同的前十列结果。[39 页稿的三份新报告](research/reviews/three-row-a2346a1)检查了全长证明、外接图映射和整数论证，并保存了审稿时的准确版本。[又五位 AI 读者的六份报告](research/reviews/three-row-cutoff)涵盖 47 页稿的主证明、自然收缩及几个版本的统一上界。另有 17 个可复现的独立核查程序。[针对 54 页版本的新审稿](research/reviews/three-row-3b40443)又指出两处易被误读的表述，现已限定初始链复形并明确坐标行块。尚无人类同行独立评审。

**[FORMALIZED]** [Lean 已从网格定义证明所有列数的整数同调](research/proofs/grid-homology.md)。[最终定理](formalization/lean/GridTheorem.lean)从按端点判定匹配、带符号删边、循环模边界出发，推出各维无挠、全部秩的公式、十列时的秩 273 和 2。它没有假设转移表或初值正确。[独立复核](research/reviews/three-grid)又检查了另一种链群表示和商群运算，并用另一套整数消元重算前十列。从同调群到球面楔和还需论文第 6 节的拓扑证明。

**反例已有先行解答**　[SCOPE 的 2026 年 10 月 18 日记录](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)明确用模 2 同调反驳了第 10 列的猜想。结合原作者的前 9 列，首次失败的位置也已确定。[10 月 11 日记录](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85)已给出 17 列的符号障碍。[GitHub 公开事件档案](docs/three-row-audit/public-events.md)独立确认，这两项工作至迟分别于 10 月 25 日和 12 日已公开。两种证书已由本项目复算。[Zixuan He 的定理 1（文稿标注 2026 年 12 月 10 日）](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2)还给出了所有 $12k$ 列的整数反例，八边形上的 12 个三角形及定向与我们的一致。[逐项对照和检索复验](docs/three-row-audit/wrs)记录了这处重合。需要另行评价的贡献是十列的精确楔分解、所有长度的完整公式与同伦型，以及外接图定理。[文献与复验](docs/three-row-literature.md) · [优先权核查和检索记录](docs/three-row-audit) · [四个分类和历史提交补查](docs/three-row-audit/follow-up.md)

**原创性判断**　[逐项对照](docs/three-row-audit/exterior.md)列出了复算、先行工作和本项目的增量。我们还没有找到更早的正确全长分类，检索不足以证明全球首创。[新稿第 9 和 10 节](research/reviews/three-exterior)进一步证明，对固定的外接图及加边方式，所有列数、所有维数的整数同调挠元都有统一零化子。若新增顶点之间没有边，还可算出全部同伦型。唯一例外是单列网格加上完整的三行四列接边棋盘，所得空间同伦等价于环面与六个圆的楔和。

[第 6 节的 Lean 复核](research/proofs/column-windows.md)覆盖所有指标的局部维数范围、底维链的整数填充及四列起点。[独立核查](research/reviews/three-windows/report.md)还给出十列和十二列的两个反例，说明这些条件必须逐个直和分量使用。整个拓扑证明仍由数学论证给出。

[整数计算与自然收缩的复核](research/reviews/three-effective)给出了求最小公共零化子的终止算法，还说明何时能对全部无边外接图同时收缩到随接法变化的像。精确范围是 $2\le\ell\le10$。两列时必须选基本群的自由基，报告中有选错环路的反例。

**固定外接图要算到多少列**　[新版定理 9.6](paper/uniform.tex)给出线性上界。设 $M$ 是较大外接图连同接边的匹配总数，包含空匹配。只需计算至 **$\max\{16,15+\lfloor(M-1)/2\rfloor\}$ 列**，就能确定两个空间、相对同调以及映射的核、像、余核在所有列数、所有维数的整数初等因子。$M$ 本身可能随边数指数增长。[独立复核与代码](research/reviews/three-row-interaction)包含全部双顶点嵌套外接图。另见[第 11 节](paper/obstructions.tex)中关于固定四边形的障碍，它对整数系数和所有列数都成立。

**三种对称作用**　[对称性研究稿](paper/symmetry)给出行反射、列反转、半转各自的等变同伦型，以及固定点和商空间的全部同伦型。十列时，对列反转取商，在第七维产生 11 个二阶循环群。二十四列时，列反转在第二十五维同时出现 2 个平凡、30 个符号和 2,508 个正则模。这里按三个对合分别分类。两个镜面对整数同调的联合作用尚未完全确定。[证明复核](research/reviews/three-symmetry) · [先行工作](docs/three-row-audit/symmetry.md)

**极大匹配能检测多少同调类**　对 $n=10j+r$ 列的网格，在 $n+j-1$ 维记录所有极大匹配的系数。当 $r=0,1,2$ 时，这些系数可以唯一确定同调类。当 $r=3$ 时，恰有 $(j+1)2^j$ 个独立方向无法检出。[论文](paper/markers)给出了核的整数基和固定 $j$ 时的渐近公式。十四列时，16,238 项检测在 426 维中只能区分 374 维，另有 52 个二项余循环可补齐。[复算](research/reviews/three-markers) · [文献核查](docs/three-row-audit/markers.md)

**三点外接图**　[研究稿](paper/tails)分别求出三点路径和三角形的 512 种接法在所有长度下的同伦型。两类图最早在第八列出现三阶挠元。从第八列起，对三角形，可以在分次同调上相容地投影到接边前复形的同调像，却找不到一族相容的空间映射实现这一同调像。三点路径连前一种投影也不存在。这里同时要求对全部接法相容。[计算器](research/reviews/three-tails/calculator)还能判定任意选取的一组接法。

**外接图的进一步上界**　[独立补充证明](research/reviews/three-row-interaction)保留周期两端的截断位置，证明在接边没有重边时还可以用 $15+\lceil 8M/19\rceil$ 列。$M=100$ 时这给出 58 列。可与正文界逐项取最小值，尚未证明最优。

**系数变化的代数问题**　第一篇第 9 节引出一个独立问题。在零次和一次生成及给出关系、各次分量均为有限阿贝尔 $p$ 群的条件下，模 $p^j$ 后长度函数开始呈线性的次数，可以形成任意最终恒定的非负整数序列。若最大值为 $S>0$，最少需要 $S+1$ 个一次关系。[论文与复核](paper/profiles)还给出了若干情形下全部最小表示。任意这些表示能否由图实现，仍需另行研究。

### 各篇研究稿

两份[外接图审稿与推广](research/reviews/three-attachments)进一步计算了原网格传到外接图的同调类。举例说，11 列时原有 12 个十一维类，其中 10 个在任意接法下都能保留。给上下两行各接一个不同的新顶点时，像秩恰为 10，新复形的十一维总秩则是 496。[单独的检索报告](docs/three-row-audit/attachments.md)列出了这部分与以往工作的关系。[两份新审稿](research/reviews/three-direct)核查了从四列直接起步的证明，给出了将 821 个相对胞腔约化到 27 个的独立整数证书，并用原始匹配复形复算了 1,600 种带编号接法的核。

可以先看[十列的几何反例](research/proofs/ten-column-witness.md)。用三个八边形和两条短路径，可以手工构造出两个十维球面。[Lean 复核](formalization/lean)覆盖整数余循环和有限递归证书。另有[十七列的六状态手算](research/proofs/euler.md)。第一篇证明了所有列数的同伦型。各稿均由 AI 辅助完成，
尚未经外部同行评议。[研究状态](STATUS.md)逐项标出证明范围和计算机辅助步骤。
可用 `make check-papers` 从当前提交的干净副本重建所有文稿并逐字节比对。

| 研究方向 | 页数 | 证明与复现 |
|---|---:|---|
| [三行网格的完整分类与外接图](output/pdf/three-row-matching-complexes.pdf) | 54 | [源码与说明](paper/README.md) |
| [矩形、圆柱和环面的深度](output/pdf/depth-of-grid-matching-complexes.pdf) | 10 | [源码与说明](paper/depth/README.md) |
| [三行条带的两端条件与圆柱](output/pdf/three-row-strips-and-cylinders.pdf) | 77 | [源码与说明](paper/cylinders/README.md) |
| [四行条带的闭合与扭结](output/pdf/four-row-closures.pdf) | 57 | [源码与说明](paper/four/README.md) |
| [平面图路径分割与球面收缩核](output/pdf/planar-path-spheres.pdf) | 21 | [源码与说明](paper/paths/README.md) |
| [线图连通性界的等号条件](output/pdf/line-graph-connectivity.pdf) | 24 | [源码与说明](paper/connectivity/README.md) |
| [扭结的公共零化子与首次出现的维数](output/pdf/torsion-bounds.pdf) | 35 | [源码与说明](paper/torsion/README.md) |
| [平面图与正则图的普适构造及最小实例](output/pdf/planar-and-regular-matching-complexes.pdf) | 39 | [源码与说明](paper/universality/README.md) |
| [完全图与棋盘复形的奇素主群](output/pdf/odd-primary-homology.pdf) | 52 | [源码与说明](paper/complete/README.md) |
| [三行网格的对称性、固定点与商空间](output/pdf/three-row-symmetries.pdf) | 15 | [源码与说明](paper/symmetry/README.md) |
| [极大匹配能检测哪些同调类](output/pdf/marked-spheres.pdf) | 15 | [源码与说明](paper/markers/README.md) |
| [三点外接图的同伦型、三阶挠元与自然收缩](output/pdf/three-row-tails.pdf) | 18 | [源码与说明](paper/tails/README.md) |
| [模素数幂的希尔伯特函数](output/pdf/hilbert-lengths.pdf) | 13 | [源码与说明](paper/profiles/README.md) |

### 三行网格的证明

**[REFUTED] 猜想有反例。** 当 $n=17$ 时，约化欧拉示性数为 $-320$，
而任意多个 16 维球面的有限楔和的约化欧拉示性数都非负。
[六状态递推](research/proofs/euler.md)可以手工核对。它没有排除
不同维球面的楔和，也不能单独确定首次出现异常同调的列数。
[Lean 4 形式化](formalization/lean)已从端点冲突条件出发，核验匹配计数、六状态递推和
第 17 列的符号矛盾。拓扑学推论见书面证明。

**[PROVED，内部复核]** [符号判据有多常奏效](research/proofs/sign-runs.md)？
约化欧拉示性数从不为零。将它乘以 $(-1)^{n-1}$ 后，从第 17 列起，
每个连续同号段恰有 20 或 21 项。任何连续 22 个列数里都能找到一个符号反例。
沿任意固定的等差数列，正负号各占一半（自然密度）。这部分有独立的整数与有理数核验程序，尚未形式化。

**[PROVED，计算机辅助]** 首次失败恰在第 10 列。此时复形同伦等价于
273 个九维球面与 2 个十维球面的楔和。每增加十列，都可以分出两份原复形的
11 次悬挂。因此所有 $n\ge10$ 都是反例，至少有
$1+\lfloor n/10\rfloor$ 个维数具有非零约化同调。
见[统一证明](research/proofs/propagation.md)和[有限引理](research/lemmas/strip-chains.md)。

**[PROVED，计算机辅助]** 已确定全部非零同调所在的维数。对整数系数和任意域系数，
它们恰为 $n-1$ 至 $n-1+\lfloor n/10\rfloor$ 的所有整数。
当 $n=10q$ 时，最高维整数同调群是秩为 $2^q$ 的自由阿贝尔群。
见[六组图的归纳证明](research/proofs/support.md)和[最高维秩的证明](research/proofs/top-rank.md)。
另有[前 150 列的计算表](experiments/results/component-ranks.csv)。

**[PROVED，内部复核]** [整系数链计算](research/proofs/graded-series.md)
证明了所有长度的同调群均无挠，并给出各维秩的统一生成函数。17 列时，十六维的秩为 6352，
十七维的秩为 6672，相减恰好得到前述 $-320$。公式与 150 列以内的逐项计算一致。
另有[逐系数检查](research/lemmas/transition-audit.md)验证具体的链映射。

**[PROVED，计算机辅助]** [对任意参数的转移验证](research/proofs/uniform-columns.md)把矩阵下标编码为带标记的词，利用有限维向量空间检验恒等式，对三族的全部参数同时验证整数链映射及其同伦逆。[独立复算](research/reviews/three-uniform)从相反方向读取词，并检查模型、边界及故意加入的错误。这项检查覆盖命题 4.1 的代数部分。拓扑实现仍需书面证明。

同一批映射也有[有限证书](research/proofs/finite-columns.md)。Lean 证明了两类矩阵分别查到尺寸 17 和 29 就够，Python 用整数运算核验了界内的 120 例。这里的尺寸是矩阵位置数，网格的列数没有上界。[独立审稿人](research/reviews/three-cutoff)仅从符号表重建了验证程序，还逐一翻转每个非零项的符号，全部 3,837 次错误均被程序检出。

**[FORMALIZED]** [Lean 的完整矩阵复核](research/proofs/column-certificate.md)覆盖所有参数。它从另一套带名称的生成元定义核对了十五组表格的基、标签和有符号微分，验证了每个边界限制下的十六个整数矩阵恒等式，并计数各类输出。另有[独立复算](research/reviews/three-tables)。进一步的[形式化](formalization/lean/ColumnComplete.lean)在任意整数链上验证了两份锥的次数和符号、换号同构以及完整列转移的收缩和同伦。[终态的证明](research/proofs/terminal-homology.md)直接从整数循环模边界出发，验证了每个参数、每个次数上的自由阿贝尔群。另有[独立的整数基计算](research/reviews/three-terminal)。[相邻两步的形式化](research/proofs/column-iteration.md)核实输出与下一步输入的逐项对应、平移与反射的符号，以及任意长度下所有终态之和的整数同调。[独立程序](research/reviews/three-bridge)还直接检验了前五列的全部边界限制之间的包含映射。空间的同伦等价仍由论文的拓扑论证给出。

**[FORMALIZED]** [重数递推的形式化证明](research/proofs/normalized-ranks.md)从命题 4.1 的移位与重数出发，验证了两个有理生成函数的系数恒等式、唯一性、支撑范围、最高项和去悬挂所需的整数不等式。另一个 Lean 文件对所有列数证明，公式给出的交错和与从网格边直接计算的带符号匹配计数一致。拓扑实现仍由书面论证给出。

**[PROVED，内部复核]** [几何实现](research/proofs/homotopy-type.md)给出了全部同伦型的证明。
它解释了为什么这些整数恰好是楔和中各维球面的个数。见[首轮复核](research/reviews/first-review.md)和[第二轮逐项复核](research/reviews/manuscript-review.md)。

**[PROVED，计算机辅助]** [三行条带与圆柱的英文续篇](output/pdf/three-row-strips-and-cylinders.pdf)
处理了两端各有 41 种边界条件的情形。长度至少为 4 时，全部 $41^2$ 种组合均给出球面楔和。
固定一端后，另一端的一族包含映射可以同时用同维球面间的整数矩阵表示。
四列时有六个特殊映射需要[单独论证](research/reviews/endpoint-arrows.md)。

圆柱 $P_3\square C_n$ 在 $n\ge10$ 时非零同调所在维数与开条带完全相同。
已确定周长 3 至 20 的完整同伦型。周长 20 时，19、20、21 维的球面个数依次为
2,237、223,310 和 48。更长圆柱是否总为球面楔和仍待证明。

**[PROVED，内部复核]** 对两边长度均至少为 2 的矩形网格及其任一方向的圆柱闭合，
一个最低维球面可作为同伦楔和项分出。[证明](research/proofs/planar-path-retracts.md)
利用平面图画法和谱的余纤维序列。四行 $3q+1$ 列的直圆柱中，
[两个最低维球面可以同时分出](research/proofs/four-row-straight-integral.md)，
秩恰为二的断言另依赖有限计算。

**[PROVED，内部复核]** 将任意有限简单图 $H$ 用任意一组边接到三行十列网格的末列，
匹配复形仍然能分出两份 $\Sigma^{11}\mathcal M(H)$。当 $H$ 没有边时，每份按 $S^{10}$ 理解。例如 $H=K_7$ 时，
十二维约化整数同调必含 $(\mathbb Z/3)^2$ 直和项。
[一般形式](research/proofs/continuations.md)还计算了更长网格中保证存在的分量数。

## 任意矩形

[深度定理论文 PDF](output/pdf/depth-of-grid-matching-complexes.pdf) · [源码和示意图](paper/depth)

**[PROVED，内部复核]** 对所有正整数 $m,n$，普通矩形网格匹配复形的
[同伦深度](research/proofs/rectangle-depth.md)恰为
$d=\lceil(mn-4)/3\rceil$，而且它的 $d$ 维骨架是顶点可分解的。
当两边都至少为二时，连通度是 $d-1$，首次非零的约化整同调出现在第 $d$ 维。
证明利用 $3\times3$ 分块和转角处的三点路径，不依赖计算机穷举。
这给出了 [Jonsson 2005 年猜想 2.6](docs/rectangular-literature.md) 的全部矩形情形。
原猜想还包含任意多个路径的笛卡尔积。

把一个或两个方向接成环，得到的[圆柱和环面网格](research/proofs/periodic-depth.md)
也满足同一公式。证明用单调迭代来选取各块的方向。

**[PROVED，计算机辅助]** 若去掉某一条边长后，其余边长之积不超过 11，
任意维长方体网格都满足相同的深度公式。[按层归纳](research/proofs/strip-depth.md)
包括任意长度的 $2\times4\times n$、$2\times5\times n$ 和
$2\times2\times2\times n$，还给出了首层删点或添加悬挂边后各个链环的下界。
可用 C++17 编译器运行 `make check-depth` 复核。

## 所有图的同调挠子群

[35 页英文论文](output/pdf/torsion-bounds.pdf) · [源码与复核](paper/torsion)

[Ai、Ramos 和 Shi 的问题 8.1](https://arxiv.org/pdf/2611.27657v2#page=25)
问统一消去挠元的最小正整数 $b_1$，以及所有维度的显式上界。范围包括环、
平行边和任意正整数度数上限 $d$。

**[PROVED，计算机辅助]** [精确分类](research/proofs/first-torsion.md)给出 $b_1=3$。
只有 $d=1$ 时才可能有挠元。删去环、平行副本和孤立点后，图必须恰有七点，
且包含由 $K_{3,3}$ 与第七点向两侧各连两条边组成的子图。这也是充分条件，
此时挠子群恰为 $\mathbb Z/3$。运行 `make check-first` 可复核。
[任意维度的显式上界](research/proofs/annihilator-upper.md)有独立的纯数学证明。
最新的[逐个单形消去法](research/proofs/annihilator-lex.md)给出显式界
$\log_2\log_2\max(2,b_i)\le600(i+1)^2$，并给出计算最小值的有限算法。
设 $p=i+1$。各顶点的容量都至少为 $d$ 时，可把上界换成 $600(p/d)^2$。
容量恒为 $d$ 时，允许重边的平面图与简单平面图分别有
[同阶上下界](research/proofs/capacity-realization.md)
$\Theta(p/d)$ 和 $\Theta(p/d^2)$，取各自的比值趋于无穷。

**[PROVED，内部复核]** 对简单图和统一容量 $d\ge3$，出现挠元至少需要
$d+3$ 个顶点，且 $p\ge\lfloor d(d+2)/2\rfloor$。
奇数 $d\ge7$、偶数 $d\ge10$ 时，从完全图删去一个匹配即可同时取等。
[临界情形分类](research/proofs/capacity-threshold.md)还给出了任意顶点数下
恰在此次数出现挠元的所有图。奇数 $d\ge15$、偶数 $d\ge18$ 时，
每个更大的 $p$ 也都有例子，图可以随 $p$ 改变。

[基本群分类](research/proofs/first-homotopy.md)进一步表明，除了自由群，
仅可能出现 $\mathbb Z/3 * F_r$ 或 $\mathbb Z^2 * F_r$，其中 $F_r$ 为自由群。
非自由情形来自 40 个七顶点 Moore 空间例和 5 个七顶点环面例。

对平面图的最小统一零化整数，已证 $\log\log b_i^{\rm pl}=\Theta(i)$。
实现非平凡有限阿贝尔群 $A$ 的 Moore 楔和因子只需
[$O(\log |A|)$ 个顶点](research/proofs/logarithmic-torsion.md)。
即使限于普通匹配和路径宽有界、最大度不超过三的平面二分图，下界依然成立。

## 用平面图实现任意有限复形的悬挂

[39 页英文论文](output/pdf/planar-and-regular-matching-complexes.pdf) · [源码](paper/universality) · [独立复核记录](research/reviews/pentagon-girth.md)

**[PROVED，内部复核]** 对任意非空有限单纯复形 $K$，存在最大度不超过三、
围长任意大的平面二分图 $G$，使 $M(G)\simeq \Sigma^s |K|\vee W$。
悬挂次数 $s$ 取决于输入。因而任意有限阿贝尔群都能作为某一维整数同调的
直和因子。对复射影平面应用这个定理还可得到非零的第二 Steenrod 平方。

[短证明](research/proofs/universality.md)只用五边形、两个三角形和一条悬边，
以三个端口模拟独立集的限制，再核对映射拼接和楔和分裂。
[完整分解](research/proofs/pentagon-splitting.md)也给出其他因子。
证明无需计算机，可用 `make check-pentagon` 复核小例。
[文献对照](docs/universality.md)说明了已有的独立集复形结果和新论证的分工。

## 平面图中的挠元

**[PROVED，计算机辅助]** 正二十面体图的匹配复形是 64 个三维球面和
$S^3\cup_3 e^4$ 的楔和。把立方体同一颜色的四个角各截成三角形，
所得平面三正则图的匹配复形在第四维有 $\mathbb Z^3\oplus\mathbb Z/2$。
另有两个四点连通、四正则的平面图，分别出现二阶和三阶挠元。
[四个例子的完整同伦型和证明](research/proofs/planar-torsion.md)可用
`make check-planar` 从头复核。

[平面图穷举与约化证明](research/proofs/planar-census.md)表明，至多 12 个顶点的简单平面图中，只有正二十面体图的匹配复形有整数同调挠元。对三连通的三正则和四正则简单平面图，最小顶点数分别为 16 和 18。

扩展穷举已覆盖三正则图到 26 点，四正则图到 22 点，均限三连通简单平面图。
21 点的 171,159 个四正则图中，96 个出现挠元。[四个完整同伦型](research/proofs/planar-census.md#four-homotopy-types-on-21-vertices)
分别给出四阶、四阶、五阶和七阶 Moore 空间，均在第六维。

## 三正则图

[六个三正则、三连通图的完整同伦型](research/proofs/cubic-torsion.md)中，
16 顶点的一个二分图恰好给出 $S^4\cup_3 e^5$。48 顶点的一个二分图在第 15 维
含 $\mathbb Z/27$ 直和因子。运行 `make check-cubic` 可作两种整数消元复核。

## 四行网格

[证明索引、依赖关系及验证命令](research/proofs/four-row-guide.md)

**[PROVED，计算机辅助]** 四行 $n$ 列网格的非零约化同调维数恰为
$\lceil(4n-4)/3\rceil$ 到 $\lfloor3n/2\rfloor-1$，对整数和任意域都成立。
[每个面的链环连通性估计](research/proofs/four-row-support.md)也确定了同伦深度，
给出了 [Jonsson 2005 年猜想 2.6](docs/rectangular-literature.md) 的四行情形。
当 $n=2m$，最高维的秩是斐波那契数 $F_{m+1}$，其中 $F_1=F_2=1$。
[几何分裂](research/proofs/four-row-splitting.md)把这些类实现为球面楔和分量。
当 $n=2m+1$ 时，[最高维的秩](research/proofs/four-row-odd.md)是

$$
[z^m]\frac{1+7z+21z^2+64z^3+60z^4+11z^5-2z^6}{(1-z^2)(1-z-z^2)^2}.
$$

当 $n=3q+1$ 且 $q\ge2$ 时，[最低维的秩](research/proofs/four-row-bottom.md)为
$2q^2+2q+3$。用[显式分块](research/proofs/four-row-bottom-spheres.md)可直接分裂出其中的
$2q^2+2q+1$ 个球面。两条公式都有[不同消元顺序的独立验证](research/reviews/four-endpoints.md)。

[稳定投影](research/proofs/four-row-bottom-lift.md)补齐了余下的最低维球面。
当 $n=3q$ 时，[最低维同调](research/proofs/four-row-lower.md)是自由群，
前四个秩为 $9,82,376,1123$。从 $q=5$ 起，秩恰好等于一个六次多项式。
[最高维球面分裂](research/proofs/four-row-top-spheres.md)则对每个长度成立。
再低一维的秩也有[偶数列](research/proofs/four-row-even-second.md)和[奇数列](research/proofs/four-row-odd-second.md)两条生成函数。
最高的三个维度都没有挠元。次高维的球面对所有列数都能全部分裂出来。
[奇数列的证明](research/proofs/four-row-odd-second-spheres.md)用一个
[胞腔乘积判据](research/lemmas/product-obstructions.md)处理最后 14 个例外情形。

**[PROVED，计算机辅助]** 已证明[前 23 列及 25 列都是球面楔和](research/proofs/four-row-extended.md)。
24 列的[五个非零同调群](experiments/results/four-row-extended.csv)都是自由群，
这一证明还缺少第 33 维的球面代表。
例如，20 列在第 26 至 29 维的[球面重数](experiments/results/four-row-pair-ranks.csv)依次是
257,916、25,485,879、1,212,899、89。13 列还单独计算了
[Steenrod 平方](research/proofs/four-row-sq2.md)，得到另一条证明。
四行任意长度的完整同伦型仍需研究。

**[PROVED，计算机辅助]** 在第 $k-1$ 维定义亏量 $d=3n-2k$。
固定 $d\ge1$，令 $n=2m+(d\bmod 2)$。任意域上的贝蒂数关于 $m$ 的
[生成函数的既约分母](research/proofs/four-row-denominator.md)恰为
$$
 (1-z-z^2)^{d+1}(1-z)^{2d-1}(1+z)^d .
$$
因此有理数上的最短最终常系数递推阶数为 $5d+1$。
固定亏量后，所有列数上的整数同调挠群都被[同一个正整数消去](research/proofs/four-row-uniform.md)。
某个给定阶的素数幂循环直和因子一旦出现，就会在每个更大亏量和对应奇偶性的
一切充分大列数上[持续出现](research/proofs/four-row-torsion-propagation.md)。
四行网格是否存在挠元仍待解决。

**[PROVED，计算机辅助]** 末列通过任意边连接一个不相交的图 $H$，仍能分裂出
[一族悬挂分量](research/proofs/four-row-returns.md)。例如，10 列保证有
8 份 $\Sigma^{15}M(H)$ 和 339 份 $\Sigma^{14}M(H)$。
[保证保留的分量数](research/proofs/four-row-growth.md)按约 $2.285$ 的底数随列数指数增长。

**[PROVED，计算机辅助]** 取 $n=2m+\epsilon$，其中 $\epsilon=0,1$。
固定距最高维的层数 $j$，各域上的秩都按常数倍的
$m^{2j+\epsilon}\varphi^m$ 增长，$\varphi$ 为黄金比。
[前两项渐近公式](research/proofs/four-row-asymptotic.md)还说明，能明确分裂出的球面
所占比例趋于 1。把四行条带与 $H$ 作不交并，再从末列任意加边到 $H$，
[包含映射的核](research/proofs/four-row-attachments.md)在距原最高维 $j$ 层处
至多占原同调的 $O_j(1/n)$，即使 $H$ 随 $n$ 改变也成立。

**[PROVED，计算机辅助]** 给末列每个顶点各接一个新叶子就能同时达到所有维度的最大损失。
最高维[幸存的秩](research/proofs/four-row-boundary.md)恰好等于上述保证保留的分量数。
前五个奇数列的最高维损失依次为 $1,9,35,99,186$。

### 接缝产生的挠元

**[PROVED，计算机辅助]** 当 $n=3q+1$ 且 $q\ge1$ 时，加四条边 $(i,n)(5-i,1)$。
此时[首个非零同伦群和约化整数同调群](research/proofs/four-row-cyclic-bottom.md)
都在 $4q$ 维，均为 $\mathbb Z/3$。直连则为 $\mathbb Z^2$。证明覆盖全部 24 种行置换。
只要该维有挠元，就能从空间中分裂出一个 [Moore 空间](research/proofs/four-row-moore.md)
$S^{4q}\cup_3 e^{4q+1}$ 作为楔和分量。即使再任意加边，这个三阶同调类仍生成直和项。
用 `make check-four-lower` 可以复核。

**[PROVED，计算机辅助]** 九列半扭网格的[完整同伦型](research/proofs/four-row-nine.md)为
$$
 \bigvee^{3}S^{11}\vee\bigvee^{3764}S^{12}
 \vee\bigvee^{27}M(3,11)\vee\bigvee^2M(9,11),
$$
其中 $M(a,d)=S^d\cup_a e^{d+1}$。两种整数算法和模 $27$ 的第三种算法都检出了两个九阶直和项。

**[PROVED，计算机辅助]** 对直连和倒序相连两种接缝，固定亏量 $d\ge1$ 后，
[迹公式](research/proofs/four-row-trace.md)给出的既约分母都是
$(1-z-z^2)^{d+1}(1-z^2)^{2d+1}$。最短最终递推阶数为 $6d+4$。
列数充分大时，最高和次高两维整数同调都没有挠元。

**[PROVED，计算机辅助]** 令 $N=(n-d)/2$。当 $d/\sqrt N\to\tau$ 时，
[显式构造的球面](research/proofs/four-row-moving-pole.md)所占比例趋向
$e^{-\Delta\tau^2}$，其中 $\Delta\approx0.85333$。在 $2\le d=o(N)$ 范围内，
[闭合接缝的四条边](research/proofs/four-row-seam-loss.md)导致的损失比例渐近等于
$$
 (12-\sqrt5)\frac{d(d-1)}{(20+11\sqrt5)^2N^2}.
$$
开条带的[各域贝蒂数](research/proofs/four-row-thresholds.md)在 $d=o(N^{3/4})$
范围内渐近相等，误差对所有特征一致。

## 加边后仍然存在的同调类

**[PROVED，内部核查]** 对有 $N$ 个顶点、至少两个方向长度大于一的任意维长方体网格，
在 $\lceil(N-4)/3\rceil$ 维都存在一个球面类，即使补成完全图也仍然非零。
[证明](research/proofs/detection.md)还表明，四行偶数列网格的最高维同调在模三系数下全部保留。

当 $mn\equiv2\pmod3$ 且 $m,n\ge4$ 时，把匹配同调映到网格的普通循环空间，
[像恰好由有向面积模三为零的循环组成](research/proofs/grid-area.md)，维数为
$(m-1)(n-1)-1$。这是像的维数，同调本身可能更大。

## 完全图的底层同调

**[PROVED，内部复核]** 对 $n\ge12$，完全图匹配复形在
$\lceil(n-4)/3\rceil$ 维的[模三同调维数](research/proofs/complete-bottom.md)为

$$
\begin{cases}
\binom{n-1}{2}+1 & n\equiv0\pmod3,\\
1 & n\equiv1\pmod3,\\
3\binom n4-(n-3)\binom n2+2\binom{n-1}2-1 & n\equiv2\pmod3 .
\end{cases}
$$

余 2 时，[对称群表示](research/proofs/complete-modules.md)是两个简单 Specht 模
$S^{(n-2,1,1)}$ 与 $S^{(n-4,2,1,1)}$ 的直和再张量符号表示。余 0 时不可分解，
包含零子模和自身在内只有五个子模。第一条证明路线以 12 和 14 顶点为基例。
[第二条路线](research/proofs/complete-cuts.md)从换位和的恒等式出发，无须输入这两个秩，
并且在 14 个顶点处不用计算机即可证明 15 消去全部四维同调。
[文献核对](docs/complete-graphs.md)详细说明了与 Karasuma 2026 年 12 月预印本的交叉，
包括其工作已经蕴含的稳定范围单射性。

### 14 顶点的例外情形

**[PROVED，计算机辅助]** [整数同调计算](research/proofs/complete-fourteen.md)得到

$$
\widetilde H_4(M(K_{14});\mathbb Z)
\cong(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}.
$$

[Jonsson](https://arxiv.org/pdf/1203.5658v2#page=5) 已经算出了两个素数下的秩。
[Karasuma](https://doi.org/10.5281/zenodo.25632758) 已经确定其中的五扭部分。
这里给出一个[整数链证书](experiments/results/k14-filling.csv)，直接证明 15 倍生成循环是边界，
因此整个群的指数恰为 15。用 `make check-complete` 可核对证书和两个素数下的秩。

## 复现

用 Python 3.9 或更新版本在仓库根目录运行

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
python3 experiments/verification/check_support.py
python3 experiments/verification/check_graded_series.py
~~~

也可用 `make check` 一次运行上述计算、链映射检查与扭元验证。用 `make paper` 重新编译论文，需安装 Tectonic。
程序用逐列转移和删顶点递归两种算法交叉验证。另有三套整数链计算核验十列情形。项目使用人工智能辅助研究，
目前没有外部数学研究者的独立审稿，也没有宣称首次发现。

## 线图连通度的取等条件

**[PROVED，内部复核]** [Haxell、Narins 和 Szabó 第 5 节](docs/line-graphs.md)
前两个问题有统一的[取等判据](research/proofs/line-graph-equality.md)。给定任一
大小为 $rp$ 的最大匹配，把它分成 $p$ 个大小为 $r$ 的块，按可同时选取的横截边
划分连通分支，再做一次邻接检查。通过检查的选择数等于最低可能维数 $p-1$
上的整系数同调秩。对普通图，等价条件是存在一组互不交的四点路和四圈，
每条边都接触某条路的内点或完全落在某个圈的四点中，允许对角线。

**[REFUTED]** [第三问的两个方向都有反例](research/proofs/ryser-links.md)。
其中一个构造在删去任意一部后都会严格超过下界，且匹配数仍能被一致度整除。
奇数匹配数的上取整版本见下文。

## 单张图中的双指数挠元

**[PROVED，内部复核]** 对每个充分大的偶数 $N$，存在一张恰有 $N$ 个顶点
的平面三正则二部图，三连通、有哈密顿圈、没有非平凡的三边割，而且路宽有
统一常数上界。存在绝对常数 $c>0$，在 $|d-N/3|\le cN$ 的每个整数维数里，
同一张图都能同时实现所有阶不超过 $2^{cN}$ 的有限阿贝尔群的 Moore 空间楔和。
取互素的素数幂合并，得到双指数阶的单个挠元。见[同时实现定理](research/proofs/simultaneous.md)
与[精确顶点数构造](research/proofs/hamiltonian.md)。

[矩形网格的单个单形链接](research/proofs/box-links.md)也能容纳这种双指数阶挠元，
甚至可以固定宽度。非空单形的链接包含到整复形的映射经过可缩的闭星，
所以这种构造不能直接推出整张网格的同调有挠。

## 哪些空间能够出现

**[PROVED，内部复核]** [Barmak 在 2013 年文章第 49 页比较的两类同伦型](research/proofs/claw-free.md)确实不同。
四个不相交四圈组成的图取补图，得到连通无爪图。它的独立复形是四个
互不相交的圆，任何图的匹配复形都没有这个同伦型，即使允许平行边。
对简单图还有连通的区分例子，即环面与二维球面的楔和。最小的连通例子
用到了七点图的有限核查，较大的同族例子有纯理论证明。

[迭代悬挂定理](research/proofs/suspension.md)给出另一条共同限制。
若匹配数至少为 $(3^{k+1}-1)/2$，匹配复形至少是 $k$ 次悬挂。
无爪图独立复形以独立数代替匹配数也成立。图中若有大小为 $t$
的诱导匹配，匹配复形至少为 $t-1$ 次悬挂。

## 奇数匹配数的连通度

[英文论文，24 页](output/pdf/line-graph-connectivity.pdf) 汇集了四个取等问题、同伦分裂和挠群重数公式。

**[PROVED]** 匹配数为 $2k+1$ 时，[第四问的图论判据](research/proofs/odd-certificate.md)
判断何时连通度恰为 $k-1$。任选固定最大匹配，再找一组与它不共边的匹配，
删除后一组的端点。余图满足两类路与四圈条件之一就能取等，反之也成立。
一般图在 $k=1$ 时有[直接的基本群论证](research/proofs/odd-fundamental.md)，整个取等判据已无需枚举。

**[PROVED，计算机辅助]** [整系数分裂单射](research/proofs/odd-structure.md)
把任意规模的首层挠群归约到七点与十点的情形。[十点检查](research/proofs/second-ten.md)
覆盖 15,135,731 个带完美匹配的输入，允许同构重复。最低可能维数 $k$ 上的
同调群只可能有自由部分和若干个三阶循环因子。仅靠模三检测不能排除九阶挠元，
整数消元和分裂单射共同排除了这种扩张。

## 二阶同调与几何分裂

**[PROVED，计算机辅助]** [二阶同调的最小统一消去数](research/proofs/second-torsion.md)
也精确等于 $3$。图可有重边和自环，自环在顶点计两次。容量至少为二时
二阶同调总是自由的。普通匹配只有匹配数为四、五时才可能出现二阶挠元。
$K_{5,5}$ 给出经典的三阶下界。

若匹配数为 $2k+1\ge5$，最低可能维数 $k$ 上的全部同调可在原空间中
[同时拆出为球面和三阶 Moore 空间的楔和](research/proofs/odd-splitting.md)。
给定任一非零挠元，都能找到一次删除端点的投影使它在七点或十点图与若干四圈
的匹配复形上仍非零。匹配数为五时还有[完整的四维楔和描述](research/proofs/second-homotopy.md)，
其中三阶同调里可能出现的挠因子阶数仍待确定。

## 高维盒子与极大匹配

**[PROVED，计算机辅助]** 对 $2\times(3a+2)\times n$，无论两个长边多长，
[两层递推](research/proofs/two-layer.md)都给出精确同伦深度
$\lceil(N-4)/3\rceil$，其中 $N$ 是顶点数。沿 $n$ 方向直连或半扭转闭合也成立。
另一批结果覆盖[八点截面](research/proofs/closed.md)和[五棱柱截面](research/proofs/c5-closed.md)。

**[PROVED，内部复核]** 路与圈的笛卡尔积只要至少两个方向非平凡，
[任何极大匹配都至少有 $\lceil N/3\rceil$ 条边](research/proofs/saturation.md)。
若 $3\mid N$，能取 $N/3$ 当且仅当所有圈都是偶圈，或至少一个圈长是三的倍数。
这给出任意维数的单形面大小下界。一般高维情形的链接连通度仍未确定。

## 挠元的极小图与重数

**[PROVED，计算机辅助]** 使二阶同调出现挠元的子图极小简单图恰有
[235 种](research/proofs/second-cores.md)，允许平行边再多一种。
它们都含至多十个顶点的 $K_{3,3}$ 细分。由此平面图任意统一容量下的
一、二阶同调都是自由群。单张图含禁图未必有挠元，这个判据直接适用于
对子图封闭的图族。

固定匹配数 $2k+1\ge5$ 并考察第 $k$ 阶挠元时，[子图极小图](research/proofs/odd-obstructions.md)
每次恰有 228 种，允许重边也一样。[非负求和公式](research/proofs/odd-rank.md)
给出三阶循环因子的精确重数。每一项只需查看删去一组匹配端点后的四圈和
七点或十点小图。公式来自一个同时适用于所有维数的空间楔分解。

### 四行网格的任意接缝

[57 页英文论文](output/pdf/four-row-closures.pdf) · [源码及阅读指引](paper/four) · [独立核对](research/reviews/four-row-closures.md)

**[PROVED，计算机辅助]** 对 $n\ge3$，只要首尾两列之间增加的边两两无公共端点，
开条带的[全部最高非零维球面](research/proofs/four-row-seam-top.md)都能在闭合后分出。
闭合后还可能出现更高维同调。对更低维的群，
[各接缝的损失公式](research/proofs/four-row-partial-seams.md)表明，
只有排列 2413 和 3142 的全部四条边一起出现时，才会在所有真子集的损失之外产生新的主项。

论文还给出 208 种非空接缝闭合后的秩公式。偶数长度 $2m$ 足够大时，
上述两种特殊接法的最高维秩恰为 $2F_{m+2}+2$，闭合前为 $F_{m+1}$。
[十六种排列](research/proofs/four-row-moore-growth.md)下能分出指数多个三阶 Moore 空间。
固定亏量 $d\ge3$，取 $n=2m+(d\bmod 2)$，所构造的空间数与
三阶初等因子的总重数都与 $m^{d-3}\varphi^m$ 同阶，$\varphi$ 为黄金比。
直接接法和倒序接法都不在这十六种排列中。这里也没有假定普通开网格出现挠元。

### 高围长正则图

**[PROVED，内部复核]** [构造定理](research/proofs/high-girth.md)给出一族含哈密顿圈的
$r$ 正则、$r$ 顶点连通二分图，$r\ge3$ 固定。每个充分大的偶数顶点数 $N$ 都能取到，
最短圈长至少为 $\log_{r-1}N-O_r(1)$。在 $N/3$ 附近一段长度为
$\Omega_r(N/\log N)$ 的维数区间内，各同调群都含有阶至少为
$2^{2^{c_r N/\log N}}$ 的元素。若只要求围长超过给定常数，内层指数可以取 $c_{r,g}N$。
[生成器](experiments/scripts/high_girth.py)与证明分开，运行 `make check-high-girth` 可检验四个实例。

### 平面图与部分闭合

[21 页论文](output/pdf/planar-path-spheres.pdf)证明了平面图中指定的三点路径分拆给出的球面可以收缩出来。把一个方向的直线接缝逐行加上时，除四点和八点小矩形外，有两个共同的球面楔因子，且整套分裂与所有包含映射相容。中间图还可以有更低维的球面。对 $(4k+1)\times4$ 矩形只闭合偶数行，同伦深度恰为 $5k$，这一维至少有 $2^k$ 个球面楔因子。[小规模复核与推广](research/proofs/alternating-rows.md)给出了相应的构造。

### 完全图与棋盘复形

[52 页论文及复现方法](paper/complete)给出了完全图底同调的另一套证明，并研究了
[Karasuma 第 7 节问题 (6)](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=17)
所问的两个完整素主群。原文已找到指定的简单因子，仓库中的证明进一步排除其他因子并确定指数。
例如在完全图 $K_{23}$ 上，八维同调的 7 主部分为 $(\mathbb Z/7)^{3456026}$。
详见[与已有结果的比较](docs/complete-graphs.md)。

**[PROVED，内部审查]** 棋盘有 $t+x$ 行、$t+y$ 列，取约化整数同调的第 $t-1$ 维。
固定 $x,y\ge2$ 和奇素数 $p\le x+y-1$。出现 $p$ 挠元的充要条件为

$$
t\ge \min_{\substack{a+b=p-1\\a,b\ge1}}(bx+ay-ab).
$$

等号处的完整素主群是初等阿贝尔群，每个取到最小值的数对给一个简单直和项。
当 $t<xy$ 时群有限，这一判据列出全部奇素因子。
当 $t\ge xy$ 时，判据没有排除 $p\ge x+y$ 的素数。
另有[整数链截面](paper/complete/chess-support.tex)和[同伦分裂](paper/complete/chess-geometric.tex)两套延续论证。
棋盘中有一个小的几何例外，三乘四棋盘是环面。
