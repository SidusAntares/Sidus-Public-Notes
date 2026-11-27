---
title: 计算复杂性理论 Lecture 2：多带图灵机、非确定性图灵机、P 与 NP
tags:
  - 计算复杂性理论
  - 图灵机
  - P
  - NP
  - NTM
  - HAMPATH
---

# Lecture 2：多带图灵机、非确定性图灵机、P 与 NP

本节课的主线可以概括为：

$$
\text{多带 TM 与单带 TM 的复杂度关系}
\rightarrow
\text{Class P}
\rightarrow
\text{确定性 TM 与非确定性 TM}
\rightarrow
\text{Class NP}
\rightarrow
\text{PATH / HAMPATH / COMPOSITE}
\rightarrow
P\stackrel{?}{=}NP
$$

其中最需要理解的不是记住某个具体算法，而是下面两个视角：

- **P：** 能否找到一个**确定性多项式时间算法**，直接判断输入是否属于某个语言；
- **NP：** 能否在多项式时间内**猜出一个候选解（一个计算分支 / certificate）并验证它**。形式上对应非确定性图灵机在多项式时间内完成判定。

> [!important]
> **NP 不是 “Not Polynomial（非多项式）”。**
> 
> NP 的全称是 **Nondeterministic Polynomial Time**，即“非确定性多项式时间”。

---

# 1. 单带 TM 与多带 TM

## 1.1 多带图灵机

多带图灵机（multi-tape TM）有多条磁带，每条磁带各有一个读写头。一次转移可以同时读取多个带上的符号、写入符号并移动各自的读写头。

多带结构通常可以让算法写得更直接、运行得更快，但它并不会从根本上改变“多项式时间可解”这一概念。

![[images/IMG_20260910_161752..jpg]]

## 1.2 单带模拟多带的定理

> [!theorem] 单带模拟多带 TM
> 如果一台多带图灵机能够在时间 $t(N)$ 内判定语言 $A$，那么存在一台单带图灵机能够在
> 
> $$
> O(t(N)^2)
> $$
> 
> 时间内判定同一个语言 $A$。

课件中的核心思想是：把多条磁带的内容编码到一条磁带上，中间使用分隔符区分不同磁带，并额外记录各带读写头所在位置。

假设原来的多带 TM 一共运行

$$
t(N)
$$

步。

运行 $t(N)$ 步以后，每条磁带被访问的有效区域长度不会超过 $O(t(N))$，因此单带 TM 编码整个多带配置所需的有效磁带长度也是

$$
O(t(N)).
$$

为了模拟多带 TM 的**一步**，单带 TM 需要扫描这段编码区域，找到各读写头并进行对应更新，因此一次模拟需要

$$
O(t(N))
$$

步。

而多带 TM 总共有 $t(N)$ 步，所以总模拟时间为

$$
O(t(N))\cdot t(N)
=
O(t(N)^2).
$$

![[images/1789028433433..jpg]]

因此，如果原多带机器是多项式时间，例如

$$
t(N)=N^k,
$$

那么单带模拟后的时间为

$$
O(t(N)^2)
=
O(N^{2k}),
$$

仍然是多项式时间。

> [!important]
> 这就是本节后面定义 $P$ 时可以放心选用单带 TM 的原因：
> 
> **多带与单带之间可能有效率差异，但不会把“多项式”变成“非多项式”。**

---

# 2. Model Independence：为什么可以固定一种计算模型

课堂给出的核心结论是：

> 所有“合理”的确定性计算模型之间，其计算成本至多存在**多项式级别的差异**。

因此，如果我们只关心：

$$
\boxed{\text{某个问题是否能够在多项式时间内解决}}
$$

那么采用哪一种合理的确定性计算模型通常不影响结论。

例如：

- 多带 TM 用 $N^3$ 时间；
- 单带 TM 模拟后也许变成 $N^6$；

虽然具体效率不同，但它们都仍然属于多项式时间。

![[images/1789028930559..jpg]]

因此后续定义复杂度类时，可以统一使用 **1-tape TM**，避免模型差异干扰讨论。

---

# 3. 确定性时间复杂度类 DTIME

> [!definition] DTIME
> 
> $$
> \operatorname{DTIME}(t(N))
> =
> \left\{
> A\;\middle|\;
> \begin{array}{l}
> \text{存在一台单带确定性图灵机（DTM）}\\
> \text{在 }O(t(N))\text{ 时间内判定语言 }A
> \end{array}
> \right\}.
> $$

也就是说：

$$
A\in \operatorname{DTIME}(t(N))
$$

表示存在一个确定性算法，在输入长度为 $N$ 时，用 $O(t(N))$ 步完成：

$$
x\in A?
$$

的判定。

---

# 4. Class P

## 4.1 定义

> [!definition] Class P
> 
> $$
> \boxed{
> P=\bigcup_{k\ge 0}\operatorname{DTIME}(N^k)
> }
> $$
> 
> 即：能够被确定性图灵机在多项式时间内判定的所有语言。

换句话说，只要存在某个常数 $k$，使得语言 $A$ 可以在

$$
O(N^k)
$$

时间内被确定性 TM 判定，那么：

$$
A\in P.
$$

这里的重点是“**存在某个多项式时间算法**”，而不是要求某个固定的次数。

例如：

$$
O(N),\quad O(N^2),\quad O(N^{10})
$$

在复杂度类的意义下都属于多项式时间。

---

## 4.2 “P = easily solvable” 应该怎样理解

课堂上把 $P$ 直观描述为：

> problems that are “easily solvable”

这里的 “easy” 是一个**复杂度理论术语上的直觉**，严格含义只是：

$$
\boxed{\text{存在多项式时间确定性算法}}
$$

并不意味着实际运行一定很快。

课件给了一个提醒：即使某算法是 $O(N^3)$，如果

$$
N=10^9,
$$

那么

$$
N^3=10^{27},
$$

在现实中仍然可能完全不可运行。

所以：

$$
\text{polynomial-time}
\neq
\text{practically fast}.
$$

---

# 5. PATH 问题属于 P

## 5.1 PATH 的语言定义

给定一个有向图 $G$ 和两个节点 $s,t$，判断从 $s$ 到 $t$ 是否存在一条路径。

形式化写为：

$$
\boxed{
PATH=
\{
\langle G,s,t\rangle
\mid
G\text{ 中存在一条从 }s\text{ 到 }t\text{ 的路径}
\}
}
$$

![[images/1789029301800..jpg]]

因此问题是判断：

$$
\langle G,s,t\rangle\in PATH?
$$

---

## 5.2 确定性算法

课堂给出的算法是“不断标记可达节点”。

### 输入

$$
\langle G,s,t\rangle
$$

### 算法

1. 标记节点 $s$；
2. 重复下面的过程，直到没有新的节点被标记：
   - 对每个已经标记的节点 $x$；
   - 扫描图 $G$；
   - 如果 $(x,y)$ 是一条边，则标记 $y$；
3. 如果最后 $t$ 被标记，则 Accept；
4. 否则 Reject。

伪代码可以写成：

```text
Mark s

repeat
    for each marked node x:
        for each node y:
            if (x,y) is an edge:
                mark y
until no new node is marked

if t is marked:
    accept
else:
    reject
```

![[images/1789029396891..jpg]]

### 为什么正确

从 $s$ 出发，每一轮都会把当前已知可达节点的下一层邻居标记出来。

因此算法结束时：

$$
y\text{ 被标记}
\iff
s\leadsto y.
$$

于是：

$$
t\text{ 被标记}
\iff
s\leadsto t.
$$

---

## 5.3 为什么 PATH 属于 P

课堂按朴素扫描方式给出了一个多项式上界。若节点数量按 $N$ 量级计算：

- 最多标记 $O(N)$ 个节点；
- 对每个已标记节点扫描图；
- 每次扫描本身仍只需要多项式时间。

课上的粗略估计可以得到类似

$$
O(N^3)
$$

的上界。

这个上界未必是最紧的，但证明 $PATH\in P$ 时根本不需要找到最优复杂度，只需证明存在某个多项式上界即可：

$$
O(N^3)\subseteq \text{poly}(N).
$$

因此：

$$
\boxed{PATH\in P}.
$$

---

# 6. 确定性 TM 与非确定性 TM

这是本节最重要的概念转折。

## 6.1 Configuration（格局）

一个图灵机的 **configuration** 可以理解成某一时刻机器的完整状态，包括：

- 当前控制状态；
- 磁带内容；
- 读写头位置。

记为：

$$
C_0,C_1,C_2,\ldots
$$

---

## 6.2 确定性图灵机 DTM

对于确定性图灵机，一个 configuration 的下一步是唯一确定的：

$$
C_0
\rightarrow
C_1
\rightarrow
C_2
\rightarrow
\cdots
\rightarrow
C_{\text{accept/reject}}.
$$

所以它的整个计算过程是一条**线性的计算路径**。

![[images/IMG_20260910_165302..jpg]]

形式上可以把转移函数理解成：

$$
\delta(q,a)=\text{唯一的下一动作}.
$$

因此在相同状态、相同带符号下，机器不会出现多个不同选择。

---

## 6.3 非确定性图灵机 NTM

非确定性图灵机（Non-deterministic Turing Machine, NTM）允许：

> 从同一个 configuration 出发，存在多个合法的下一 configuration。

也就是：

$$
C
\rightarrow
\begin{cases}
C_1\\
C_2\\
\vdots\\
C_k
\end{cases}
$$

如果继续展开，就形成一棵 **computation tree（计算树）**：

```text
                    C0
              /      |      \
            C1       C2       C3
           / \        |      / | \
         ... ...     ...   ... ... ...
```

![[images/IMG_20260910_165349..jpg]]

这里可以把每一条从根到叶的路径称为一个 **branch（计算分支）**。

> [!important]
> “很多分支同时展开”主要是数学模型上的理解。
> 
> NTM 不是在说现实中真的有无穷多台机器并行运行，而是通过这种模型定义一种新的复杂度度量。

---

# 7. NTM 的时间复杂度与接受条件

## 7.1 NTM 的时间

> [!definition] NTM 在时间 $t(N)$ 内运行
> 如果对于长度为 $N$ 的任意输入，计算树中的**每一个分支**都在至多
> 
> $$
> t(N)
> $$
> 
> 步内停机，则称该 NTM runs in time $t(N)$。

因此 NTM 时间看的是**最深分支**，而不是计算树所有节点数量之和。

可以直观写成：

$$
T_{NTM}(x)
=
\max_{\text{branch }b}
\{\text{branch }b\text{ 的长度}\}.
$$

这一点对理解 HAMPATH 非常关键。

---

## 7.2 NTM 的接受条件

> [!definition] NTM Accept
> 一台 NTM 接受输入 $x$，当且仅当它的计算树中**至少存在一个接受分支**。

即：

$$
\boxed{
M\text{ accepts }x
\iff
\exists\text{ branch }b,\ b\text{ accepts}
}
$$

因此：

- 有一个分支 Accept $\Rightarrow$ 整台 NTM Accept；
- 如果所有分支都 Reject $\Rightarrow$ 整台 NTM Reject。

对于一个**判定器（decider）**，还要求所有分支最终都必须停机。

![[images/IMG_20260910_165553..jpg]]

---

# 8. NTIME 与 Class NP

## 8.1 NTIME

> [!definition] NTIME
> 
> $$
> \operatorname{NTIME}(t(N))
> =
> \left\{
> A\;\middle|\;
> \begin{array}{l}
> \text{存在一台单带非确定性图灵机}\\
> \text{在 }O(t(N))\text{ 时间内判定 }A
> \end{array}
> \right\}.
> $$

它与 DTIME 的区别只是计算模型：

$$
\operatorname{DTIME}
\quad\text{使用 DTM},
$$

$$
\operatorname{NTIME}
\quad\text{使用 NTM}.
$$

---

## 8.2 NP 的定义

> [!definition] Class NP
> 
> $$
> \boxed{
> NP=
> \bigcup_{k\ge0}\operatorname{NTIME}(N^k)
> }
> $$
> 
> 即：能够由非确定性图灵机在多项式时间内判定的语言。

![[images/IMG_20260910_170111..jpg]]

因此：

$$
A\in NP
$$

意味着存在一台 NTM，使得：

- 每个分支的长度至多是多项式；
- 若 $x\in A$，至少有一个分支接受；
- 若 $x\notin A$，所有分支都拒绝。

---

# 9. 怎样真正理解 P 与 NP

课堂上的两句话非常关键：

$$
P:\text{“easily solvable”}
$$

$$
NP:\text{“easily verifiable”}
$$

![[images/IMG_20260910_170214..jpg]]

更精确地说：

## P：直接求解 / 直接判定

对于：

$$
x\in A?
$$

我们能在确定性多项式时间内直接算出答案：

```text
输入 x
  ↓
确定性算法
  ↓
Accept / Reject
```

也就是：

$$
\boxed{\text{Polynomial-time solve}}
$$

---

## NP：猜一个候选，然后验证

NP 常常可以按下面的过程理解：

```text
输入 x
  ↓
非确定地猜一个候选解 / certificate
  ↓
确定性地验证这个候选解
  ↓
Accept / Reject
```

重点是：

$$
\boxed{\text{如果答案确实是 YES，则存在一个容易验证的“证据”}}
$$

这与 NTM 的计算树完全对应：

- 每个分支代表一种“猜测”；
- 只要某一条分支猜中了正确的 certificate；
- 后面的验证过程能在多项式时间内确认；
- 整台 NTM 就接受。

> [!important] 对你课堂理解的修正
> 你可以把它记成：
> 
> - **P：** 找一个确定性多项式算法，直接判定；
> - **NP：** 非确定地“选中”一个候选分支，然后在多项式时间内验证。
> 
> 但 NP 不是说“随便给我一个分支都能接受”，而是：
> 
> $$
> \exists\text{ 一个正确分支}
> $$
> 
> 能通过验证。

---

# 10. NP 的 verifier / certificate 等价理解

这一部分可以帮助理解课上的“verify membership”。

语言 $A$ 属于 NP，可以等价理解为存在：

- 一个确定性多项式时间验证器 $V$；
- 一个多项式 $p(N)$；

使得：

$$
\boxed{
x\in A
\iff
\exists c,\ |c|\le p(|x|),\ V(x,c)=1
}
$$

其中：

- $x$：原问题输入；
- $c$：certificate / witness，即候选解；
- $V$：验证程序。

所以 NP 的重点不是“我能不能快速把答案找出来”，而是：

> **如果有人把一个正确候选答案交给我，我能不能在多项式时间内验证它。**

HAMPATH 正好是最典型的例子。

---

# 11. HAMPATH：哈密顿路径问题

## 11.1 定义

给定图 $G$、起点 $s$、终点 $t$。

哈密顿路径要求：

- 从 $s$ 出发；
- 到 $t$ 结束；
- 图中每个节点恰好访问一次。

定义语言：

$$
\boxed{
HAMPATH
=
\{
\langle G,s,t\rangle
\mid
G\text{ 中存在从 }s\text{ 到 }t\text{ 的 Hamiltonian path}
\}
}
$$

课堂要证明的是：

$$
\boxed{HAMPATH\in NP}.
$$

注意这里并不是证明：

$$
HAMPATH\in P.
$$

---

# 12. 证明 $HAMPATH\in NP$

假设图 $G$ 中共有 $m$ 个节点。

要证明 $HAMPATH\in NP$，只需要构造一台**多项式时间 NTM**。

---

## 12.1 第一步：非确定地猜一条路径

NTM 非确定地写出一个节点序列：

$$
v_1,v_2,\ldots,v_m.
$$

每个位置都有 $m$ 个节点可以选择，因此所有可能序列数量为：

$$
\underbrace{m\times m\times\cdots\times m}_{m\text{ 次}}
=
m^m.
$$

于是计算树可以看成：

- 深度：$m$；
- 每一层约有 $m$ 种选择；
- 叶子总数：$m^m$。

![[images/IMG_20260910_170735..jpg]]

如果一台**确定性 TM** 真正枚举所有这些序列，那么需要处理：

$$
m^m
$$

种候选，显然不是多项式时间。

但 NTM 的复杂度**不是所有分支数量之和**。

对于 NTM，沿某一条分支只需要连续做 $m$ 次选择：

$$
v_1\to v_2\to\cdots\to v_m.
$$

所以“猜测候选路径”这一阶段的单分支深度只有：

$$
O(m).
$$

这就是非确定性模型最需要理解的地方：

$$
\boxed{
m^m\text{ 个候选分支}
\neq
m^m\text{ 的 NTM 运行时间}
}
$$

NTM 的运行时间由最长分支决定，而不是叶子总数决定。

---

## 12.2 第二步：确定性验证猜到的序列

现在已经有：

$$
v_1,v_2,\ldots,v_m.
$$

接下来确定性检查它是否真的是 Hamiltonian path。

需要检查：

### 条件 1：起点正确

$$
v_1=s.
$$

### 条件 2：终点正确

$$
v_m=t.
$$

### 条件 3：相邻节点之间都有边

对于：

$$
i=1,2,\ldots,m-1,
$$

检查：

$$
(v_i,v_{i+1})\in E.
$$

### 条件 4：没有节点重复

检查：

$$
v_i\neq v_j,\qquad i\neq j.
$$

若全部满足，则 Accept；否则 Reject。

即：

$$
\boxed{
\begin{aligned}
&v_1=s,\\
&v_m=t,\\
&(v_i,v_{i+1})\in E,\quad 1\le i<m,\\
&v_i\neq v_j,\quad i\neq j.
\end{aligned}
}
$$

这些检查都可以在关于输入大小的多项式时间内完成。

---

## 12.3 为什么证明完成

整个过程是：

$$
\text{Guess}
+
\text{Verify}.
$$

即：

$$
\underbrace{\text{非确定地猜 }v_1,\ldots,v_m}_{\text{单分支多项式时间}}
+
\underbrace{\text{确定性验证}}_{\text{多项式时间}}.
$$

因此每个分支都在多项式时间内结束。

更重要的是：

### 如果图中确实存在 Hamiltonian path

计算树中一定存在某一个分支，恰好猜到：

$$
v_1,v_2,\ldots,v_m
$$

这条正确路径。

该分支验证通过，因此整台 NTM Accept。

### 如果图中不存在 Hamiltonian path

无论猜出哪个序列，验证都不会通过。

因此所有分支 Reject，整台 NTM Reject。

所以：

$$
\boxed{HAMPATH\in NP}.
$$

![[images/IMG_20260910_171536..jpg]]

---

# 13. PATH 与 HAMPATH 为什么很适合比较

这两个问题表面上非常相似：

## PATH

$$
\langle G,s,t\rangle
\mapsto
\text{是否存在任意一条 }s\to t\text{ 路径？}
$$

课堂已经给出了确定性多项式算法：

$$
PATH\in P.
$$

---

## HAMPATH

额外要求：

$$
\text{路径必须访问每一个节点恰好一次}.
$$

课堂没有给出一个确定性多项式算法，但可以：

1. 猜一条完整候选路径；
2. 多项式时间检查它。

因此：

$$
HAMPATH\in NP.
$$

目前能确定的是：

$$
P\subseteq NP.
$$

所以当然也有：

$$
PATH\in NP.
$$

但：

$$
HAMPATH\stackrel{?}{\in}P
$$

不能仅从这节课得到结论。

---

# 14. 为什么 $P\subseteq NP$

> [!theorem]
> 
> $$
> \boxed{P\subseteq NP}
> $$

原因非常直接：

> 任何确定性图灵机都可以看成一种特殊的非确定性图灵机——只不过它每一步永远只有一个选择。

即：

$$
DTM
\subseteq
NTM.
$$

所以若某语言能被 DTM 在多项式时间内解决，那么 NTM 当然也能用同样的唯一分支解决。

因此：

$$
\boxed{P\subseteq NP}.
$$

![[images/IMG_20260910_172045..jpg]]

---

# 15. P vs. NP

已经知道：

$$
P\subseteq NP.
$$

真正未知的是：

$$
\boxed{P=NP?}
$$

即：

> 所有能够在多项式时间内验证的问题，是否也都能够在多项式时间内直接求解？

目前有两种逻辑可能：

$$
P=NP
$$

或：

$$
P\neq NP.
$$

这就是复杂性理论最核心的问题之一。

---

# 16. 课堂中的集合示意图

课件用集合图表示：

- $P$ 位于 $NP$ 内部；
- PATH、COMPOSITE、PRIME 等已知位于 $P$；
- HAMPATH、SAT、3SAT、CLIQUE 等位于 $NP$，并在课件中标为典型 NP-complete 问题；
- 某些问题的位置需要进一步研究。

![[images/IMG_20260910_171654..jpg]]

这页的核心不是记住每个问题的位置，而是建立：

$$
P\subseteq NP
$$

的集合直觉。

---

# 17. COMPOSITE：合数问题为什么属于 NP

## 17.1 问题定义

课件定义：

$$
COMPOSITE
=
\{
x
\mid
x\text{ 不是素数，且 }x\text{ 用二进制表示}
\}.
$$

等价地：

$$
\boxed{
COMPOSITE
=
\{
x
\mid
\exists y,z>1,\ x=yz
\}
}
$$

其中 $x$ 使用二进制编码。

并且：

$$
COMPOSITE=\overline{PRIME}.
$$

![[images/IMG_20260910_172236..jpg]]

---

# 18. 为什么输入长度必须看“二进制位数”

这是 COMPOSITE 例子里最容易漏掉的一点。

假设输入数为：

$$
x.
$$

复杂度中的输入大小不是数值 $x$ 本身，而是表示 $x$ 所需要的二进制位数：

$$
N=\lceil \log_2(x+1)\rceil.
$$

因此一个 $N$ 位二进制数的数值量级最高可以达到：

$$
x<2^N.
$$

所以若确定性算法尝试：

```text
y = 2,3,4,...,x-1
```

逐个试除，那么候选数量可能达到：

$$
O(2^N),
$$

相对于真正的输入长度 $N$ 是指数级的。

这就是课件中特别写出：

$$
2^N
$$

个可能数的原因。

---

# 19. 证明 $COMPOSITE\in NP$

输入：

$$
x,
$$

输入长度为 $N$ 位。

## 第一步：非确定地猜一个因子

NTM 非确定地选择：

$$
1<y<x.
$$

因为 $x<2^N$，可能的 $y$ 有指数多个：

$$
O(2^N).
$$

若 DTM 挨个枚举，朴素地看会需要指数数量的候选。

但 NTM 只需要沿一条分支写下某个 $N$ 位左右的 $y$，所以猜测阶段单分支只需要多项式时间。

## 第二步：验证

确定性检查：

$$
x\bmod y=0?
$$

如果：

$$
x\bmod y=0,
$$

则 Accept。

否则 Reject。

![[images/IMG_20260910_172554..jpg]]

如果 $x$ 是合数，那么存在：

$$
x=yz,\qquad y,z>1.
$$

所以至少有一个分支会猜中正确因子 $y$，并通过验证。

如果 $x$ 是素数，则任何：

$$
1<y<x
$$

都不能整除 $x$，所以所有分支都拒绝。

因此：

$$
\boxed{COMPOSITE\in NP}.
$$

---

# 20. COMPOSITE 的例子告诉了我们什么

这个例子的真正作用不是说明 COMPOSITE “很难”。

恰恰相反，课件后面特别备注：后来已经有确定性多项式时间算法，因此：

$$
\boxed{COMPOSITE\in P}.
$$

又因为 $P$ 对补集封闭：

> [!theorem] P 对补集封闭
> 
> $$
> A\in P
> \Longrightarrow
> \overline A\in P.
> $$

原因很简单：若存在一个多项式时间 decider 判断 $A$，把它的 Accept 和 Reject 对调，就得到 $\overline A$ 的多项式时间 decider。

因为：

$$
COMPOSITE=\overline{PRIME},
$$

所以：

$$
COMPOSITE\in P
\iff
PRIME\in P.
$$

这一例子也提醒：

> [!important]
> 证明一个问题属于 NP，**绝不等于**证明它“不属于 P”。
> 
> 因为：
> 
> $$
> P\subseteq NP.
> $$

很多 P 中的问题本来就同时属于 NP。

---

# 21. DTM 与 NTM 的核心对照

| 对比项 | DTM | NTM |
|---|---|---|
| 全称 | Deterministic TM | Non-deterministic TM |
| 一个 configuration 的后继 | 唯一 | 可以有多个 |
| 计算结构 | 一条线 | 一棵计算树 |
| 接受 | 唯一路径进入 Accept | 至少一个分支进入 Accept |
| 时间度量 | 唯一计算路径长度 | 最长分支长度 |
| 多项式时间类 | $P$ | $NP$ |
| 典型思路 | 直接计算 / 判定 | Guess + Verify |

可以把计算结构记成：

$$
\text{DTM: }
C_0\to C_1\to C_2\to\cdots
$$

而：

$$
\text{NTM: }
C_0
\to
\begin{cases}
C_{1,1}\\
C_{1,2}\\
\vdots
\end{cases}
\to\cdots
$$

---

# 22. P 与 NP 的核心对照

| | $P$ | $NP$ |
|---|---|---|
| 正式定义 | $\bigcup_{k\ge0}DTIME(N^k)$ | $\bigcup_{k\ge0}NTIME(N^k)$ |
| 使用机器 | DTM | NTM |
| 直观理解 | 多项式时间可求解 | 多项式时间可验证 |
| 候选解 | 算法自己确定地找到结果 | 可非确定地猜 certificate |
| 验证 | 属于整个求解过程 | 猜中后可快速验证 |
| 已知关系 | $P\subseteq NP$ | 是否等于 $P$ 未知 |

最值得记住的一句话是：

$$
\boxed{
P:\text{“能快速算出来”}
\qquad
NP:\text{“给出正确答案后能快速验出来”}
}
$$

其中“快速”严格指：

$$
\boxed{\text{polynomial time}}.
$$

---

# 23. 三个课堂例子放在一起看

## PATH

certificate 不重要，因为本身就有确定性多项式算法：

$$
\boxed{PATH\in P}.
$$

---

## HAMPATH

不知道是否能像 PATH 那样直接快速求解，但如果别人给出一条候选路径：

$$
(v_1,\ldots,v_m),
$$

可以多项式时间验证。

因此：

$$
\boxed{HAMPATH\in NP}.
$$

---

## COMPOSITE

如果别人给一个因子 $y$，只需要验证：

$$
x\bmod y=0.
$$

所以很容易得到：

$$
COMPOSITE\in NP.
$$

但事实上它还有确定性多项式算法，因此：

$$
\boxed{COMPOSITE\in P\subseteq NP}.
$$

---

# 24. 本节最容易混淆的几个点

## 24.1 NP 不是“指数时间问题集合”

错误理解：

$$
NP=\text{不能在多项式时间求解的问题}.
$$

这是错误的。

正确的是：

$$
NP=\text{可以被 NTM 在多项式时间内判定的问题}.
$$

并且：

$$
P\subseteq NP.
$$

---

## 24.2 NTM 有指数多个分支，不代表它的时间就是指数

HAMPATH 中可能有：

$$
m^m
$$

个叶子。

但 NTM 时间看：

$$
\text{branch depth},
$$

不是：

$$
\text{number of leaves}.
$$

因此猜 $m$ 个节点只需要深度：

$$
O(m).
$$

---

## 24.3 “验证一个分支”不是说所有分支都正确

对 YES-instance：

$$
x\in A,
$$

只要求：

$$
\exists\text{ accepting branch}.
$$

其他大量分支完全可以 Reject。

---

## 24.4 证明 $A\in NP$ 不需要证明 $A\notin P$

因为：

$$
P\subseteq NP.
$$

例如：

$$
COMPOSITE\in P
$$

同时当然也有：

$$
COMPOSITE\in NP.
$$

---

## 24.5 输入规模是编码长度

对图问题，输入规模来自图的编码长度；

对整数 $x$，若使用二进制：

$$
N=\Theta(\log x).
$$

因此：

$$
x\approx 2^N.
$$

复杂度必须关于 $N$ 分析，而不能直接把整数数值 $x$ 当输入长度。

---

# 25. 本节公式与符号速查

## 单带模拟多带

$$
\boxed{
t(N)
\longrightarrow
O(t(N)^2)
}
$$

---

## DTIME

$$
\boxed{
DTIME(t(N))
=
\{A\mid
\exists\text{ 1-tape DTM deciding }A
\text{ in }O(t(N))
\}
}
$$

---

## P

$$
\boxed{
P=
\bigcup_{k\ge0}DTIME(N^k)
}
$$

---

## NTIME

$$
\boxed{
NTIME(t(N))
=
\{A\mid
\exists\text{ 1-tape NTM deciding }A
\text{ in }O(t(N))
\}
}
$$

---

## NP

$$
\boxed{
NP=
\bigcup_{k\ge0}NTIME(N^k)
}
$$

---

## NTM 接受

$$
\boxed{
M\text{ accepts }x
\iff
\exists\text{ accepting branch}
}
$$

---

## PATH

$$
\boxed{
PATH=
\{\langle G,s,t\rangle
\mid
\exists\text{ path from }s\text{ to }t
\}
}
$$

$$
\boxed{PATH\in P}
$$

---

## HAMPATH

$$
\boxed{
HAMPATH=
\{\langle G,s,t\rangle
\mid
\exists\text{ Hamiltonian path from }s\text{ to }t
\}
}
$$

$$
\boxed{HAMPATH\in NP}
$$

---

## COMPOSITE

$$
\boxed{
COMPOSITE=
\{x\mid \exists y,z>1,\ x=yz\}
}
$$

$$
\boxed{COMPOSITE\in NP}
$$

课堂后续备注：

$$
\boxed{COMPOSITE\in P}
$$

---

## P 与 NP

$$
\boxed{P\subseteq NP}
$$

而：

$$
\boxed{P\stackrel{?}{=}NP}
$$

仍是核心开放问题。

---

# 26. 考试 / 复习时建议能独立说明的内容

本节至少应该能够不看课件回答下面这些问题：

1. 为什么多带 TM 可以用单带 TM 在 $O(t(N)^2)$ 时间内模拟？
2. 为什么这个定理说明“是否属于 P”基本不依赖合理计算模型？
3. 写出 $DTIME(t(N))$ 和 $P$ 的定义。
4. 说明为什么 $PATH\in P$。
5. 什么叫 configuration？
6. DTM 和 NTM 的计算过程为什么分别是一条路径和一棵树？
7. NTM 的时间为什么看最长分支而不是总分支数？
8. NTM 在什么条件下接受输入？
9. 写出 $NTIME(t(N))$ 和 $NP$ 的定义。
10. 用“Guess + Verify”解释 NP。
11. 完整证明为什么 $HAMPATH\in NP$。
12. 为什么 HAMPATH 的 $m^m$ 个候选不会让 NTM 时间直接变成 $m^m$？
13. 为什么 $P\subseteq NP$？
14. 为什么 $COMPOSITE\in NP$？
15. 为什么分析 COMPOSITE 时输入长度是 $N=\Theta(\log x)$ 而不是 $x$？
16. 为什么“$A\in NP$”不能推出“$A\notin P$”？
17. $P=NP?$ 到底在问什么？

如果上述问题都能独立解释，本节课的核心逻辑就已经掌握。
