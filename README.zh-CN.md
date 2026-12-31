# 三行网格图的匹配复形

[English](README.md) · [证明](research/proofs/euler.md) · [研究状态](STATUS.md) · [文献核查](docs/literature_review.md)

在三行 $n$ 列的普通矩形网格上，每条边代表复形的一个顶点。
任意一组两两不共端点的边构成一个单形。这个空间是否总与若干个
$(n-1)$ 维球面的楔和同伦等价？这是 [Chauhan、Sharma 和 Shukla
于 2026 年提出的猜想 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)。

**[REFUTED] 猜想有反例。** 当 $n=17$ 时，约化欧拉示性数为 $-320$，
而任意多个 16 维球面的有限楔和的约化欧拉示性数都非负。
[六状态递推](research/proofs/euler.md)可以手工核对。它没有排除
不同维球面的楔和，也不能单独确定首次出现异常同调的列数。
[Lean 4 形式化](formalization/lean)已从端点冲突条件出发，核验匹配计数、六状态递推和
第 17 列的符号矛盾。拓扑学推论见书面证明。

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

**[PROOF-CANDIDATE]** [几何实现](research/proofs/homotopy-type.md)进一步给出了全部同伦型的候选证明。
它解释了这些整数何以恰好是球面楔和中各维球面的个数。见[内部审查记录](research/reviews/first-review.md)。

用 Python 3.9 或更新版本在仓库根目录运行

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
python3 experiments/verification/check_support.py
python3 experiments/verification/check_graded_series.py
~~~

程序用逐列转移和删顶点递归两种算法交叉验证。另有三套整数链计算核验十列情形。项目使用人工智能辅助研究，
目前没有外部数学研究者的独立审稿，也没有宣称首次发现。
