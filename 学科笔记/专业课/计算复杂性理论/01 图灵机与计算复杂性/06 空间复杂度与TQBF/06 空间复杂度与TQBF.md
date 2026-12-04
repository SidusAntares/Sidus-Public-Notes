---
course: 计算复杂性理论
part: 图灵机与计算复杂性
lecture: 6
tags: [计算复杂性理论]
---

# Lecture 6｜空间复杂度与TQBF

本讲将资源度量从执行步数转换为同时使用的纸带单元数量。时间累积消耗，空间则可以在中间结果不再需要时复用，因此长时间运行并不必然要求同样规模的存储。课件第 6–10 页采用单带模型且假定空间界 $s(N)\ge N$；后续对数空间章节将改用只读输入带与可读写工作带，以避免输入本身占用线性工作空间。

## 空间复杂度及其与时间复杂度的联系

若 DTM 对所有长度为 $N$ 的输入均停机，且最多使用 $s(N)$ 个纸带单元，则称其在空间 $s(N)$ 内运行。对于 NTM，要求每条分支停机且所用空间均不超过该界；空间取各分支中的最大值，而不是整棵计算树所有节点的存储总和。定义：

$$
\begin{aligned}
SPACE(s(N))&=\{A\mid \exists\text{ DTM deciding }A\text{ in }O(s(N))\text{ space}\},\\
NSPACE(s(N))&=\{A\mid \exists\text{ NTM deciding }A\text{ in }O(s(N))\text{ space}\}.
\end{aligned}
$$

$$
PSPACE=\bigcup_{k\ge1}SPACE(N^k),\qquad NPSPACE=\bigcup_{k\ge1}NSPACE(N^k).
$$

多带图灵机使用固定数量的纸带，单带模拟只需把各纸带内容与头位置编码在同一纸带上。若原机器使用 $O(s)$ 空间，则编码长度仍为 $O(s)$，即使扫描增加时间也不增加空间的增长阶。因此多项式空间类同样具有合理模型下的稳定性。

![纸带的使用范围与空间复杂度定义](images/space_tape.png)

*图：纸带的使用范围与空间复杂度定义（Lecture 6，第 6 页）*

对 $s(N)\ge N$，有基本关系：

$$
TIME(s(N))\subseteq SPACE(s(N))\subseteq TIME(2^{O(s(N))}).
$$

第一个包含关系来自每一步至多访问常数个新单元。第二个关系来自格局计数：若确定性机器最多使用 $s$ 个单元，状态数和纸带字母表大小固定，其格局数量上界为 $|Q|\cdot O(s)\cdot |\Gamma|^{O(s)}=2^{O(s)}$。确定性判定器若在同一输入上重复格局，之后的行为将完全重复，因而无法停机。故停机计算的步数不超过格局数，从而获得指数时间上界。这个论证依赖确定性与停机条件，不能直接把非确定性整棵计算树的节点数代入。

![有限空间下的格局数量与停机时间上界](images/config_count.png)

*图：有限空间下的格局数量与停机时间上界（Lecture 6，第 14 页）*

## P、NP、coNP 与 PSPACE

由时间到空间的包含关系直接得到 $P\subseteq PSPACE$。对于任意 NP 语言，可在多项式空间内确定性枚举所有多项式长度证书，逐个运行验证器，复用同一工作区；存在通过验证的证书即接受，否则全部枚举完后拒绝。因此 $NP\subseteq PSPACE$。课件采用 SAT 的枚举算法以及 Cook–Levin 归约给出相同结论：SAT 只需保存当前赋值与公式求值状态；任意 NP 语言都可归约到 SAT，先计算多项式大小归约输出，再执行 SAT 判定器，总空间仍为多项式。

定义 $coNP=\{A\mid \overline A\in NP\}$。$coNP$ 不表示 NP 在所有语言中的集合差，也不意味着其中语言都不属于 NP。例如 TAUTOLOGY 判定布尔公式在所有赋值下为真，其补问题存在使公式为假的赋值，具有多项式长度证书，故 $TAUTOLOGY\in coNP$。确定性空间类对补运算封闭：交换判定器的接受、拒绝状态即可，不增加渐近空间。因此由 $NP\subseteq PSPACE$ 得 $coNP\subseteq PSPACE$，并有 $P\subseteq NP\cap coNP$。

![P、NP、coNP 与 PSPACE 的可能关系](images/space_class_relationships.png)

*图：P、NP、coNP 与 PSPACE 的可能关系（Lecture 6，第 16 页）*

> [!important] 包含关系与开放问题
> 上述关系尚不能断言 $NP\ne PSPACE$ 或 $NP\ne coNP$；也不能把 $P=NP$ 直接推广为 $P=PSPACE$。若 $P=PSPACE$，则夹在其中的 NP 和 coNP 都等于 P。图示中的严格间隔应当理解为待证的可能结构，而非已经证明的结论。

Office Hour 3 第 24–28 页把这组关系用于 PSPACE-hard 和 MIN-FORMULA。PSPACE-hard 指任意 $A\in PSPACE$ 都能多项式时间归约至目标语言；由 $NP\subseteq PSPACE$，任一 PSPACE-hard 语言必为 NP-hard。反过来，若假设每个 NP-hard 语言均为 PSPACE-hard，选取 SAT（NP-complete），则任意 PSPACE 语言可归约到 SAT，得到 $PSPACE\subseteq NP$，从而 $NP=PSPACE$。这里使用的是 NP 对多项式时间归约的向下封闭性。

MIN-FORMULA 的输入为布尔公式 $\phi$，要求不存在具有相同变量集合、与其在全部赋值上等价、且编码长度更短的公式 $\psi$。判定两个公式是否等价，可检查变量集合相同并验证异或公式 $(\phi\land\neg\psi)\lor(\neg\phi\land\psi)$ 不可满足。对于非极小公式，存在更短的等价公式作为见证；若 $P=NP$，异或公式可满足性及其补均可在 P 中判定，因此非极小性有多项式时间验证器，属于 NP=P。再利用 P 对补集封闭，得到 MIN-FORMULA 属于 P。无条件证明 MIN-FORMULA 属于 PSPACE 时，逐个枚举所有长度小于 $|\phi|$ 的合法公式，并逐个枚举变量赋值检测等价性，找到更短等价式即拒绝；候选公式和当前赋值均只需要多项式空间，遍历可以复用空间。因此该语言属于 PSPACE，而不是直接由一个未经证明的 MIN-FORMULA 属于 NP 推出。

## 量化布尔公式与递归空间复用

量化布尔公式（QBF）在布尔公式前加入存在量词 $\exists$ 和全称量词 $\forall$。闭 QBF 的所有变量均被量词约束。TQBF 是所有为真的闭量化布尔公式构成的语言。例如 $\forall x\exists y\ (x\leftrightarrow y)$ 为真，因为任意 $x$ 均可选择相同的 $y$；$\exists y\forall x\ (x\leftrightarrow y)$ 为假，因为一个固定的 $y$ 无法同时等于两个不同的 $x$。量词顺序决定后面的变量选择能否依赖前面的选择。

![量词布尔公式的定义与例子](images/qbf_quantifiers.png)

*图：量词布尔公式的定义与例子（Lecture 6，第 20 页）*

判定 TQBF 时，按量词顺序递归赋值。若首量词为 $\exists x$，递归计算 $x=0$ 与 $x=1$ 两个分支，只要至少一个为真即可返回真；若首量词为 $\forall x$，只有两个分支均为真才返回真。到达无量词的布尔公式时，按当前完整赋值直接求值。可写为

$$
\begin{aligned}
Eval(\exists x\,\psi)&=Eval(\psi[x=0])\lor Eval(\psi[x=1]),\\
Eval(\forall x\,\psi)&=Eval(\psi[x=0])\land Eval(\psi[x=1]).
\end{aligned}
$$

其中 $Eval$ 表示递归的布尔结果。深度优先实现先计算一个分支，将其返回值保留，再复用工作区计算另一个分支，而不是存储整棵计算树。若公式有 $m$ 个量词，递归深度至多 $m\le N$；保存当前赋值、每层的分支标志和公式扫描位置等需要多项式空间。即使直接每层复制一份 $O(N)$ 的公式也仅使用 $O(N^2)$ 空间，使用共享公式与赋值数组还可以降低开销。最坏时间可能指数增长，但这不妨碍得到 $TQBF\in PSPACE$。

![量词递归树与逐层空间复用](images/qbf_recursion.png)

*图：量词递归树与逐层空间复用（Lecture 6，第 22 页）*

> [!note] 空间分析的统一原则
> 深度优先搜索的空间取决于同时存在的递归栈帧及每帧保存的数据。不能将所有曾经执行过的节点数相加当作空间。第七讲的 LADDER 与 Savitch 定理将进一步利用这一性质。
