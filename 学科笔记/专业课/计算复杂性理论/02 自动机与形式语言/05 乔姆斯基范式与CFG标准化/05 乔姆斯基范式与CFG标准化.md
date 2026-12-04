---
title: 自动机与形式语言 05｜乔姆斯基范式与 CFG 标准化
course: 计算复杂性理论
lecture: 5
tags:
  - 自动机
  - CFG
  - CFL
  - Chomsky Normal Form
  - 乔姆斯基范式
---

# Lecture 5｜乔姆斯基范式与 CFG 标准化

本讲回顾上下文无关文法的定义、产生式和二义性，并重点介绍 Chomsky Normal Form（CNF，乔姆斯基范式）。CNF 的目标不是改变文法所生成的语言，而是将任意 CFG 的产生式整理为有限种标准形式。转换过程由若干局部操作组成：增加新的开始变量、消除 ε 产生式、消除单元产生式、将长产生式拆成二元形式，并将混合产生式中的终结符替换为新变量。

## CFG 回顾与产生式结构

上下文无关文法写作：

$$
G=(V,\Sigma,R,S)
$$

其中 V 是变量集合，$\Sigma$ 是终结符集合，R 是产生式集合，S 是开始变量。产生式通常写为 $A\rightarrow\alpha$，其中左侧 A 必须是一个变量，右侧 $\alpha$ 可以由变量和终结符组成，也可以是空字符串。多条具有相同左侧的产生式可以使用竖线合并，例如：

$$
S\rightarrow aSb\mid SS\mid\varepsilon
$$

这表示 S 可以替换为 aSb、SS 或 ε。箭头表示替换操作，推导从开始变量出发，反复应用产生式，直到得到只包含终结符的字符串。

![](images/l5_cfg_definition.png)

<small>图：CFG 四元组与产生式左侧的限制（来源：Lecture 5，第 4 页）</small>

上下文无关语言是由某个 CFG 生成的语言。正则语言可以看作 CFL 的一个子类：给定一台 DFA，可以将每个状态对应为一个文法变量。若 DFA 的转移为 $\delta(q_i,a)=q_j$，就加入产生式 $V_i\rightarrow aV_j$；若 $q_i$ 是接受状态，就加入 $V_i\rightarrow\varepsilon$。开始变量对应 DFA 的起始状态。这样，自动机的接受路径与文法的推导过程一一对应。

![](images/l5_cfg_regular_subset_example.png)

<small>图：CFG 示例以及正则语言属于 CFL 的构造思路（来源：Lecture 5，第 5 页）</small>

文法还可能具有二义性。如果一个字符串能够由同一文法通过至少两种不同的最左推导得到，该字符串就是二义的；只要文法中存在这样的字符串，整个文法就称为二义文法。课件用表达式 $a+a\times a$ 说明这一问题：如果文法没有规定加法与乘法的优先级，同一个表达式可能对应 $(a+a)\times a$，也可能对应 $a+(a\times a)$。

![](images/l5_ambiguity_example.png)

<small>图：表达式文法的二义性示例（来源：Lecture 5，第 6 页）</small>

## Chomsky 范式的定义

CFG 处于 Chomsky Normal Form（CNF），当且仅当每条产生式属于以下形式之一：

$$
A\rightarrow BC
$$

$$
A\rightarrow a
$$

$$
S_0\rightarrow\varepsilon
$$

其中，A、B、C 是变量，a 是终结符；第一种形式右侧恰好包含两个变量，第二种形式右侧恰好包含一个终结符，第三种形式只允许开始变量产生空字符串。课件特别指出，二元产生式中的 B、C 不能是开始变量。通过引入新的开始变量，可以避免原开始变量在其他产生式右侧出现，并单独处理空字符串。

![](images/l5_cnf_production_forms.png)

<small>图：CNF 允许的三种产生式形式（来源：Lecture 5，第 8 页）</small>

CNF 的形式约束可以归纳为：

- 右侧是两个变量：$A\rightarrow BC$；
- 右侧是一个终结符：$A\rightarrow a$；
- 只有新的开始变量可以产生 ε：$S_0\rightarrow\varepsilon$。

因此，以下产生式都不是 CNF：$A\rightarrow aB$、$A\rightarrow B$、$A\rightarrow BCD$、$A\rightarrow\varepsilon$（当 A 不是开始变量时）。转换的任务就是在不改变原语言的前提下，逐步消除这些不符合形式的规则。

## 从任意 CFG 转换为 CNF

课件给出的定理是：任意 CFG 都可以转换为某个与其等价的 CNF 文法。转换采用顺序修改的方式，主要包含以下步骤。

**第一步：增加新的开始变量。**

增加一个此前没有出现过的新变量 $S_0$，并添加：

$$
S_0\rightarrow S
$$

新的开始变量只负责引出原开始变量。这样可以避免原开始变量同时承担开始符号和普通变量的角色，也为保留空字符串提供独立位置。

**第二步：消除 ε 产生式。**

若存在产生式 $A\rightarrow\varepsilon$，则称 A 是可空变量。删除该产生式时，必须考虑 A 出现在其他产生式右侧的情况。对于：

$$
C\rightarrow uAv
$$

如果 A 可以推导出 ε，就需要增加：

$$
C\rightarrow uv
$$

然后删除 $A\rightarrow\varepsilon$。如果同一个产生式右侧多次出现可空变量，就需要考虑删除其中任意一个或多个出现位置所形成的不同组合。该操作需要递归地应用，直到不再存在普通变量的 ε 产生式。如果原语言包含 ε，则保留新的开始变量产生式 $S_0\rightarrow\varepsilon$。

![](images/l5_cnf_conversion_outline.png)

<small>图：CNF 转换的总体思路与 ε 产生式处理（来源：Lecture 5，第 9 页）</small>

例如，若有：

$$
C\rightarrow uAvAw
$$

且 A 可空，则应补充：

$$
C\rightarrow uvAw,\quad
C\rightarrow uAvw,\quad
C\rightarrow uvw
$$

这分别对应删除第一个 A、删除第二个 A、删除两个 A。只删除原来的 $A\rightarrow\varepsilon$ 而不补充这些产生式，会导致原文法能够生成的字符串丢失。

![](images/l5_epsilon_elimination.png)

<small>图：删除 ε 产生式时，为右侧省略可空变量补充产生式（来源：Lecture 5，第 10 页）</small>

**第三步：消除单元产生式。**

形如：

$$
A\rightarrow B
$$

且 A、B 都是变量的产生式称为单元产生式（unit production）。若 B 具有其他产生式，例如 $B\rightarrow u$，则可以将 B 的这些产生式复制给 A，再删除 $A\rightarrow B$。例如：

$$
A\rightarrow B,\qquad B\rightarrow u
$$

可以改写为：

$$
A\rightarrow u
$$

如果 B 有多条非单元产生式，就需要全部复制。若复制后仍产生新的单元产生式，则继续处理，直到不再存在单元产生式。

**第四步：将右侧长度大于 2 的产生式拆成二元形式。**

若存在：

$$
A\rightarrow u_1u_2\cdots u_k,\qquad k\ge3
$$

就引入新的变量，将长右侧拆成一系列长度为 2 的产生式。例如：

$$
\begin{aligned}
A&\rightarrow u_1A_1\\
A_1&\rightarrow u_2A_2\\
&\ \vdots\\
A_{k-2}&\rightarrow u_{k-1}u_k
\end{aligned}
$$

每个新变量只负责保留原右侧的一段后缀，因此拆分前后的终结符顺序和推导结果保持一致。

**第五步：处理混合产生式中的终结符。**

CNF 中，右侧长度为 2 的产生式必须由两个变量组成。因此，如果某个长产生式或二元产生式中直接出现终结符，需要为该终结符引入新的变量。例如，若产生式中出现 a，就增加：

$$
U\rightarrow a
$$

再把原产生式中的 a 替换为 U。单独的终结符产生式 $A\rightarrow a$ 本身已经符合 CNF，不需要进一步拆分。

![](images/l5_cnf_conversion_all_steps.png)

<small>图：消除单元产生式、拆分长右侧并替换混合产生式中的终结符（来源：Lecture 5，第 11 页）</small>

## 完整转换示例

课件给出的原始文法为：

$$
\begin{aligned}
S&\rightarrow ASA\mid aB\\
A&\rightarrow B\mid S\\
B&\rightarrow b\mid\varepsilon
\end{aligned}
$$

首先增加新的开始变量：

$$
S_0\rightarrow S
$$

接着识别可空变量。由于 $B\rightarrow\varepsilon$，B 可空；又因为 $A\rightarrow B$，A 也可空。对 S 的产生式 $S\rightarrow ASA$，分别删除两个 A 的出现位置，可以补充 $S\rightarrow SA$、$S\rightarrow AS$ 和 $S\rightarrow S$；对 $S\rightarrow aB$，删除可空变量 B 后补充 $S\rightarrow a$。因此，删除 ε 产生式之前，需要先补齐所有省略变量对应的规则。

删除 $A\rightarrow\varepsilon$ 和 $B\rightarrow\varepsilon$ 后，产生式中仍然可能存在单元规则，例如 $S\rightarrow S$、$A\rightarrow B$、$A\rightarrow S$ 和 $S_0\rightarrow S$。逐一消除这些单元规则，并将被引用变量的非单元产生式复制到相应左侧变量，得到：

$$
\begin{aligned}
S_0&\rightarrow ASA\mid aB\mid a\mid SA\mid AS\\
S&\rightarrow ASA\mid aB\mid a\mid SA\mid AS\\
A&\rightarrow b\mid ASA\mid aB\mid a\mid SA\mid AS\\
B&\rightarrow b
\end{aligned}
$$

此时产生式中仍然有长度为 3 的右侧 $ASA$，以及混合终结符和变量的右侧 $aB$。引入新变量：

$$
A_1\rightarrow SA,\qquad U\rightarrow a
$$

将 $ASA$ 改写为 $AA_1$，将 $aB$ 改写为 $UB$，最终得到：

$$
\begin{aligned}
S_0&\rightarrow AA_1\mid UB\mid a\mid SA\mid AS\\
S&\rightarrow AA_1\mid UB\mid a\mid SA\mid AS\\
A&\rightarrow b\mid AA_1\mid UB\mid a\mid SA\mid AS\\
A_1&\rightarrow SA\\
U&\rightarrow a\\
B&\rightarrow b
\end{aligned}
$$

检查最终产生式：$AA_1$、$UB$、$SA$、$AS$ 都是两个变量；$a$、$b$ 都是单个终结符。新的开始变量 $S_0$ 没有出现在任何产生式右侧，且原文法不生成空字符串，因此不需要增加 $S_0\rightarrow\varepsilon$。最终文法符合 CNF。

![](images/l5_cnf_full_worked_example.png)

<small>图：课件中从原始 CFG 到 CNF 的完整转换过程（来源：Lecture 5，第 12 页）</small>

> [!important] CNF 转换的检查顺序
> 先确认开始变量已独立；再检查是否还存在普通变量的 ε 产生式；随后检查是否还存在变量到变量的单元产生式；最后检查每条产生式右侧是否只能是“两个变量”或“一个终结符”。若原语言包含 ε，只允许新的开始变量保留对应的 ε 产生式。

> [!note] CNF 形式约束与例题
> $B\to 00$ 的右侧是两个终结符，不符合 CNF。应引入 $U\to0$，将其写为 $B\to UU$。转换只保证从开始变元生成的语言不变，不保证原变量的每一步推导或推导步数相同。
