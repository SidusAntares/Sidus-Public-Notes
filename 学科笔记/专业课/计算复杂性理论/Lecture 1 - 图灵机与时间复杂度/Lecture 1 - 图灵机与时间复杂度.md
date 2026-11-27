---
title: 计算复杂性理论 Lecture 1：图灵机与时间复杂度
tags:
  - 计算复杂性理论
  - Turing-Machine
  - Time-Complexity
  - Big-O
  - Small-o
---

# Lecture 1：图灵机与时间复杂度

> 本节课主线：**如何用图灵机（Turing Machine, TM）判定一个语言，以及如何用输入规模 $N$ 描述完成判定所需的时间。**
>
> 可以把逻辑链条记成：
>
> $$
> \text{语言 }A
> \longrightarrow
> \text{构造 TM }M\text{ 判定 }A
> \longrightarrow
> \text{统计最坏情况下的运行步数}
> \longrightarrow
> \text{用渐近符号描述增长速度}
> $$

---

## 一、图灵机（Turing Machine）

### 1. 图灵机的形式化定义

一个确定性单带图灵机可以写成七元组：

$$
M=(Q,\Sigma,\Gamma,\delta,q_0,q_{accept},q_{reject}).
$$

各符号含义如下：

| 符号                | 含义                                                                     |
| ----------------- | ---------------------------------------------------------------------- |
| $Q$               | **状态集合**（set of states），例如 $\{q_0,q_1,\ldots,q_{accept},q_{reject}\}$  |
| $\Sigma$          | **输入字母表**（input alphabet），不包含空白符 $\sqcup$                              |
| $\Gamma$          | **带字母表**（tape alphabet），满足 $\Sigma\subseteq\Gamma$，且 $\sqcup\in\Gamma$ |
| $\delta$          | **状态转移函数**（transition function）                                        |
| $q_0\in Q$        | 初始状态（initial state）                                                    |
| $q_{accept}\in Q$ | 接受状态（accepting state）                                                  |
| $q_{reject}\in Q$ | 拒绝状态（rejecting state），且 $q_{accept}\neq q_{reject}$                    |

课件中的转移函数写为：

$$
\delta:Q\times\Gamma\rightarrow Q\times\Gamma\times\{L,R,S\}.
$$

它表示：根据“**当前状态 + 读写头下方的符号**”，决定三件事：

1. 下一状态；
2. 在当前位置写入什么符号；
3. 读写头向左 $L$、向右 $R$ 或保持不动 $S$。

![[images/IMG_20260907_162114..jpg]]

---

## 二、TM “decide a language” 到底是什么意思

### 1. 语言判定问题

复杂性理论通常把一个计算问题写成一个**语言的成员判定问题（membership problem）**。

给定语言 $A$ 和输入串 $w$，我们问：

$$
w\in A\ ?
$$

所谓 **TM $M$ decides language $A$**，就是 $M$ 对任意输入 $w$ 都必须最终停机，并且：

$$
M(w)=
\begin{cases}
q_{accept}, & w\in A,\\
q_{reject}, & w\notin A.
\end{cases}
$$

因此可以把一次“判定”理解成：

```text
输入字符串 w
    ↓
放到图灵机纸带上，从 q0 开始
    ↓
不断按 δ 执行：读符号 → 写符号 → 移动读写头 → 改变状态
    ↓
┌──────────────────────┐
│ w ∈ A  → q_accept    │
│ w ∉ A  → q_reject    │
└──────────────────────┘
```

**关键点：decider 必须对每一个输入都停机。**

这也是后面讨论时间复杂度的前提：如果某个输入永远不停止，就无法给它一个有限的最坏运行时间上界。

---

### 2. 例 1：判定 $A=\{w\#w\mid w\in\{0,1\}^*\}$

语言：

$$
A=\{w\#w\mid w\in\{0,1\}^*\}.
$$

其中 $w$ 是只由 $0,1$ 组成的字符串，符号 $\#$ 将左右两部分分开。

例如：

$$
01100\#01100\in A,
$$

但

$$
01100\#01110\notin A.
$$

判定目标就是检查：

$$
\boxed{\#\text{ 左边的字符串是否与右边完全相同}}
$$

#### 高层算法（课件中的 high-level outline）

1. 从左向右找到左半部分第一个尚未标记的字符（$0$ 或 $1$）。
2. 标记它，例如：
   - $0\rightarrow X$；
   - $1\rightarrow Y$。
3. 越过 $\#$，在右半部分找到对应的第一个未标记字符。
4. 比较：
   - 左边原来是 $0$，右边必须也是 $0$；
   - 左边原来是 $1$，右边必须也是 $1$；
   - 不匹配则立即进入 $q_{reject}$。
5. 将右边匹配成功的字符也标记为 $X$ 或 $Y$。
6. 返回纸带开头，重复上述步骤。
7. 左右两侧都没有未标记字符，而且所有比较都成功，则进入 $q_{accept}$。

可以把一次循环概括为：

$$
\text{左边取一个字符}
\rightarrow
\text{记住它是 0 还是 1}
\rightarrow
\text{到右边找对应字符}
\rightarrow
\text{比较并标记}
\rightarrow
\text{回到开头}.
$$

![[images/IMG_20260907_162639..jpg]]

#### 对应的状态设计

课件给出的状态集合为：

$$
Q=\{q_0,q_{check0},q_{check1},q_{verify0},q_{verify1},q_{back},q_{finish},q_{accept},q_{reject}\}.
$$

可以按功能理解：

| 状态 | 作用 |
|---|---|
| $q_0$ | 从左侧寻找下一个尚未处理的字符 |
| $q_{check0}$ | 已经选中左侧的 $0$，向右移动到 $\#$ |
| $q_{check1}$ | 已经选中左侧的 $1$，向右移动到 $\#$ |
| $q_{verify0}$ | 在右侧检查对应字符是否为 $0$ |
| $q_{verify1}$ | 在右侧检查对应字符是否为 $1$ |
| $q_{back}$ | 一轮匹配结束后返回纸带左端 |
| $q_{finish}$ | 左侧已经处理完，检查右侧是否还存在多余字符 |
| $q_{accept}$ | 接受 |
| $q_{reject}$ | 拒绝 |

输入字母表与纸带字母表：

$$
\Sigma=\{0,1,\#\},
$$

$$
\Gamma=\{0,1,\#,X,Y,\sqcup\}.
$$

其中 $X,Y$ 是人为增加的**标记符号**，用于记录哪些位置已经处理过。

完整的状态转移函数 $\delta$ 较长，课件用逐项列举方式给出，复习时主要掌握“状态的职责”和上面的高层判定流程即可；完整形式保留在原图中：

![[images/IMG_20260907_165201..jpg]]

---

### 3. 例 2：判定长度是否为 2 的幂

课件给出的语言：

$$
A=\{0^{2^n}\mid n\ge 0\}.
$$

也就是：字符串只由 $0$ 构成，并且字符串长度必须是 $2$ 的幂。

例如：

$$
0\in A,\qquad 00\in A,\qquad 0000\in A,
$$

但

$$
00000\notin A.
$$

该图灵机的核心思路是**反复将当前剩余的 $0$ 数量减半**：

1. 用 $X$ 标记已经处理的 $0$；
2. 每一轮扫描中，每隔一个尚未处理的 $0$ 标记一个；
3. 如果这一轮发现尚未处理的 $0$ 数量为奇数且大于 $1$，则拒绝；
4. 扫描结束后回到纸带左端，再执行下一轮；
5. 如果最后只剩一个有效的 $0$，则接受。

其直觉等价于不断检查：

$$
|w|\rightarrow \frac{|w|}{2}\rightarrow \frac{|w|}{4}\rightarrow\cdots\rightarrow 1.
$$

只有当初始长度为

$$
1,2,4,8,16,\ldots
$$

时才能一直整除到 $1$。

课件给出的形式化构造中：

$$
Q=\{q_0,q_{start},q_{odd},q_{even},q_{back},q_{accept},q_{reject}\},
$$

$$
\Sigma=\{0\},
$$

$$
\Gamma=\{0,X,\sqcup\}.
$$

其中 $X$ 用于标记已经处理的 $0$。

完整转移函数见原图：

![[images/IMG_20260907_170408..jpg]]

---

## 三、多带图灵机（Multi-Tape TM）

多带图灵机拥有 $k$ 条纸带，每条纸带有独立读写头。

这里 $k$ 是一个**固定常数**，不能随着输入长度 $N$ 增长，即课件特别标注：

$$
k\text{ should not depend on }N.
$$

多带 TM 可能使算法描述和实际执行更方便，但在复杂性理论中，它并不会带来不可模拟的计算能力。

### 定理：多带 TM 可以由单带 TM 模拟

如果一个多带图灵机能够在时间 $t(N)$ 内判定语言 $A$，那么存在一个单带图灵机在

$$
\boxed{O(t(N)^2)}
$$

时间内判定同一个语言 $A$。

即：

$$
\text{multi-tape TM: }t(N)
\quad\Longrightarrow\quad
\text{1-tape TM: }O(t(N)^2).
$$

该定理说明：**改变纸带数量可能改变运行时间，但至多造成多项式级别的模拟开销。** 因此后面研究“多项式时间”和“指数时间”等粗粒度复杂度类别时，图灵机模型的这种差异通常不会破坏主要分类。

![[images/IMG_20260907_172646..jpg]]

---

## 四、时间复杂度：我们究竟在数什么

给定一个语言 $A$，我们已经可以问：

> 是否存在图灵机 $M$ 能够 decide $A$？

计算复杂性理论进一步问：

> **需要多少步才能 decide $A$？**

运行时间依赖于输入大小。课件规定：

$$
N=\text{输入字符串的长度（length of input string）}.
$$

长度相同的输入，其具体内容可能完全不同，因此运行步数也可能不同。时间复杂度通常考察**同一输入规模下的最坏情况（worst case）**。

可以写成：

$$
T_M(N)=\max_{|w|=N}\{\text{$M$ 在输入 $w$ 上执行的步数}\}.
$$

然后研究 $N$ 增大时 $T_M(N)$ 的**增长阶（order of growth）**，而不是纠结某个固定 $N$ 下的精确步数。

![[images/微信图片_20260907190026_17_151.jpg]]

---

## 五、Big-O：渐近上界

### 1. 定义

严格写法为：

$$
f(N)\in O(g(N))
$$

当且仅当存在常数 $c>0$ 和 $N_0$，使得

$$
\forall N\ge N_0,
\qquad
|f(N)|\le c|g(N)|.
$$

即：

$$
\boxed{
\exists c>0,\ \exists N_0,\ \forall N\ge N_0:
|f(N)|\le c|g(N)|
}
$$

直观上：

> $f(N)$ 的增长速度最终不会超过 $g(N)$ 的某个常数倍。

因此 Big-O 描述的是一个**渐近上界**。

### 2. 例子

$$
f(N)=3N^2+2N+1.
$$

当 $N$ 足够大时，例如 $N\ge1$：

$$
3N^2+2N+1\le 6N^2.
$$

因此：

$$
\boxed{3N^2+2N+1\in O(N^2)}.
$$

也可以看比值：

$$
\lim_{N\to\infty}\frac{3N^2+2N+1}{N^2}=3,
$$

比值趋向有限常数，因此二者具有相同的二次增长阶。

### 3. Big-O 不一定是紧确增长阶

例如：

$$
N\in O(N),
$$

同时也有：

$$
N\in O(N^2),\qquad N\in O(N^3).
$$

所以 $O(g(N))$ 只是在说“**不超过这个上界**”，并不自动表示它是最紧的上界。

---

## 六、small-o：严格更慢的增长

### 1. 定义

$$
f(N)\in o(g(N))
$$

当且仅当对于**任意**常数 $c>0$，都存在某个 $N_0$，使得：

$$
\forall N\ge N_0,
\qquad
|f(N)|<c|g(N)|.
$$

即：

$$
\boxed{
\forall c>0,\ \exists N_0,\ \forall N\ge N_0:
|f(N)|<c|g(N)|
}
$$

直观上：

> $f(N)$ 的增长速度**严格慢于** $g(N)$。

这与 Big-O 的关键区别在于：

- Big-O：**存在**某个常数倍能够压住 $f$；
- small-o：**任意小的正常数倍**最终都能够压住 $f$。

### 2. 常用极限判定

如果

$$
\lim_{N\to\infty}\frac{f(N)}{g(N)}=0,
$$

则

$$
\boxed{f(N)=o(g(N))}.
$$

例如：

$$
\lim_{N\to\infty}\frac{N}{N^2}
=
\lim_{N\to\infty}\frac1N
=0,
$$

所以：

$$
\boxed{N=o(N^2)}.
$$

但：

$$
\frac{N^2}{N^2}=1,
$$

所以：

$$
N^2\notin o(N^2).
$$

不过仍然有：

$$
N^2\in O(N^2).
$$

因此：

$$
\boxed{o(g(N))\subseteq O(g(N))}.
$$

也就是：

$$
f=o(g)\Longrightarrow f=O(g),
$$

反过来不一定成立。

### 3. 本节相关例子：$\log^2N$ 与 $N$

$$
\lim_{N\to\infty}\frac{(\log N)^2}{N}=0,
$$

所以：

$$
\boxed{(\log N)^2=o(N)}.
$$

若取自然对数，可用两次洛必达法则：

$$
\lim_{N\to\infty}\frac{(\ln N)^2}{N}
=
\lim_{N\to\infty}\frac{2\ln N}{N}
=
\lim_{N\to\infty}\frac{2}{N}
=0.
$$

---

## 七、图灵机的运行时间 $t(N)$

### 1. “TM runs in time $t(N)$” 的定义

令：

$$
t:\mathbb N\rightarrow\mathbb N.
$$

如果图灵机 $M$ 对所有长度为 $N$ 的输入都能够在最多 $t(N)$ 步内停机，则称：

$$
\boxed{M\text{ runs in time }t(N)}.
$$

也就是说：

$$
\forall w,\ |w|=N,
\qquad
\operatorname{steps}_M(w)\le t(N).
$$

注意这里仍然体现了**最坏情况**：不是只要求某些输入很快，而是长度为 $N$ 的所有输入都不能超过这个界。

---

## 八、时间复杂度类 $TIME(t(N))$

课件定义：

$$
\boxed{
TIME(t(N))
=
\left\{
A\ \middle|\
\begin{array}{l}
\exists\text{ deterministic 1-tape TM }M,\\
M\text{ decides }A,\\
M\text{ runs in time }O(t(N))
\end{array}
\right\}
}
$$

课件同时标注了常见记号：

$$
DTIME(t(N)).
$$

这里最需要注意的是：

> **$TIME(t(N))$ 不是一个运行时间数值，而是“语言的集合 / 复杂度类”。**

也就是说：

$$
A\in TIME(t(N))
$$

表示存在一台确定性单带图灵机，可以在 $O(t(N))$ 时间内判定语言 $A$。

### 例子

课件给出：

$$
A=\{a^kb^k\mid k\ge0\}\in TIME(N\log N).
$$

含义是：存在一台确定性单带 TM，可以在

$$
O(N\log N)
$$

时间内判定一个字符串是否属于

$$
\{a^kb^k\mid k\ge0\}.
$$

![[images/IMG_20260907_172844..jpg]]


---

## 九、时间复杂度的层次结构

随着允许的时间上界变大，能够在该时间内判定的语言只会更多，因此有自然的包含关系：

$$
TIME(N)
\subseteq
TIME(N\log N)
\subseteq
TIME(N^2)
\subseteq
\cdots
\subseteq
TIME(N^c)
\subseteq
TIME(c^N).
$$

其中固定常数 $c>1$ 时：

### 多项式时间（Polynomial Time）

典型形式为：

$$
N,\quad N\log N,\quad N^2,\quad \ldots,\quad N^c.
$$

后续通常把所有多项式时间语言统一写为复杂度类：

$$
P=\bigcup_{c\ge1}TIME(N^c).
$$

### 指数时间（Exponential Time）

典型形式：

$$
c^N,\qquad c>1.
$$

当 $N$ 增大时，指数函数远快于任意固定次数的多项式函数。因此复杂性理论会非常关注“一个问题是否能从指数级降低到多项式级”。

> 这里只根据课件图理解为复杂度类随时间预算增加而形成层次。是否为**严格包含**需要进一步的时间层次定理（Time Hierarchy Theorem），不能仅凭增长速度图直接断言每一层都严格不同。

![[images/1789027340468..jpg]]

---

## 十、本节课需要牢牢记住的逻辑链

### 1. “判定”与“复杂度”是两层问题

第一层：**能不能算？**

$$
\exists M:\ M\text{ decides }A\ ?
$$

第二层：**要算多久？**

$$
T_M(N)=?
$$

因此复杂性理论不是只问“图灵机能否解决问题”，而是进一步研究：

$$
\boxed{\text{解决问题需要多少计算资源？}}
$$

本节课先研究的是**时间资源**。

### 2. 一张关系图

```text
语言 A
  │
  │ 构造一台确定性 TM M
  ▼
M decides A
  │
  │ 对任意输入都必须停机
  ▼
长度为 N 的输入中取最坏情况
  │
  ▼
运行时间 T_M(N)
  │
  │ 忽略常数与低阶项，看增长阶
  ▼
O(·)、o(·)
  │
  ▼
A 属于哪个 TIME(t(N)) 复杂度类？
```

---

## 十一、符号速查

| 符号 | 含义 |
|---|---|
| $A$ | 一个语言，即字符串的集合 |
| $w$ | 输入字符串 |
| $|w|=N$ | 输入字符串长度为 $N$ |
| $M$ | 图灵机 |
| $M$ decides $A$ | $M$ 对所有输入停机，并正确判断输入是否属于 $A$ |
| $Q$ | 状态集合 |
| $\Sigma$ | 输入字母表 |
| $\Gamma$ | 纸带字母表 |
| $\delta$ | 状态转移函数 |
| $q_0$ | 初始状态 |
| $q_{accept}$ | 接受状态 |
| $q_{reject}$ | 拒绝状态 |
| $t(N)$ | 关于输入长度 $N$ 的时间上界函数 |
| $O(g(N))$ | 渐近上界：增长速度不超过 $g$ 的常数倍 |
| $o(g(N))$ | 严格更低的增长阶 |
| $TIME(t(N))$ / $DTIME(t(N))$ | 可由确定性 TM 在 $O(t(N))$ 时间内判定的语言集合 |
| Polynomial | 多项式时间，如 $N^c$ |
| Exponential | 指数时间，如 $c^N$ |

---

## 十二、复习时建议掌握到的程度

这一节不需要把每个例子的整张 $\delta$ 转移表逐行背下来，但至少应能自己解释以下内容：

1. 图灵机七元组中每一项是什么；
2. `M decides A` 为什么要求所有输入都停机；
3. 给定一个简单语言，如何用“高层步骤”描述 TM 的判定过程；
4. 为什么时间复杂度是输入长度 $N$ 的函数，并且通常取最坏情况；
5. Big-O 与 small-o 的量词区别：

   $$
   O:\ \exists c>0,
   \qquad
   o:\ \forall c>0;
   $$

6. $TIME(t(N))$ 是**语言类**而不是一个时间数值；
7. 多带 TM 的 $t(N)$ 时间可以被单带 TM 用 $O(t(N)^2)$ 时间模拟；
8. 能区分多项式增长与指数增长。
