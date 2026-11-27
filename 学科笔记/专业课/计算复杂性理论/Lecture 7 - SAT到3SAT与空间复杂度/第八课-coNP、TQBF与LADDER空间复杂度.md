---
tags:
  - 计算复杂性理论
  - 第八课
  - coNP
  - PSPACE
  - TQBF
  - LADDER
  - 空间复杂度
---

# 第八课：coNP、TQBF 与 LADDER 中的空间复用

本节课沿着“空间复杂度允许重复利用工作区”这一主线展开。前半部分先由确定性空间复杂度对补集封闭，得到 $coNP\subseteq PSPACE$，随后以真量化布尔公式 TQBF 为例说明指数规模的搜索树并不必然要求指数空间；后半部分通过字符串梯子 LADDER 对比非确定性搜索与确定性递归搜索，进一步展示“时间可以很大，但只要中间状态按顺序计算并复用，就可以将空间控制在多项式范围内”的基本方法。

## coNP 与 PSPACE 的关系

对于语言 $A$，记其补语言为 $\overline A$。课堂采用的定义为

$$
coNP=\{\overline A\mid A\in NP\}.
$$

因此，若 $A\in coNP$，则 $\overline A\in NP$。一个典型例子是 $\overline{HAMPATH}$：HAMPATH 属于 NP，所以其补问题属于 coNP。TAUTOLOGY 也体现了相同的量词结构：

$$
TAUTOLOGY=\{\langle\phi\rangle\mid \forall x,\ \phi(x)=True\}.
$$

其补条件是存在一个赋值使公式为假，即

$$
\exists x,\ \phi(x)=False.
$$

这类“存在一个反例”的条件可以由一个赋值作为 certificate，并在多项式时间内验证，因此补问题具有 NP 风格的存在性验证结构。

![[01_coNP与TAUTOLOGY.jpg]]

> [!warning] 术语区分
> 课堂图片把“存在一个赋值使 $\phi$ 为假”标在 `UNSAT` 附近。按复杂性理论中的标准术语，**UNSAT** 通常表示“$\phi$ 没有任何满足赋值”，即 $\forall x,\phi(x)=False$，它是 SAT 的补语言；而 $\exists x,\phi(x)=False$ 是 TAUTOLOGY 的补条件，通常可理解为 non-tautology。做课堂题时应优先依据题目给出的正式定义，笔记中保留这一术语差异以避免与 SAT/UNSAT 的标准定义混淆。

要证明 $coNP\subseteq PSPACE$，关键是把前面已经得到的 $NP\subseteq PSPACE$ 与确定性空间类对补集封闭结合起来。若 $A\in coNP$，则 $\overline A\in NP\subseteq PSPACE$。对一个确定性图灵机而言，只要它对所有输入都停机，就可以交换 accept 与 reject 状态得到补语言的判定器，而且不会增加渐近空间，因此

$$
PSPACE=coPSPACE.
$$

由 $\overline A\in PSPACE$ 得到 $A\in coPSPACE=PSPACE$，从而

$$
\boxed{coNP\subseteq PSPACE}.
$$

![[02_coNP包含于PSPACE证明.jpg]]

这个证明的重点并不是构造新的搜索算法，而是使用“**确定性空间对补集封闭**”这一结构性质。它也解释了时间复杂度与空间复杂度中的一个差别：对确定性判定器交换 accept/reject 很直接，因此 PSPACE 天然对补集封闭；对于 NP 与 coNP，则不能由同样的简单交换立即得到 $NP=coNP$。

## TQBF：量词语义与递归空间复用

量化布尔公式 QBF（Quantified Boolean Formula）是在布尔公式前加入存在量词 $\exists$ 与全称量词 $\forall$ 的公式。当所有变量都被量词约束时，公式不再依赖外部自由变量赋值，而是整体具有确定的真值。量词的先后次序决定变量之间是否允许依赖。例如课堂中的两个公式使用同一内部布尔表达式

$$
f(x,y)=(x\lor y)\land(\neg x\lor\neg y),
$$

但

$$
\phi_1=\forall x\exists y\,f(x,y)
$$

为真，因为在看到 $x$ 的取值后可以选择相应的 $y$；而

$$
\phi_2=\exists y\forall x\,f(x,y)
$$

为假，因为 $y$ 必须先固定，随后同一个 $y$ 要同时适用于所有 $x$。因此，$\forall x\exists y$ 中的 $y$ 可以依赖于 $x$，而 $\exists y\forall x$ 中的 $y$ 必须是统一选择。量词取反遵循

$$
\neg\exists x\,\psi\equiv\forall x\,\neg\psi,
\qquad
\neg\forall x\,\psi\equiv\exists x\,\neg\psi.
$$

![[03_QBF定义与量词顺序.jpg]]

真量化布尔公式问题定义为

$$
TQBF=\{\langle\phi\rangle\mid \phi\text{ 是取值为真的 QBF}\}.
$$

证明 $TQBF\in PSPACE$ 时，课件采用递归求值。若公式已经没有量词，则对当前无自由变量的布尔公式直接计算真值；若最外层是存在量词，则两个分支只要有一个为真即可；若最外层是全称量词，则两个分支必须都为真。可写成

$$
Eval(\exists x\,\psi)=Eval(\psi[x\leftarrow True])\lor Eval(\psi[x\leftarrow False]),
$$

$$
Eval(\forall x\,\psi)=Eval(\psi[x\leftarrow True])\land Eval(\psi[x\leftarrow False]).
$$

![[04_TQBF递归判定算法.jpg]]

如果只看展开后的递归树，一个含 $q$ 个量词的公式可能产生约 $2^q$ 个叶节点，因此运行时间可以是指数级。但空间复杂度并不要求同时保存整棵树。算法可以先完整计算一个子调用，得到一个真假结果后释放其工作区，再用同一片空间计算另一个子调用。递归深度等于量词数，最多为输入长度 $N=|\phi|$。课件把每层递归额外记录的当前变量真值视为常量空间，因此得到总空间 $O(N)$，从而

$$
TQBF\in SPACE(N)\subseteq PSPACE.
$$

![[05_TQBF空间分析.jpg]]

> [!note] 关于“每层递归只用常量空间”
> 这里不能理解成“为 $x=True$ 和 $x=False$ 各复制一份完整公式并同时保留”。那样会把不必要的公式副本叠加到递归栈中。课件的空间复用语义是：原公式或当前表示不重复复制，只记录当前量词的取值/控制状态，并在两个分支之间复用同一个工作区。核心结论是**搜索树大小决定时间，而当前递归路径上的状态决定空间**。

## SPACE、NSPACE 与 LADDER 的非确定性搜索

对输入规模 $N$，若确定性图灵机 $M$ 对所有输入都停机，且最多使用 $f(N)$ 个带单元，则称其运行空间为 $f(N)$。相应地，$SPACE(f(N))$ 是可由确定性图灵机在 $O(f(N))$ 空间中判定的语言类；$NSPACE(f(N))$ 则要求存在非确定性图灵机，并且其**所有分支都停机，每一个分支分别最多使用 $O(f(N))$ 空间**。多项式空间类定义为

$$
PSPACE=\bigcup_k SPACE(N^k),
\qquad
NPSPACE=\bigcup_k NSPACE(N^k).
$$

![[06_SPACE与NSPACE定义.jpg]]

![[09_空间复杂度的图灵机定义.jpg]]

LADDER 问题给出一个字符串集合 $B$ 以及两个等长字符串 $u,v$。所有字符串长度记为 $M$，若存在序列

$$
y_1,y_2,\ldots,y_k\in B
$$

满足 $y_1=u$、$y_k=v$，并且每一对相邻字符串只在一个符号位置上不同，则称它们形成一条 ladder。于是

$$
LADDER=\{\langle B,u,v\rangle\mid \exists\text{ 从 }u\text{ 到 }v\text{ 的 ladder}\}.
$$

等价地，可以把 $B$ 中的每个字符串看成隐式图中的一个顶点，两个字符串若只差一个符号就连边，LADDER 就是在这个隐式图中判断 $u$ 到 $v$ 的可达性。课堂给出的输入规模关系为

$$
N=(|B|+2)M.
$$

![[07_LADDER定义与示例.jpg]]

证明 $LADDER\in NSPACE(N)$ 时，非确定性算法只维护一个“当前字符串” $y$。初始令 $y=u$，随后每一步非确定性地改变 $y$ 的一个符号；若新字符串不属于 $B$，当前分支立即拒绝；若到达 $v$，当前分支接受。为了保证所有分支最终停机，需要设置迭代上界。长度为 $M$ 的字符串总数至多为

$$
t=|\Sigma|^M,
$$

如果一条 ladder 存在，就可以删除其中的循环而得到不重复顶点的 ladder，因此没有必要走超过所有可能字符串数量的步数。计数器 $\tau$ 使用二进制记录，所需空间为

$$
O(\log t)=O(M\log|\Sigma|).
$$

再加上当前字符串 $y$ 的 $O(M)$ 空间以及输入表示，在固定字母表下总空间仍为 $O(N)$，从而

$$
\boxed{LADDER\in NSPACE(N)}.
$$

![[08_LADDER的NSPACE算法.jpg]]

> [!important] 非确定性空间按“单个分支”计量
> NTM 可以产生很多计算分支，但空间复杂度不是把所有分支的内存加起来。每个分支只保存自己的当前 $y$、计数器和控制信息；证明 $NSPACE(f(N))$ 时关注的是所有分支中最大的单分支空间。这个定义允许时间非常大，而空间仍保持很小。

## LADDER 的确定性递归与 $O(N^2)$ 空间

为了把上述非确定性搜索改写为确定性过程，课件引入 Bounded LADDER：

$$
BL=\{\langle B,u,v,b\rangle\mid u\text{ 到 }v\text{ 存在长度至多 }b\text{ 的 ladder}\}.
$$

递归算法的核心是“猜中点”改成“枚举所有可能中点”。当 $b=1$ 时，直接检查 $u,v\in B$ 且它们至多相差一个符号；当 $b>1$ 时，依次枚举所有长度为 $M$ 的候选字符串 $w$，递归判断从 $u$ 到 $w$ 是否能在约 $b/2$ 步内到达，以及从 $w$ 到 $v$ 是否能在约 $b/2$ 步内到达。若存在某个 $w$ 使两次递归都接受，则接受，否则在所有候选均失败后拒绝。这个构造把一条长度至多 $b$ 的路径不断二分，递归参数依次变为 $b/2,b/4,b/8,\ldots$。

![[10_Bounded_LADDER递归算法.jpg]]

![[11_LADDER递归树与深度.jpg]]

对原 LADDER 实例，取最大必要路径长度上界 $t=|\Sigma|^M$。递归深度满足

$$
\log t=\log |\Sigma|^M=M\log|\Sigma|=O(M)\le O(N).
$$

每层需要保存当前的 $u,v,w,b$ 以及枚举状态等信息，课件按 $O(N)$ 空间估计。由于递归采用深度优先方式，两次子调用以及不同候选 $w$ 之间都可以复用工作区，不需要把整棵递归树同时保存在内存中。因此总空间为

$$
O(N)\times O(N)=O(N^2),
$$

于是

$$
\boxed{LADDER\in SPACE(N^2)\subseteq PSPACE}.
$$

![[12_LADDER确定性空间分析.jpg]]

> [!note] 形式化边界
> 课件直接写递归上界 $b/2$。若需要严格处理 $b$ 为奇数的情况，可以把初始上界向上补到不小于 $|\Sigma|^M$ 的最近一个 $2$ 的幂，再逐层对半；这只改变常数/倍数级的路径上界，不影响 $O(N^2)$ 的空间结论。

本节的统一视角是：$TQBF$ 与 LADDER 都可能隐含指数规模的搜索过程，但空间复杂度只要求保存“当前正在处理的局部状态”。TQBF 沿量词递归时只保留一条递归路径；非确定性 LADDER 每个分支只保留一个当前字符串；确定性 LADDER 虽然必须枚举所有中点，但可以逐一枚举、递归、回收并复用工作区。于是“指数时间”与“多项式空间”并不冲突，这也是后续理解更一般的非确定性空间与确定性空间关系时最重要的技术直觉。


3.ladder属于pspace
确定图灵机一定是走完上面的分支且失败，回溯再走下面的分支
空间不变，深度确定

4.npspace＝pspace
savitch定理证明
fn大于等于n，是讨论空间复杂度分析强制的前提，使用的空间一定比输入空间大
核心思想使用tableau进行分解
不断分解直到一步转移，然后直接判断这一步转移是否合法
每个configuration都最多使用fn，cmid用fn的空间
如果不是都接受就继续重复
算初始到最终格局t步，最多状态数乘控制头位置可能数fn乘每个位置纸带字符所有可能情况
证明了子集关系

从左向右推，由于space n2k次方属于paspace得证
从右往左TM与NTM转换关系