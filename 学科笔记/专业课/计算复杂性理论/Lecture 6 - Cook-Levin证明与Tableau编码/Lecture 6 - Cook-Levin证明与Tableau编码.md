---
title: 计算复杂性理论 Lecture 6：Cook–Levin 证明与 Tableau 编码
tags:
  - 计算复杂性理论
  - Cook-Levin
  - SAT
  - NP-complete
  - tableau
  - reduction
---

# Lecture 6：Cook–Levin 证明与 Tableau 编码

Lecture 6 延续 Cook–Levin 定理的第二部分。目标是证明：对任意语言

$$
A\in NP,
$$

都存在多项式时间归约

$$
A\le_p SAT.
$$

设 $M$ 是判定 $A$ 的非确定性图灵机。对长度为 $N$ 的输入，假设 $M$ 在

$$
T=N^k
$$

步内停机。对每个具体输入 $w$，需要构造一个布尔公式 $\phi_{M,w}$，使

$$
\boxed{
w\in A
\iff
\phi_{M,w}\in SAT
}
$$

证明的核心不是编码 NTM 的整棵计算树，而是编码其中某一条可能的接受分支。该分支的完整计算历史被整理成一个有限 tableau，再利用布尔公式约束 tableau 必须表示 $M$ 在 $w$ 上的一次合法接受计算。

![[images/01_从任意NP语言归约到SAT.jpg]]

## Tableau 与布尔变量编码

一个 configuration 描述图灵机某一时刻的完整状态，包括纸带内容、控制状态以及读写头位置。课堂采用字符串化表示：状态符号 $q$ 被插入到当前读写头所扫描字符之前，因此单行字符串即可恢复一个完整 configuration。

由于

$$
T=N^k,
$$

一条接受分支至多包含 $T$ 级别的 configurations；同时，图灵机在 $T$ 步内能够访问的纸带区域长度至多也是 $O(T)$。因此，可以把该接受计算历史整理成一个规模为

$$
T\times T
$$

的 tableau。每一行对应一个 configuration，纵向表示 computation time，横向表示 tape space。第一行固定为 $M$ 在输入 $w$ 上的初始 configuration，后续每一行都必须由上一行经过一次合法 TM transition 得到，并最终到达接受 configuration。

![[images/02_Accepting_Tableau规模.jpg]]

令

$$
S=\Gamma\cup Q,
$$

其中 $\Gamma$ 是 tape alphabet，$Q$ 是状态集合。对每个 tableau 位置 $(i,j)$ 和每个可能符号 $\sigma\in S$，引入布尔变量

$$
x_{i,j,\sigma}.
$$

其语义定义为

$$
\boxed{
x_{i,j,\sigma}=True
\iff
\text{tableau 第 }i\text{ 行、第 }j\text{ 列的符号为 }\sigma
}
$$

其中

$$
1\le i\le T,
\qquad
1\le j\le T.
$$

由于机器 $M$ 在归约中固定，集合 $\Gamma$ 与 $Q$ 的大小都与输入长度 $N$ 无关，因此 $|S|$ 可以视为常数。

![[images/03_Tableau布尔变量编码.jpg]]

整个 SAT 公式被分成四组约束：

$$
\boxed{
\phi_{M,w}
=
\phi_{\mathrm{cell}}
\land
\phi_{\mathrm{start}}
\land
\phi_{\mathrm{move}}
\land
\phi_{\mathrm{accept}}
}
$$

它们分别保证：

- $\phi_{\mathrm{cell}}$：每个 tableau cell 恰好包含一个合法符号；
- $\phi_{\mathrm{start}}$：第一行是 $M$ 在 $w$ 上的初始 configuration；
- $\phi_{\mathrm{move}}$：相邻两行之间符合 $M$ 的合法 transition；
- $\phi_{\mathrm{accept}}$：tableau 中达到接受状态。

> [!important]
> Cook–Levin 构造可以概括为：
>
> $$
> \text{NTM accepting computation}
> \Longleftrightarrow
> \text{legal accepting tableau}
> \Longleftrightarrow
> \text{satisfying assignment of }\phi_{M,w}.
> $$
>
> 全局计算正确性被拆解为大量常数规模的局部约束，这是最终公式保持多项式规模的核心。

## 四类约束及其公式结构

$\phi_{\mathrm{start}}$ 固定 tableau 第一行。若输入为

$$
w=w_1w_2\cdots w_N,
$$

并按课堂中的 configuration 编码方式把初始状态 $q_0$ 放在第一个输入符号之前，则第一行的前若干位置必须满足

$$
x_{1,1,q_0}
\land
x_{1,2,w_1}
\land
x_{1,3,w_2}
\land
\cdots
\land
x_{1,N+1,w_N},
$$

其余位置再由 blank 符号补齐。于是可以把这一约束概括为

$$
\phi_{\mathrm{start}}
=
\left(
x_{1,1,q_0}
\land
\bigwedge_{j=1}^{N}x_{1,j+1,w_j}
\right)
\land
\left(
\bigwedge_{j=N+2}^{T}x_{1,j,\sqcup}
\right).
$$

$\phi_{\mathrm{accept}}$ 要求 tableau 中出现接受状态。按照课堂中以最终接受 configuration 作为 tableau 末行的表示，可以写为

$$
\boxed{
\phi_{\mathrm{accept}}
=
\bigvee_{j=1}^{T}
x_{T,j,q_{\mathrm{accept}}}
}
$$

这两类约束确定了计算历史的起点和终点。

![[images/04_phi_start与phi_accept.jpg]]

$\phi_{\mathrm{cell}}$ 约束每个 cell **恰好包含一个符号**。对任意位置 $(i,j)$，首先要求至少一个符号成立：

$$
\bigvee_{\sigma\in S}x_{i,j,\sigma}.
$$

随后要求任意两个不同符号不能同时成立：

$$
\bigwedge_{\substack{\sigma,\tau\in S\\\sigma\ne\tau}}
\left(
\neg x_{i,j,\sigma}
\lor
\neg x_{i,j,\tau}
\right).
$$

将所有 tableau 位置合并，可以写成

$$
\boxed{
\phi_{\mathrm{cell}}
=
\bigwedge_{i=1}^{T}
\bigwedge_{j=1}^{T}
\left[
\left(
\bigvee_{\sigma\in S}
x_{i,j,\sigma}
\right)
\land
\left(
\bigwedge_{\substack{\sigma,\tau\in S\\\sigma\ne\tau}}
(
\neg x_{i,j,\sigma}
\lor
\neg x_{i,j,\tau}
)
\right)
\right]
}
$$

因此，任意满足 $\phi_{\mathrm{cell}}$ 的赋值都会让每个 cell 对应唯一一个实际符号，而不会出现一个位置同时被多个 $x_{i,j,\sigma}$ 标记为 True 的情况。

![[images/05_phi_cell唯一符号约束.jpg]]

$\phi_{\mathrm{move}}$ 是整个构造中最关键的一组约束。TM 的一次 transition 只会改变读写头附近的局部内容，因此相邻两行是否构成合法的一步，不需要一次比较完整的两行，而可以通过所有局部

$$
2\times3
$$

neighborhood 来检查。课堂先列出 legal neighborhoods：例如读写头在某状态下根据转移函数写入新符号、移动并切换状态，或者远离读写头的普通字符在下一行保持不变。任何与机器 transition function 不一致的局部模式都属于 illegal neighborhood。

![[images/06_phi_move合法局部迁移.jpg]]

![[images/07_phi_move非法局部迁移.jpg]]

令 $\mathcal L$ 表示由机器 $M$ 的 transition function 决定的所有合法 $2\times3$ 局部模式。对 tableau 中每个局部窗口 $(i,j)$，要求其六个 cell 的取值与 $\mathcal L$ 中至少一个合法模式一致。若 $\operatorname{Enc}_{\ell}(i,j)$ 表示“位置 $(i,j)$ 处的窗口恰好匹配合法模式 $\ell$”的常数规模合取式，则

$$
\boxed{
\phi_{\mathrm{move}}
=
\bigwedge_{i=1}^{T-1}
\bigwedge_{j}
\left(
\bigvee_{\ell\in\mathcal L}
\operatorname{Enc}_{\ell}(i,j)
\right)
}
$$

这里的 $j$ 遍历所有能够放置宽度为 3 的局部窗口的位置。所有局部窗口都合法，就保证整行到下一行对应一次合法 TM step。

![[images/08_Tableau局部窗口.jpg]]

## 多项式规模与当前证明进度

机器 $M$ 是固定的，因此

$$
|S|
=
|\Gamma\cup Q|
$$

与输入长度 $N$ 无关。一个 $2\times3$ neighborhood 只有 6 个位置，所以所有可能局部模式的数量至多为

$$
|S|^6,
$$

它仍然只是常数。真正随输入增长的是 tableau 中 cell 与窗口的数量。

因为

$$
T=N^k,
$$

tableau 的 cell 数量为

$$
T^2=N^{2k}.
$$

于是 $\phi_{\mathrm{cell}}$ 的规模满足

$$
|\phi_{\mathrm{cell}}|
=
O(T^2)
=
O(N^{2k}).
$$

局部窗口数量同样为 $O(T^2)$，而每个窗口产生常数规模的约束，因此

$$
|\phi_{\mathrm{move}}|
=
O(T^2)
=
O(N^{2k}).
$$

边界约束的规模至多为

$$
|\phi_{\mathrm{start}}|
=
O(T),
\qquad
|\phi_{\mathrm{accept}}|
=
O(T).
$$

因此整体公式规模满足

$$
\begin{aligned}
|\phi_{M,w}|
&=
|\phi_{\mathrm{cell}}|
+
|\phi_{\mathrm{start}}|
+
|\phi_{\mathrm{move}}|
+
|\phi_{\mathrm{accept}}|\\
&=
O(T^2)\\
&=
O(N^{2k}),
\end{aligned}
$$

从而

$$
\boxed{
|\phi_{M,w}|=\operatorname{poly}(N)
}
$$

并且归约函数

$$
f(w)=\phi_{M,w}
$$

可以在多项式时间内写出。

![[images/09_phi_move公式与规模分析.jpg]]

按照本次课堂记录，证明目前主要推进了“接受计算 $\Rightarrow$ 可满足公式”的方向。若

$$
w\in A,
$$

则 NTM $M$ 至少存在一条接受分支。把该分支写成 accepting tableau，并按照 tableau 的实际内容给变量赋值：

$$
x_{i,j,\sigma}
=
\begin{cases}
True, & \text{若位置 }(i,j)\text{ 的实际符号为 }\sigma,\\
False, & \text{否则}.
\end{cases}
$$

此时第一行自动满足 $\phi_{\mathrm{start}}$，每个 cell 自动满足 $\phi_{\mathrm{cell}}$，相邻 configurations 的每个局部窗口自动满足 $\phi_{\mathrm{move}}$，最终接受 configuration 满足 $\phi_{\mathrm{accept}}$。因此

$$
\boxed{
w\in A
\Longrightarrow
\phi_{M,w}\in SAT
}
$$

> [!note]
> 完整 Cook–Levin 归约还需要反向证明
>
> $$
> \phi_{M,w}\in SAT
> \Longrightarrow
> w\in A.
> $$
>
> 本次课堂记录明确停留在单向证明，因此这里不把反向部分写成已讲授内容。后续只需利用四类约束恢复一张合法 accepting tableau，再对应回 $M$ 的接受计算分支。

本节的结构可以最终压缩为

$$
\boxed{
w\in A
\iff
\text{存在 }M\text{ 的 accepting tableau}
\iff
\phi_{M,w}\in SAT
}
$$

其中当前课堂已经完成左向到右向的一侧构造与多项式规模分析。Cook–Levin 定理的本质不是枚举所有赋值，而是把 NTM 的一条接受计算历史编码成多项式大小的局部约束系统；SAT 的满足赋值承担的是“证明某张 accepting tableau 存在”的角色。

即四个约束就是布尔公式，任意NP问题从初始状态到accept过程都可以填到tableau，也就是转化，完成NP问题归约到SAT问题
另一半证明，老师简单描述为填表然后就得到证明