---
title: 计算复杂性理论 Lecture 3：SAT 与多项式时间归约
tags:
  - 计算复杂性理论
  - SAT
  - 3SAT
  - polynomial-time-reduction
  - NP
---

# Lecture 3：SAT 与多项式时间归约

本讲主线：

$$
\text{P / NP 回顾}
\rightarrow \text{动态规划例子}
\rightarrow \text{SAT}
\rightarrow \text{多项式时间归约}
\rightarrow \text{Cook--Levin 引入}
\rightarrow \text{3SAT}
$$

---

## 1. P 与 NP 的回顾

复杂性理论目前主要关心：给定语言 $A$，决定输入 $w$ 是否属于 $A$ 需要多少资源。

$$
P=\bigcup_{k\ge 0}\operatorname{TIME}(N^k),
\qquad
NP=\bigcup_{k\ge 0}\operatorname{NTIME}(N^k).
$$

直观上：

- $P$：可以在确定性多项式时间内**求解 / 判定**；
- $NP$：YES 实例存在一个可以在确定性多项式时间内**验证**的 certificate。

始终有

$$
\boxed{P\subseteq NP}.
$$

---

## 2. 动态规划：同一问题可以有完全不同的复杂度

课堂用 Fibonacci 说明算法设计会直接改变复杂度。

![[images/L3_01_动态规划.jpg]]

递归定义：

$$
F(N)=F(N-1)+F(N-2).
$$

直接递归会反复计算相同子问题，例如 $F(N-2)$ 会在多条递归路径中重复出现，递归树规模呈指数增长：

$$
T(N)=O(2^N).
$$

加入 memo（记忆化）后，每个 $F(i)$ 只真正计算一次：

$$
T(N)=O(N).
$$

> [!important]
> “某个问题能否在多项式时间内解决”取决于是否**存在**多项式时间算法，而不是某个朴素算法是否很慢。

---

# 3. Satisfiability Problem（SAT）

## 3.1 Boolean formula

布尔变量取值：

$$
x_i\in\{0,1\}.
$$

常见布尔运算：

$$
\neg x,\qquad x\land y,\qquad x\lor y.
$$

![[images/L3_02_SAT定义.jpg]]

一个 **assignment（赋值）** 是给公式中的每个变量指定 $0/1$。

> [!definition] Satisfiable
> 若存在至少一个变量赋值使布尔公式 $\phi$ 的值为 True，则称 $\phi$ 是 **satisfiable（可满足）**。

因此

$$
\boxed{
SAT=\{\langle\phi\rangle\mid \phi\text{ 是可满足的布尔公式}\}.
}
$$

## 3.2 例子

课堂例子：

$$
\phi=(x\lor y)\land(\neg x\lor\neg y).
$$

若

$$
x=1,\ y=1,
$$

则

$$
\phi=(1\lor1)\land(0\lor0)=1\land0=0.
$$

但取

$$
x=0,\ y=1,
$$

有

$$
\phi=(0\lor1)\land(1\lor0)=1.
$$

所以 $\phi$ 可满足。

![[images/L3_03_SAT例子.jpg]]

---

# 4. 为什么 SAT 属于 NP

给定一个公式 $\phi$，certificate 可以直接取一个变量赋值：

$$
c=(x_1=a_1,\ldots,x_m=a_m).
$$

验证器只需要将这些值代入 $\phi$ 并计算公式值。

因此：

$$
\phi\in SAT
\iff
\exists c\quad V(\phi,c)=1.
$$

验证公式所需时间关于公式编码长度是多项式，因此：

$$
\boxed{SAT\in NP}.
$$

这里体现了 NP 的核心直觉：**找到满足赋值可能困难，但拿到一个赋值后检查它是否满足公式很容易。**

---

# 5. Polynomial-Time Reducibility（多项式时间归约）

归约是本讲最重要的新概念。

> [!definition] 多项式时间归约
> 若存在一个多项式时间可计算函数 $f$，使得对所有输入 $w$：
>
> $$
> \boxed{w\in A\iff f(w)\in B},
> $$
>
> 则称 $A$ 可以在多项式时间内归约到 $B$，记为
>
> $$
> \boxed{A\le_p B}.
> $$

可以把过程理解为：

$$
\boxed{
\text{A 的实例 }w
\xrightarrow[\text{poly-time}]{f}
\text{B 的实例 }f(w)
}
$$

如果已经会解决 $B$，就可以通过“先转换，再调用 $B$ 的算法”解决 $A$。

![[images/L3_04_多项式时间归约.jpg]]

## 5.1 归约方向必须记清

$$
A\le_p B
$$

表示：

> **A 可以借助 B 来解决。**

因此从复杂度直觉看：

$$
\boxed{B\text{ 至少和 }A\text{ 一样难}.}
$$

不要把方向记反。

---

## 5.2 关键定理

> [!theorem]
> 若
>
> $$
> A\le_p B
> $$
>
> 且
>
> $$
> B\in P,
> $$
>
> 则
>
> $$
> \boxed{A\in P}.
> $$

证明结构：设归约 $f$ 用时 $N^{a}$，判定 $B$ 用时 $N^b$。算法为：

1. 计算 $f(w)$；
2. 在 $f(w)$ 上运行 $B$ 的多项式时间 decider；
3. 返回该结果。

两个多项式时间阶段复合后仍然是多项式时间。

---

# 6. 归约不是“两个问题语义相同”

这是课堂上需要特别注意的一点。

归约要求的是：

$$
\boxed{w\in A\iff f(w)\in B},
$$

即 **YES / NO 答案保持一致**。

它并不要求：

- $w$ 和 $f(w)$ 长得一样；
- 两个实例有相同语义；
- 两个语言本身相等。

例如一个布尔公式完全可以被映射成一张图，只要满足：

$$
\phi\text{ 可满足}
\iff
G_\phi\text{ 具有某种指定图结构}.
$$

---

# 7. Cook–Levin 与后续归约链

Cook–Levin 定理给出了第一个核心 NP-complete 问题：

$$
\boxed{SAT\text{ is NP-complete}.}
$$

随后 Karp 等人给出了大量问题之间的多项式时间归约，例如课堂展示的链：

$$
\boxed{
SAT\le_p3SAT\le_pCLIQUE
}
$$

以及

$$
\boxed{
3SAT\le_pHAMPATH.
}
$$

![[images/L3_05_Karp归约链.jpg]]

这意味着：一旦从一个已知困难的问题归约到新问题，就可以把“困难性”沿着归约方向传递过去。

---

# 8. 3SAT、CNF、literal 与 clause

## 8.1 Literal

literal（文字）是：

$$
x_i
\quad\text{或}\quad
\neg x_i.
$$

## 8.2 Clause

clause（子句）是若干 literal 的 OR：

$$
C=(\ell_1\lor\ell_2\lor\cdots\lor\ell_r).
$$

## 8.3 CNF

CNF（Conjunctive Normal Form）是多个 clause 的 AND：

$$
\phi=C_1\land C_2\land\cdots\land C_k.
$$

## 8.4 3CNF 与 3SAT

课堂采用的 3CNF：每个 clause 中恰有 3 个 literal。

例如

$$
\phi=(x\lor y\lor\neg z)
\land(x\lor\neg y\lor z)
\land\cdots
\land(\neg x\lor y\lor z).
$$

于是

$$
\boxed{
3SAT=\{\langle\phi\rangle\mid
\phi\text{ 是可满足的 3CNF 公式}\}.
}
$$

![[images/L3_06_3SAT定义.jpg]]

---

# 9. 本讲需要掌握的证明语言

以后看到

$$
A\le_pB
$$

时，证明至少需要回答三个问题：

1. **构造什么映射 $f$？**
2. **为什么正确？**
   $$
   w\in A\iff f(w)\in B.
   $$
3. **为什么 $f$ 能在多项式时间内计算？**

这三步会直接用于后面的

$$
3SAT\le_pCLIQUE,
\qquad
3SAT\le_pHAMPATH.
$$

---

# 10. 复习重点

- 能写出 SAT、3SAT 的语言定义；
- 区分 variable / literal / clause / CNF / 3CNF；
- 会解释 $A\le_pB$ 的方向；
- 会写出归约的严格条件
  $$
  w\in A\iff f(w)\in B;
  $$
- 会证明
  $$
  A\le_pB,\ B\in P\Rightarrow A\in P;
  $$
- 理解“归约保持答案，不等于实例语义相同”；
- 知道 Cook–Levin 定理把 SAT 作为 NP-complete 的起点。
