---
title: 计算复杂性理论 Lecture 5：SAT 到 3SAT、3SAT 到 HAMPATH 与 NP 完全性
tags:
  - 计算复杂性理论
  - SAT
  - 3SAT
  - HAMPATH
  - NP-complete
  - reduction
---

# Lecture 5：SAT 到 3SAT、3SAT 到 HAMPATH 与 NP 完全性

Lecture 5 的核心任务是把此前的 **SAT、3SAT、多项式时间归约与 NP-complete** 串成一条可以反复复用的证明链。Cook–Levin 定理首先给出 SAT 的 NP 完全性；在此基础上，只要建立从已知 NP-complete 问题到新问题的多项式时间归约，并证明新问题本身属于 NP，就可以继续传递 NP-hardness。整条逻辑可以压缩为：

$$
\begin{aligned}
SAT &\text{ is NP-complete},\\
SAT &\le_p 3SAT,\\
3SAT &\in NP
\end{aligned}
\quad\Longrightarrow\quad
3SAT\text{ is NP-complete}.
$$

随后再利用

$$
3SAT\le_p HAMPATH
$$

以及

$$
HAMPATH\in NP
$$

即可得到 HAMPATH 的 NP 完全性。当前课堂开头还重复回顾了 Cook–Levin 定理与 tableau，这部分在本笔记末尾仅作为 Lecture 6 的过渡。

> [!important]
> 证明目标问题 $B$ 为 NP-complete 时，始终需要同时完成两件事：
>
> $$
> B\in NP
> $$
>
> 以及从一个已知 NP-complete 问题 $A$ 出发构造
>
> $$
> A\le_p B.
> $$
>
> 归约方向必须是“已知困难问题 $\rightarrow$ 待证明问题”。

![[images/01_NP完全性证明框架.jpg]]

## SAT 到 3SAT：保持可满足性的多项式转换

SAT 的输入可以是一般布尔公式，而 3SAT 要求输入处于 3CNF：公式由若干 clause 的合取构成，并且每个 clause 恰好包含三个 literal。归约

$$
SAT\le_p 3SAT
$$

要求构造一个多项式时间可计算的映射 $f$，使任意 SAT 实例 $\phi$ 都满足

$$
\boxed{
\phi\in SAT
\iff
f(\phi)\in 3SAT
}
$$

这里需要保持的是 **satisfiability**，并不要求新旧公式在所有变量赋值下完全等值。因此，转换过程中可以引入辅助变量，只要满足

$$
\phi\text{ satisfiable}
\iff
f(\phi)\text{ satisfiable}.
$$

原课堂笔记采用标准的局部编码思想：为复杂子公式引入辅助变量，再用常数个 clause 约束辅助变量与原子公式之间的关系。例如，用新变量 $y$ 表示

$$
y\leftrightarrow(a\land b),
$$

可以加入约束

$$
(\neg y\lor a)
\land
(\neg y\lor b)
\land
(y\lor\neg a\lor\neg b).
$$

该构造的意义在于，每个子公式只引入常数数量的变量与 clause，因此整体公式长度至多多项式增长。得到 CNF 后，还需要把长度不足 3 的 clause 规范成 3-literal clause。例如，

$$
(a\lor b)
$$

可以借助新变量 $z$ 改写为

$$
(a\lor b\lor z)
\land
(a\lor b\lor\neg z),
$$

并保持可满足性不变。单 literal clause 也可以用同类方法通过辅助变量展开。

> [!note]
> 当前课堂照片没有给出一套完整的 $SAT\to 3SAT$ 逐式推导，因此这里保留课堂笔记中的标准构造原则。需要掌握的核心性质只有两个：
>
> $$
> \phi\text{ satisfiable}
> \iff
> f(\phi)\text{ satisfiable}
> $$
>
> 且
>
> $$
> |f(\phi)|\le \operatorname{poly}(|\phi|).
> $$

由 Cook–Levin 定理以及上述归约，可以把 3SAT 的 NP 完全性写成一条完整推理链：

$$
\begin{aligned}
&SAT\text{ is NP-complete},\\
&SAT\le_p 3SAT
\end{aligned}
\quad\Longrightarrow\quad
3SAT\text{ is NP-hard}.
$$

再结合

$$
3SAT\in NP,
$$

得到

$$
\boxed{
3SAT\text{ is NP-complete}
}
$$

## 3SAT 到 HAMPATH：用路径结构编码布尔赋值

归约

$$
3SAT\le_p HAMPATH
$$

把一个 3CNF 公式 $\phi$ 转换成图实例 $\langle G,s,t\rangle$，并要求

$$
\boxed{
\phi\text{ satisfiable}
\iff
\langle G,s,t\rangle\in HAMPATH
}
$$

也就是

$$
\phi\text{ satisfiable}
\iff
G\text{ 中存在一条从 }s\text{ 到 }t\text{ 的 Hamiltonian path}.
$$

构造的关键不是让图在外观上对应公式，而是让 Hamiltonian path 的合法走法编码 truth assignment。每个变量 $x_i$ 对应一个 variable gadget。为了恰好一次访问 gadget 中的所有节点，Hamiltonian path 只能选择两种一致的遍历方向之一，这两个方向分别表示

$$
x_i=True
$$

或

$$
x_i=False.
$$

因此，一条完整路径在全部 variable gadgets 中选择的方向共同定义了一个布尔赋值。

![[images/02_3SAT到HAMPATH_变量gadget.jpg]]

每个 clause $C_j$ 再对应一个 clause node。若 literal $x_i$ 出现在 $C_j$ 中，则把 $c_j$ 接到 $x_i$ gadget 中与 $x_i=True$ 方向相容的位置；若 $\neg x_i$ 出现在 $C_j$ 中，则连接到与 $x_i=False$ 方向相容的位置。路径只有在某个 literal 对当前赋值为真时，才能在对应位置绕行 clause node，再回到变量 gadget 的主路径。由于 Hamiltonian path 必须访问所有 clause nodes，因此每个 clause 都必须至少有一个 true literal。

![[images/03_3SAT到HAMPATH_clause节点.jpg]]

归约正确性需要证明两个方向。若 $\phi$ 可满足，则按照满足赋值为每个 variable gadget 选择对应的 True/False 遍历方向。因为每个 clause 至少有一个 true literal，可以在与该 literal 对应的合法位置插入 clause-node detour，于是得到一条从 $s$ 到 $t$ 且访问每个节点恰好一次的 Hamiltonian path。因此

$$
\phi\text{ satisfiable}
\Longrightarrow
\langle G,s,t\rangle\in HAMPATH.
$$

反向地，若构造图中存在 Hamiltonian path，则每个 variable gadget 的遍历方向定义一个变量赋值。所有 clause nodes 都必须被访问，而一个 clause node 只有在某个与当前变量方向相容的 literal 位置才能被插入路径，因此每个 clause 至少存在一个 true literal。于是

$$
\langle G,s,t\rangle\in HAMPATH
\Longrightarrow
\phi\text{ satisfiable}.
$$

合并两边即可得到

$$
\boxed{
\phi\text{ satisfiable}
\iff
\langle G,s,t\rangle\in HAMPATH
}
$$

整个构造只为每个变量、clause 与 literal occurrence 引入多项式数量的节点和边，因此归约函数可以在多项式时间内计算。由

$$
3SAT\text{ is NP-complete}
$$

和

$$
3SAT\le_p HAMPATH
$$

得到

$$
HAMPATH\text{ is NP-hard}.
$$

再结合此前已经证明的

$$
HAMPATH\in NP,
$$

最终得到

$$
\boxed{
HAMPATH\text{ is NP-complete}
}
$$

> [!important]
> NP 完全性证明可以统一整理成下面的结构：
>
> $$
> \begin{aligned}
> A\text{ is NP-complete}
> &\land A\le_p B\\
> &\Longrightarrow B\text{ is NP-hard},
> \end{aligned}
> $$
>
> 再配合
>
> $$
> B\in NP,
> $$
>
> 即可推出
>
> $$
> B\text{ is NP-complete}.
> $$
>
> 归约本身还必须说明映射构造、双向正确性和多项式时间规模。

## Cook–Levin 回顾与下一讲的连接

课堂开头重新回顾了 Cook–Levin 定理：

$$
\boxed{
SAT\text{ is NP-complete}
}
$$

其证明包含两部分。第一部分证明

$$
SAT\in NP,
$$

certificate 可以直接取一个变量赋值，并在多项式时间内验证该赋值是否使布尔公式为真。第二部分证明，对任意语言

$$
A\in NP,
$$

都有

$$
A\le_p SAT.
$$

设 $M$ 是在多项式时间内判定 $A$ 的 NTM。对输入 $w$，需要在多项式时间内构造布尔公式 $\phi_{M,w}$，满足

$$
\boxed{
w\in A
\iff
\phi_{M,w}\in SAT
}
$$

![[images/04_Cook-Levin定理回顾.jpg]]

为了实现这一映射，课堂重新引入 configuration 与 tableau。一个 configuration 由当前控制状态、纸带内容以及读写头位置共同确定。课件采用把状态符号放在读写头当前所扫描字符之前的字符串表示，因此一行字符串就可以完整表示某一时刻的 configuration。

![[images/05_TM格局回顾.jpg]]

将连续 configurations 按时间顺序逐行排列，得到 tableau。横轴表示 tape space，纵轴表示 computation time。Lecture 6 将进一步把“存在一条接受计算路径”转换成对 tableau 的布尔约束系统。

![[images/06_Tableau概念回顾.jpg]]

> [!summary]
> Lecture 5 的逻辑主线可以压缩为：
>
> $$
> SAT
> \le_p
> 3SAT
> \le_p
> HAMPATH
> $$
>
> 其中每一次归约都把已知问题的困难性传递给后续问题，而 Cook–Levin 定理提供整条链最初的 NP-complete 起点。
