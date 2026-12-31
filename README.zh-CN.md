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

用 Python 3.9 或更新版本在仓库根目录运行

~~~sh
python3 experiments/verification/check_euler.py
~~~

程序用逐列转移和删顶点递归两种算法交叉验证。项目使用人工智能辅助研究，
目前没有外部数学研究者的独立审稿，也没有宣称首次发现。
