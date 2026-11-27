---
title: 计算复杂性理论 Lecture 4：NP 完全性、3SAT 到 CLIQUE 与 Cook–Levin
tags:
  - 计算复杂性理论
  - NP-complete
  - CLIQUE
  - Cook-Levin
  - reduction
---

# Lecture 4：NP 完全性、3SAT 到 CLIQUE 与 Cook–Levin

本讲主线：

$$
\text{P / NP}
\rightarrow \text{NP-complete}
\rightarrow \text{Ladner}
\rightarrow 3SAT\le_pCLIQUE
\rightarrow \text{Cook--Levin}
$$

---

# 1. P、NP 与“最难的 NP 问题”

仍有：

$$
P\subseteq NP.
$$

最大问题是：

$$
\boxed{P\stackrel{?}{=}NP}.
$$

课堂示意图把 NP 内的问题分为：

- $P$ 中的问题：已有确定性多项式时间算法；
- NP-intermediate：若 $P\ne NP$，处在 $P$ 与 NP-complete 之间的 NP 问题；
- NP-complete：NP 中“最难”的一类问题。

![[images/L4_01_P_NP结构.jpg]]

---

# 2. NP-hard 与 NP-complete

## 2.1 NP-hard

若对任意

$$
A\in NP,
$$

都有

$$
A\le_pB,
$$

则称 $B$ 是 NP-hard。

也就是：所有 NP 问题都可以在多项式时间内转化为 $B$。

## 2.2 NP-complete

> [!definition] NP-complete
> 语言 $B$ 是 NP-complete，当且仅当：
>
> 1. $B\in NP$；
> 2. 对任意 $A\in NP$，都有 $A\le_pB$。

即：

$$
\boxed{
B\in NP
\quad\land\quad
B\text{ is NP-hard}
}
$$

![[images/L4_02_NP完全定义.jpg]]

---

## 2.3 为什么 NP-complete 很重要

> [!theorem]
> 如果某个 NP-complete 问题 $B$ 满足
>
> $$
> B\in P,
> $$
>
> 那么
>
> $$
> \boxed{P=NP}.
> $$

证明很直接：对任意 $A\in NP$，因为 $B$ NP-hard，

$$
A\le_pB.
$$

又因为 $B\in P$，由上一讲定理得到

$$
A\in P.
$$

所以

$$
NP\subseteq P.
$$

结合 $P\subseteq NP$：

$$
P=NP.
$$

---

# 3. Ladner's Theorem

> [!theorem] Ladner's Theorem
> 如果
>
> $$
> P\ne NP,
> $$
>
> 那么存在属于 NP、但既不属于 $P$、也不是 NP-complete 的问题。

即：

$$
\boxed{P\ne NP\Rightarrow NP\text{-intermediate}\ne\varnothing}.
$$

它说明：在 $P\ne NP$ 的前提下，NP 并不会只分成“容易”和“NP-complete”两层。

---

# 4. $k$-CLIQUE

给定无向图 $G=(V,E)$，如果一个顶点集合

$$
S\subseteq V
$$

满足任意两个不同顶点之间都有边，则 $S$ 是一个 clique。

$$
\boxed{
k\text{-CLIQUE}
=
\{\langle G,k\rangle\mid G\text{ 中存在大小为 }k\text{ 的 clique}\}.
}
$$

其中 clique 的 $k$ 个节点必须**两两相连**。

---

# 5. 定理：$3SAT\le_p k$-CLIQUE

要构造一个多项式时间函数

$$
f:\phi\mapsto\langle G,k\rangle
$$

满足

$$
\boxed{
\phi\in3SAT
\iff
\langle G,k\rangle\in k\text{-CLIQUE}.
}
$$

设

$$
\phi=C_1\land C_2\land\cdots\land C_k,
$$

每个 $C_i$ 有 3 个 literal。

---

## 5.1 图的构造

### Step 1：每个 literal occurrence 建一个节点

每个 clause 有 3 个 literal，因此总共有

$$
3k
$$

个节点。

注意这里节点对应的是 **literal occurrence**，即使同一个变量在多个 clause 中出现，也对应不同节点。

### Step 2：连接允许同时被选中的节点

来自不同 clause 的两个节点之间连边，除非：

1. 两个节点来自同一个 clause；
2. 两个 literal 相互矛盾，例如
   $$
   x\quad\text{与}\quad\neg x.
   $$

因此可以理解为：

$$
\boxed{
\text{边}=\text{“这两个 literal 可以同时为真”}
}
$$

### Step 3：令目标 clique 大小等于 clause 数

$$
\boxed{k=\#\text{clauses}.}
$$

![[images/L4_03_3SAT_CLIQUE构造.jpg]]

---

# 6. 正确性证明

归约证明最核心的是双向：

$$
\boxed{
\phi\text{ satisfiable}
\iff
G\text{ contains a }k\text{-clique}.
}
$$

## 6.1 $\Rightarrow$：可满足 $\Rightarrow$ 存在 $k$-clique

假设 $\phi$ 可满足。

在一个满足赋值下，每个 clause 至少有一个 true literal。于是：

1. 从每个 clause 中选一个为真的 literal；
2. 共选出 $k$ 个节点；
3. 它们来自不同 clause；
4. 任意两个被选 literal 不可能互相矛盾，否则不能同时为真；
5. 因而任意两个对应节点之间都有边。

所以这些节点形成：

$$
\boxed{k\text{-clique}.}
$$

---

## 6.2 $\Leftarrow$：存在 $k$-clique $\Rightarrow$ 可满足

假设 $G$ 中存在大小为 $k$ 的 clique $S$。

由于**同一 clause 内没有边**，clique 不可能从同一个 clause 取两个节点。

而 clique 一共有 $k$ 个节点、公式也有 $k$ 个 clause，因此：

$$
\boxed{S\text{ 恰好从每个 clause 取一个节点}.}
$$

又因为互补 literal 之间没有边，所以 $S$ 中不可能同时出现

$$
x,\ \neg x.
$$

因此可以把 $S$ 中对应的 literal 全部赋为真，并将其他尚未确定的变量任意补全。每个 clause 都至少有一个被选 literal 为真，所以

$$
\phi\text{ 可满足}.
$$

![[images/L4_04_3SAT_CLIQUE正确性.jpg]]

---

# 7. 为什么这个映射是多项式时间的

若有 $k$ 个 clause，则有

$$
3k=O(k)
$$

个节点。

最坏情况下检查每一对节点是否应该连边：

$$
O((3k)^2)=O(k^2).
$$

因此图 $G$ 的构造规模和构造时间都是多项式的。

所以：

$$
\boxed{3SAT\le_pCLIQUE}. 
$$

---

# 8. 如何由归约证明 CLIQUE 是 NP-complete

只证明

$$
3SAT\le_pCLIQUE
$$

还不够，需要两步：

### ① 证明 $CLIQUE\in NP$

certificate：给出 $k$ 个顶点。

确定性验证：

- 顶点个数是否为 $k$；
- 任意两个节点是否都有边。

最多检查

$$
\binom{k}{2}=O(k^2)
$$

对，因此是多项式时间。

### ② 从已知 NP-complete 问题归约

若已知 $3SAT$ 是 NP-complete，且

$$
3SAT\le_pCLIQUE,
$$

那么 CLIQUE 是 NP-hard。

结合 $CLIQUE\in NP$：

$$
\boxed{CLIQUE\text{ is NP-complete}.}
$$

> [!important]
> “某个 NP-complete 问题可以归约到 $B$”只能直接说明 $B$ 是 NP-hard；要称 $B$ 为 NP-complete，还必须证明
>
> $$
> B\in NP.
> $$

---

# 9. Cook–Levin Theorem

> [!theorem] Cook–Levin Theorem
> 
> $$
> \boxed{SAT\text{ is NP-complete}.}
> $$

证明需要两部分：

## 9.1 $SAT\in NP$

certificate 是使公式为真的 assignment，验证可在多项式时间内完成。

## 9.2 对任意 $A\in NP$，证明 $A\le_pSAT$

设 $A\in NP$，则存在一个多项式时间 NTM $M$ 决定 $A$。

给定输入 $w$，要在多项式时间内构造布尔公式

$$
\phi_{M,w}
$$

使：

$$
\boxed{
\phi_{M,w}\text{ satisfiable}
\iff
M\text{ 在 }w\text{ 上存在 accepting computation}.
}
$$

---

## 9.3 Tableau（计算表）思想

把图灵机一次完整计算写成若干行 configuration：

$$
C_0,C_1,C_2,\ldots,C_T.
$$

每一行表示一个时刻的完整 configuration；相邻两行必须符合 TM 的合法 transition。

![[images/L4_05_CookLevin初始配置.jpg]]

把所有 configuration 纵向排起来，就形成 tableau：

![[images/L4_06_CookLevin_tableau.jpg]]

构造出的布尔公式需要编码以下条件：

1. 第一行确实是 $M$ 在 $w$ 上的初始 configuration；
2. tableau 中每个位置包含合法的磁带符号 / 状态信息；
3. 相邻两行满足 $M$ 的 transition 规则；
4. 某一最终 configuration 是 accepting configuration。

于是：

$$
\text{存在满足赋值}
\iff
\text{存在合法 accepting tableau}
\iff
M\text{ accepts }w.
$$

由于 $M$ 在多项式时间内停机，tableau 的尺寸也是输入长度的多项式，因此公式可以在多项式时间内构造。

从而：

$$
A\le_pSAT.
$$

因为 $A$ 是任意 NP 语言，所以 SAT 是 NP-hard；再结合 $SAT\in NP$：

$$
\boxed{SAT\text{ is NP-complete}.}
$$

> [!note]
> 本次课件只展开到 tableau 的核心思想，并没有在页面上逐项写出 Cook–Levin 中全部布尔约束，因此复习时重点掌握“**接受计算历史可以被多项式大小的 SAT 公式编码**”这一主线。

---

# 10. NP-complete 证明的标准模板

以后证明一个新问题 $B$ 是 NP-complete，通常按照：

$$
\boxed{
\begin{aligned}
&1.\quad B\in NP;\\
&2.\quad \text{选择一个已知 NP-complete 的 }A;\\
&3.\quad \text{构造 }A\le_pB;\\
&4.\quad \text{证明 }x\in A\iff f(x)\in B;\\
&5.\quad \text{证明 }f\text{ 为多项式时间};\\
&\therefore B\text{ is NP-complete}.
\end{aligned}
}
$$

最常见的起点之一就是：

$$
3SAT.
$$

---

# 11. 复习重点

- NP-hard 与 NP-complete 的区别；
- 为什么“NP-complete $\cap P\ne\varnothing$”会推出 $P=NP$；
- Ladner 定理的条件是 **如果 $P\ne NP$**；
- $k$-CLIQUE 的定义；
- 能独立完成 $3SAT\le_pCLIQUE$ 的构造、双向正确性证明和复杂度分析；
- 证明新问题 NP-complete 时必须同时证明“属于 NP”和“NP-hard”；
- 理解 Cook–Levin 中 tableau 的作用。
