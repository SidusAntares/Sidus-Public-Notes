---
tags: [计算机网络, 局域网, Ethernet, CSMA-CD, 二进制指数退避]
aliases: [第十节课 局域网与CSMA-CD]
---

# 第十节课：局域网、以太网与 CSMA/CD

> [!abstract] 本节主线
> 本节从局域网共享介质出发，介绍以太网帧和媒体访问控制，再推导经典共享半双工以太网的 CSMA/CD。核心关系是：传播时延使两个站点可能在尚未听到对方时同时发送；最坏碰撞反馈时间约为 $2\tau$，因此产生争用期与最小帧长约束。最后区分 512 bit time 的争用期与 96 bit time 的帧间间隔，并说明现代全双工交换式以太网不再使用 CSMA/CD。

## 局域网、以太网与 MAC 帧

**局域网（Local Area Network，LAN）**是在有限地理范围内互连多台设备的网络。传统共享式局域网中，多个站点连接同一通信介质，必须协调发送时机；媒体访问控制（Medium Access Control，MAC）规定设备怎样竞争介质、怎样识别帧的发送者和接收者。局域网可以采用总线、星型或环型等拓扑，但物理布线形态不等于逻辑上的介质共享方式：主机以星型网线接入 Hub，逻辑上仍可能共享一个碰撞域；接入二层交换机则由交换机按 MAC 地址选择性转发。

![[assets/01_局域网定义与广播.jpg]]

![[assets/02_局域网拓扑.jpg]]

课件介绍了随机竞争式、受控接入式和信道划分式等媒体访问思路。以太网（Ethernet）成为主流有线局域网技术后，DIX Ethernet V2 与 IEEE 802.3 在基本帧布局和接入机制上保持较高兼容性。IEEE 802 体系曾在数据链路层区分逻辑链路控制（LLC）与介质访问控制（MAC）；但现代常见 Ethernet II 帧通常直接使用 Type/EtherType 字段标识上层协议，不必额外假设每个帧都携带独立 LLC 首部。

![[assets/03_介质访问控制.jpg]]

![[assets/04_以太网技术演进.jpg]]

**网络适配器（NIC，网卡）**连接主机与链路，包含 MAC 相关功能及物理层收发功能。网卡常具有厂商预置的 MAC 地址，但现代系统也可以配置本地管理地址，因此 MAC 地址不一定不可修改。以太网帧中的目的 MAC 地址用于当前链路的交付选择，源 MAC 地址标识当前发送接口。跨越路由器时，IP 数据报通常会被重新封装为下一条链路上的新帧，二层源、目的 MAC 地址随下一跳变化。

![[assets/05_DIX与IEEE802分层.jpg]]

![[assets/06_网络适配器组成.jpg]]

不带 VLAN 标签的常见 Ethernet II MAC 帧结构为：

$$
\boxed{\underbrace{6\text{ B}}_{\text{目的 MAC}}+\underbrace{6\text{ B}}_{\text{源 MAC}}+\underbrace{2\text{ B}}_{\text{Type}}+\underbrace{46\sim1500\text{ B}}_{\text{数据/填充}}+\underbrace{4\text{ B}}_{\text{FCS}}}
$$

Type 字段标识上层协议，例如 IPv4 对应 `0x0800`。IEEE 802.3 的对应字段可表示数据长度；通常不大于 1500 的值按长度解释，大于或等于 `0x0600` 的值按 EtherType 解释，中间区间保留。**FCS（Frame Check Sequence，帧检验序列）**是帧尾的检错字段，Ethernet 通常使用 CRC-32 计算。CRC 是检错算法，FCS 是保存校验结果的帧字段；接收端发现 FCS 错误通常丢弃该帧，但 FCS 本身不会要求发送端重传。

![[assets/07_以太网帧格式.jpg]]

> [!important] 帧长的统计口径
> 常见 Ethernet MAC 帧长度为 **64～1518 B**，不含物理层前导码和 SFD。前导码 7 B、SFD 1 B 用于接收同步和帧起始识别，不计入通常所说的 MAC 帧长度。插入 4 B 的 802.1Q 标签后，常见最大帧长度相应增加到 1522 B。最小帧不足 46 B 的数据字段需要填充；填充字节属于帧长度，但不等于上层有效数据。

## CSMA/CD：共享介质上的碰撞检测

**碰撞域（collision domain）**是多个站点的发送信号可能在同一共享介质上相遇并发生碰撞的范围。经典共享总线或 Hub 网络中，多个站点共享同一碰撞域。CSMA/CD（Carrier Sense Multiple Access with Collision Detection，载波监听多点接入/碰撞检测）包含三个动作：发送前监听介质是否空闲（CS），多个站点共享同一介质（MA），发送过程中继续检测是否发生碰撞（CD）。可以概括为“先听后发、边发边听、碰撞即停、随机退避”。

![[assets/08_共享总线中的碰撞.jpg]]

![[assets/09_CSMA_CD过程.jpg]]

碰撞并非一定来自两个站点在同一时刻开始发送。设 A 与 D 分处共享介质两端，单向最大传播时延为 $\tau$。A 在 $t=0$ 检测到空闲并开始发送，但 A 的信号尚未传播到 D 时，D 也可能检测到空闲并开始发送。两段信号相遇后发生碰撞，碰撞状态再传播回 A。最坏情况下，A 需要在开始发送后约 $2\tau$ 才能获知碰撞。因此发送端必须在帧发送期间持续检测至少覆盖这一最坏反馈时间，才能保证在帧发送完毕前发现碰撞。

![[assets/10_CSMA_CD三个关键机制.jpg]]

![[assets/11_碰撞时序图.jpg]]

![[assets/12_争用期与2tau.jpg]]

经典 10 Mb/s 以太网将**争用期/时隙时间（slot time）**规定为 512 bit time：

$$
T_{\mathrm{slot}}=\frac{512\text{ bit}}{10\times10^6\text{ bit/s}}=51.2\,\mu\text{s}.
$$

在理想化模型中，若把整个争用期都视为往返传播时延，则单向传播时延约为 25.6 μs。假设信号传播速度为 $2\times10^8$ m/s，理论传播路径长度约为 5120 m。但实际以太网还需为网卡、中继器、信号畸变和检测留出裕量，实际共享网络直径远小于这一理想上界，不能把 5120 m 当作实际布线规范。

![[assets/13_争用期与距离估算.jpg]]

如果帧发送时间 $T_f=L/R$ 小于最坏碰撞反馈时间 $2\tau$，发送端可能在帧已经发完后才发现碰撞。因而经典 CSMA/CD 要求

$$
T_f\ge 2\tau\qquad\Longleftrightarrow\qquad L_{\min}\ge 2\tau R.
$$

10 Mb/s 经典以太网的 512 bit time 对应 512 bit，也就是 64 B 的最小 MAC 帧。固定字段包括目的地址 6 B、源地址 6 B、Type/Length 2 B 和 FCS 4 B，共 18 B，因此最小数据/填充字段为 46 B：

$$
6+6+2+46+4=64\text{ B}.
$$

![[assets/14_最小帧长逻辑.jpg]]

![[assets/15_以太网帧长度组成.jpg]]

检测到碰撞后，发送端停止当前帧，并发送 jam sequence，使共享介质上的其他站点也能确认发生了碰撞；随后执行**截断二进制指数退避（truncated binary exponential backoff）**。第 $n$ 次碰撞后，令

$$
k=\min(n,10),\qquad r\in\{0,1,\ldots,2^k-1\},\qquad T_{\mathrm{backoff}}=rT_{\mathrm{slot}}.
$$

发送端从该范围内随机选择整数 $r$，等待相应数量的时隙后重新竞争。碰撞次数越多，随机等待范围越大，以降低多个站点再次同步碰撞的概率；退避指数最多增长到 10。经典 Ethernet 在连续 16 次碰撞仍无法发送成功时通常报告失败并放弃该帧。

![[assets/16_截断二进制指数退避.jpg]]

## 帧间间隔、ARQ 边界与现代以太网

以太网还有一个容易与争用期混淆的时间参数：**帧间间隔（Inter-Frame Gap，IFG）为 96 bit time**。bit time 是以当前速率发送 1 bit 所需的时间：

$$
T_{\mathrm{bit}}=\frac{1}{R},\qquad T_{\mathrm{IFG}}=96T_{\mathrm{bit}}=\frac{96}{R}.
$$

在 10 Mb/s 下，$T_{\mathrm{bit}}=0.1\,\mu\text{s}$，所以 IFG 为 $9.6\,\mu\text{s}$。它是从上一帧 FCS 发送结束到下一帧前导码开始之间必须保留的时间，不是在两个帧之间插入 96 个数据比特。

![[assets/17_信道利用率.jpg]]

<caption>96 bit time 与 512 bit time 的区别</caption>

|参数|数值（经典 10 Mb/s Ethernet）|作用|
|---|---:|---|
|争用期/Slot Time|512 bit time = 51.2 μs|覆盖最坏碰撞反馈时间，并与最小帧长约束相关|
|最小 MAC 帧|512 bit = 64 B|保证发送端在帧结束前能够检测碰撞|
|帧间间隔 IFG|96 bit time = 9.6 μs|在连续帧之间保留规定空闲时间|

> [!important] 96 bit time 不是 512 bit time 的一部分
> 512 bit time 与 CSMA/CD 的碰撞检测窗口、最小帧长有关；96 bit time 是每次正常帧发送结束后都要遵守的帧间间隔。两者不是同一个参数，也不能由一个推导另一个。第十二节的 SIFS、DIFS 同样是帧间等待时间，但它们还承担无线信道访问优先级的作用，不能直接与 Ethernet 的 96 bit time 等同。

传统 Ethernet MAC 不像第九节介绍的 ARQ 那样，对普通单播帧逐帧返回 ACK 并通过 ACK 超时重传。CSMA/CD 的重传触发条件是**发送端检测到碰撞**；若帧没有发生碰撞但传输中出现比特错误，接收端通过 FCS 发现错误后丢弃帧，发送端通常不会在 Ethernet MAC 层获知并重传。若上层使用 TCP，端到端可靠性可由 TCP 的序号、ACK 和重传机制提供；UDP 本身不提供同等的可靠重传保障。

这也说明几个机制的职责不同：CSMA/CD 处理共享介质竞争与碰撞，CRC/FCS 检测帧差错，ARQ 利用确认和重传恢复丢失或损坏的数据。并非所有链路层协议都必须实现 ARQ。

> [!note] 适用范围
> CSMA/CD 主要对应经典共享介质、半双工 Ethernet。现代交换机到主机通常使用独立全双工链路，双方可以同时发送和接收，不存在共享总线上的碰撞竞争，因此不再运行 CSMA/CD。Wi-Fi 的无线介质特性不同，使用 CSMA/CA、ACK 和可选 RTS/CTS，见 [[12_无线局域网与CSMA_CA|第十二节课]]。

> [!summary] 本节结论
> 以太网 MAC 帧提供本地寻址与差错检测；共享半双工网络通过 CSMA/CD 监听和协调介质。非零传播时延导致约 $2\tau$ 的最坏碰撞反馈时间，进而约束 512 bit time 争用期和 64 B 最小帧；96 bit time 则是独立的帧间间隔。交换式全双工网络保留 MAC 帧与地址机制，但不再依赖 CSMA/CD。
