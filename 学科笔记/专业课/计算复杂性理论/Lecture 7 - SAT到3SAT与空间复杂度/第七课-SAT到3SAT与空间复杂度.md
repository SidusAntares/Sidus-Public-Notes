# 第七课：SAT 到 3SAT 与空间复杂度

本节前半部分完成时间复杂度章节中一个关键归约：证明 $SAT\le_p 3SAT$，由此说明 3SAT 的 NP-complete 性质；后半部分开始从“运行了多少步”转向“同时占用了多少纸带单元”，引入空间复杂度、$SPACE/NSPACE$、$PSPACE$，并讨论时间与空间之间的基本包含关系。课堂速记中容易混淆的 SAT、3SAT、DOUBLE-SAT 也在这里统一整理，以避免把“公式的语法限制”和“满足赋值的数量限制”混为一谈。

## SAT、DOUBLE-SAT 与 3SAT 的统一定义，以及 $SAT\le_p3SAT$

先固定“可满足”的含义。对布尔公式 $\phi$，若至少存在一种变量赋值 $a$ 使得 $\phi(a)=True$，则称 $\phi$ **可满足（satisfiable）**。SAT 是一般布尔公式上的可满足性判定问题：

$$
SAT=\{\phi\mid \exists a,\ \phi(a)=True\}.
$$

DOUBLE-SAT 改变的是**满足赋值的数量条件**，它要求至少存在两个彼此不同的满足赋值：

$$
DOUBLE\text{-}SAT
=\{\phi\mid \exists a_1\neq a_2,\ \phi(a_1)=\phi(a_2)=True\}.
$$

3SAT 改变的则不是解的数量，而是**输入公式的语法形式**。literal 是变量 $x_i$ 或其否定 $\neg x_i$；clause 是若干 literal 的析取；CNF 是若干 clause 的合取。本课程采用的 3CNF 定义要求每个 clause 恰好由 3 个 literal 构成，因此

$$
3SAT=\{\phi\mid \phi\text{ 是 3CNF 且 }\exists a,\ \phi(a)=True\}.
$$

> [!important] 三个问题最容易混淆的点
> SAT 与 3SAT 都只要求“至少一个满足赋值”；3SAT 中的“3”表示**每个 clause 有 3 个 literal**，不是三个变量，也不是三个满足赋值。DOUBLE-SAT 中的 “DOUBLE” 才是在限制满足赋值的数量，即至少两个不同解。

因此，若把三个问题并排看，SAT 是“一般布尔公式 + 至少一个解”，3SAT 是“3CNF + 至少一个解”，DOUBLE-SAT 是“一般布尔公式 + 至少两个解”。此前课堂中从 SAT 证明 DOUBLE-SAT 的典型构造

$$
\phi' = \phi\land(x\lor\neg x)
$$

正是利用新变量 $x$ 的两种取值，把原来的任意一个满足赋值复制成两个不同满足赋值。这里与本节的 $SAT\le_p3SAT$ 目标不同：本节要保持的是“是否可满足”，同时把公式改写成受限的 3CNF 形式。

![[images/01_sat_to_3sat_intro.jpg]]

课堂中的归约方向应记为

$$
\boxed{SAT\le_p3SAT}.
$$

给定 SAT 实例 $\phi$，目标是在多项式时间内构造 3CNF 公式 $\phi'$，使得

$$
\boxed{\phi\text{ 可满足}\iff\phi'\text{ 可满足}}.
$$

这里有一个容易记反的细节：**整个归约只要求保持可满足性，不要求 $\phi$ 与 $\phi'$ 在逻辑上等价。** 原因是构造过程中会引入新变量，$\phi$ 与 $\phi'$ 已经不是同一变量集合上的布尔函数。更准确的术语是二者是 *equisatisfiable*。另一方面，在把局部约束改写成 clause 时仍然会使用标准逻辑等价式，例如 $A\to B\equiv\neg A\lor B$；“归约整体不要求逻辑等价”和“局部公式可以用逻辑等价变形”并不矛盾。

具体构造先把公式写成语法树。以课堂例子

$$
\phi=((a\land b)\lor c)\land(\neg a\lor b)
$$

为例，为内部运算节点分别引入新变量 $z_1,z_2,z_3,z_4$，使它们表示相应子公式的真值。可以理解为

$$
z_1=a\land b,\qquad
z_2=z_1\lor c,\qquad
z_3=\neg a\lor b,\qquad
z_4=z_2\land z_3.
$$

![[images/02_formula_tree.jpg]]

对每个局部二元运算，只需约束“父节点变量的真值必须与两个子节点经过该运算后的真值一致”。例如 $z=a\land b$ 时，真值表的四行可分别写成四个蕴含：

$$
(a\land b\to z)
\land(\neg a\land b\to\neg z)
\land(a\land\neg b\to\neg z)
\land(\neg a\land\neg b\to\neg z).
$$

利用 $A\to B\equiv\neg A\lor B$，它们可以直接改写为四个 3-literal clauses：

$$
(\neg a\lor\neg b\lor z)
\land(a\lor\neg b\lor\neg z)
\land(\neg a\lor b\lor\neg z)
\land(a\lor b\lor\neg z).
$$

对 $z=a\lor b$ 也做同样处理。其核心并不是枚举整条公式的所有变量赋值，而是把语法树拆成常数大小的“局部一致性约束”，每个运算节点只产生常数个 clause。

![[images/03_local_constraint_truth_table.jpg]]

最后还要强制语法树根节点代表的整条公式为真。若根变量为 $z_4$，可以使用

$$
z_4\lor z_4\lor z_4
$$

作为一个 3-literal clause。于是，如果原公式的语法树包含 $k$ 个二元 $\land/\lor$ 运算节点，课堂构造为每个节点产生 4 个 clause，再加 1 个根节点约束，总规模为

$$
4k+1.
$$

因此输出规模只按输入公式大小线性增长，归约本身可在多项式时间完成。若 $\phi$ 可满足，把原变量的满足赋值向上计算即可为所有 $z_i$ 赋值，使所有局部约束和根约束同时成立；反过来，若构造出的 3CNF 可满足，所有局部约束保证各 $z_i$ 与其对应子公式一致，而根节点又被强制为真，因此原公式也可满足。由此得到

$$
\phi\in SAT\iff f(\phi)\in3SAT,
$$

即 $SAT\le_p3SAT$。结合 $3SAT\in NP$，可得 3SAT 是 NP-complete。

![[images/04_3cnf_encoding.jpg]]

> [!note] 归约证明的固定检查项
> 需要同时检查三件事：构造 $f$ 可在多项式时间内完成；YES 实例保持，即 $\phi\in SAT\Rightarrow f(\phi)\in3SAT$；NO 实例也保持，等价地证明反向 $f(\phi)\in3SAT\Rightarrow\phi\in SAT$。仅说明“生成了 3CNF”还不足以构成完整归约证明。

## 空间复杂度与时间—空间关系

时间复杂度统计计算路径经过了多少步；空间复杂度统计计算过程中**最多同时占用多少纸带单元**。按照课堂采用的一带图灵机模型，设输入规模为 $N$，并取 $f(N)\ge N$。若确定型图灵机 $M$ 对所有长度为 $N$ 的输入都停机，且任意时刻最多使用 $f(N)$ 个纸带单元，则称 $M$ 在空间 $f(N)$ 中运行。对 NTM，则要求所有 branch 都停机，并且每一条 branch 使用的纸带单元数都不超过 $f(N)$。

![[images/05_space_definition.jpg]]

由此定义

$$
SPACE(f(N))=
\{A\mid \exists\text{ DTM }M\text{ 决定 }A,\ M\text{ 使用 }O(f(N))\text{ 空间}\},
$$

以及

$$
NSPACE(f(N))=
\{A\mid \exists\text{ NTM }M\text{ 决定 }A,\ M\text{ 使用 }O(f(N))\text{ 空间}\}.
$$

多项式空间类定义为

$$
PSPACE=\bigcup_{k\ge0}SPACE(N^k),
$$

相应地

$$
NPSPACE=\bigcup_{k\ge0}NSPACE(N^k).
$$

空间与时间的一个结构性差别在于：**空间可以复用。** 同一批纸带单元可以在不同阶段存放不同中间结果，因此“运行很久”并不必然意味着“同时占用很多空间”。课堂由此给出两条基本关系。第一条非常直接：一台机器若总共只运行 $t(N)$ 步，那么纸带头每一步最多进入一个新单元，因此不可能使用超过 $t(N)$ 个纸带单元，于是

$$
\boxed{TIME(t(N))\subseteq SPACE(t(N))}.
$$

![[images/06_time_space_relation.jpg]]

第二条方向更有信息量。若一个确定型图灵机只使用 $t(N)$ 个纸带单元，那么它可能运行指数级时间，但不能在不重复 configuration 的前提下无限运行。一个 configuration 由当前状态、纸带头位置和当前使用区域内的纸带内容共同决定。若纸带字母表为 $\Sigma$、状态集合为 $Q$，最多使用 $t(N)$ 个单元，则 configuration 数量至多为

$$
|\Sigma|^{t(N)}\cdot |Q|\cdot t(N).
$$

由于 $|\Sigma|$ 和 $|Q|$ 都是固定常数，这个数量可以写成

$$
2^{O(t(N))}.
$$

确定型 decider 如果运行超过这一数量的步，就必然重复某个 configuration；从相同 configuration 出发之后的计算完全相同，因此会进入循环，与“decider 必须停机”矛盾。于是

$$
\boxed{SPACE(t(N))\subseteq TIME\left(2^{O(t(N))}\right)}.
$$

![[images/07_p_subset_pspace.jpg]]

![[images/08_configuration_count.jpg]]

> [!important] 时间和空间不能按同一种直觉理解
> $TIME(t(N))\subseteq SPACE(t(N))$ 表示“时间上受限会自动限制空间”；反方向只能得到指数级上界 $SPACE(t(N))\subseteq TIME(2^{O(t(N))})$。原因正是同一空间可以反复覆盖和复用，而一个确定型 decider 又不能重复 configuration 后继续正常停机。

## $P$、$NP$、$coNP$ 与 $PSPACE$ 的包含关系

由 $TIME(t(N))\subseteq SPACE(t(N))$ 立即得到

$$
\boxed{P\subseteq PSPACE}.
$$

如果一个问题能在多项式时间内解决，那么它当然也只会使用多项式数量的纸带单元。这一结论本身近乎直接，但它建立了时间复杂度类别与空间复杂度类别之间的第一层联系。

接下来证明

$$
\boxed{NP\subseteq PSPACE}.
$$

课堂采用 SAT 作为桥梁。首先，$SAT\in PSPACE$：若公式有 $N$ 个变量，可以依次枚举至多 $2^N$ 个布尔赋值并检查公式。这个算法时间是指数级，但无需把全部 $2^N$ 个赋值同时存下来，只需要保存当前的 $N$ 位赋值、必要的计数信息以及公式求值所需的多项式工作区，因此使用的空间仍为多项式量级。这正体现了“时间可以很大，但工作空间能够复用”。

![[images/09_np_subset_pspace.jpg]]

然后取任意 $A\in NP$。由 Cook–Levin 定理，存在多项式时间归约

$$
A\le_p SAT.
$$

多项式时间归约本身只能产生多项式长度的输出，也可在多项式空间内执行；将输入 $x$ 先变换为 SAT 实例 $f(x)$，再使用 SAT 的多项式空间算法，就得到 $A$ 的多项式空间算法。因此 $A\in PSPACE$。由于 $A$ 是任意 NP 语言，故 $NP\subseteq PSPACE$。

coNP 定义为 NP 中语言的补语言所构成的复杂度类：

$$
coNP=\{\overline{A}\mid A\in NP\}.
$$

由于已经有 $NP\subseteq PSPACE$，而确定型空间复杂度对 complement 封闭：给一个决定 $A$ 的 PSPACE decider，只需交换 accept 和 reject，就在完全相同的空间内决定 $\overline A$。因此

$$
\boxed{coNP\subseteq PSPACE}.
$$

![[images/11_conp_subset_pspace.jpg]]

综合本节已经建立的关系，可以安全写出

$$
P\subseteq NP\subseteq PSPACE,
$$

以及

$$
P\subseteq coNP\subseteq PSPACE.
$$

其中 $P$ 位于 $NP\cap coNP$ 中；当前这些结果给出的是**包含关系**，不能据此把 $P$、$NP$、$coNP$、$PSPACE$ 直接写成相等。课堂图示的重点是把已证明的包含关系放到同一张图中，同时保留尚未确定的类别边界。

![[images/10_class_relations.jpg]]

> [!summary] 本节主线
> 前半部分通过语法树与局部一致性约束，把任意 SAT 实例在多项式时间内变换成等可满足的 3CNF，从而得到 $SAT\le_p3SAT$。后半部分引入空间复杂度，并利用“时间限制空间”和“有限空间意味着 configuration 数量至多指数级”得到 $TIME(t)\subseteq SPACE(t)$ 与 $SPACE(t)\subseteq TIME(2^{O(t)})$。在复杂度类层面，本节得到 $P\subseteq PSPACE$、$NP\subseteq PSPACE$、$coNP\subseteq PSPACE$；这些结论的共同核心是空间可被反复复用，因此指数时间并不自动意味着指数空间。
