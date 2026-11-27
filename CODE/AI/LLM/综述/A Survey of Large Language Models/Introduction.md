# SLM

早期语言模型的核心任务很朴素：**根据前面的词，预测后面的词**。也就是建模一个词序列的概率，例如：

```text
P(w_t | w_1, w_2, ..., w_{t-1})
```

但完整历史太长，直接建模很困难，所以统计语言模型通常采用 **Markov assumption**，也就是只看最近几个词，而不是看全部历史。于是出现了 **n-gram language model**。

例如 bigram 只看前一个词：

```text
P(w_t | w_{t-1})
```

trigram 只看前两个词：

```text
P(w_t | w_{t-2}, w_{t-1})
```

这种方法本质上是**数频率**。比如：

```text
P(learning | deep) = count(deep learning) / count(deep)
```

这就是 **Statistical Language Model, SLM** 的基本思想。

但是 n-gram 有一个严重问题：**词组合数量爆炸**。词表如果有几万个词，那么三元组、四元组的可能组合极多，训练语料里不可能覆盖所有合理表达。很多词组只是没出现过，并不代表不合理。如果直接按频率估计，它们的概率会变成 0。这就是文章里说的 **curse of dimensionality**，在语言模型里具体表现为 **data sparsity**，也就是数据稀疏。

为了解决这个问题，统计语言模型需要 **smoothing**。平滑的直觉是：不能因为一个词组没在训练集中出现，就给它 0 概率。常见方法包括 **back-off** 和 **Good-Turing estimation**。

**back-off** 的意思是：如果长上下文没有统计数据，就退回更短的上下文。例如 trigram 没见过，就退回 bigram；bigram 也不可靠，就退回 unigram。

**Good-Turing estimation** 的直觉是：根据出现过 1 次、2 次、3 次的事件数量，估计那些没出现过的事件应该分到多少概率质量。它也是为了解决“没见过不等于不可能”的问题。

到这里为止，语言模型主要还是统计方法：**词是离散符号，模型靠频率表预测下一个词**。

# NLM

后来出现了 **Neural Language Model, NLM**。它的变化不是简单换一个分类器，而是把词从离散符号变成了连续向量。

在传统 n-gram 里，`cat`、`dog`、`apple` 都只是词表里的编号。模型不知道 `cat` 和 `dog` 比 `cat` 和 `apple` 更相似。神经语言模型引入了 **distributed representation**，也就是分布式表示。它把每个词表示成一个多维连续向量：

```text
cat = [0.12, -0.35, 0.81, ...]
dog = [0.10, -0.31, 0.76, ...]
apple = [-0.44, 0.20, -0.18, ...]
```

之所以叫 distributed，是因为一个词的意义不是由某一个维度单独表示，而是分散在整个向量的多个维度中。相似词可以在向量空间中靠得更近。

这就是文献 [1] Bengio 2003 的关键贡献：**用神经网络做语言模型，并在这个过程中学习词的 distributed representation**。

它的流程可以记成：

```text
上下文词
→ 查词向量
→ 拼接或组合成上下文特征
→ 输入神经网络
→ 预测下一个词
```

例如：

```text
the cat is on the ___
```

模型会取前面的几个词，把它们变成词向量：

```text
C(cat), C(is), C(on), C(the)
```

再把这些向量拼接或聚合起来，形成 **aggregated context features**。这里的 aggregated context features 不是什么复杂结构，可以理解成：**把上下文词向量组合成一个上下文表示**。

然后神经网络根据这个上下文表示输出下一个词的概率分布。这就是文章里说的 **word prediction function**，即：

```text
context → P(next word)
```

文献 [1] 的重点不是做具体 NLP 任务，而是证明：**语言模型训练不仅可以预测下一个词，还可以学出有意义的词向量**。

这一步很关键，因为它开始让语言模型具备了 **representation learning** 的意义。

---

接着，文章转到文献 [2] Collobert 2011。这里的逻辑是：既然神经语言模型可以自动学习词向量和文本特征，那么这种思想能不能用到具体 NLP 任务中？

这就引出了 **downstream tasks**，也就是下游任务。

早期 NLP 里的下游任务通常不是“生成一段话”，而是分类、标注、结构分析。例如：

```text
POS tagging：词性标注
NER：命名实体识别
chunking：短语块识别
semantic role labeling：语义角色标注
```

这些任务和语言模型的区别在于：语言模型主要预测下一个词，而下游任务要输出具体标签或结构。

例如 NER：

```text
Apple released iPhone in California.
```

输出：

```text
Apple      ORG
iPhone     PRODUCT
California LOCATION
```

这不是续写句子，而是给词打标签。

在传统 NLP 中，这类任务通常依赖 **feature engineering**，也就是人工特征工程。人要手工设计大量特征，比如：

```text
当前词是不是大写开头？
当前词是不是在地名词典中？
前一个词是不是 in？
后缀是不是 -ing？
当前词是不是数字？
```

然后把这些人工特征喂给 SVM、CRF、HMM、MaxEnt 等传统模型。传统模型也会学习参数，但它们主要是在人工特征上学习分类边界或标签转移规律。也就是说，传统方法是：

```text
文本
→ 人工特征
→ 传统模型
→ 任务标签
```

文献 [2] 的贡献是把这个流程改成：

```text
文本
→ 词向量
→ 神经网络自动提取上下文特征
→ 输出任务标签
```

所以它提出的是一种 **unified, end-to-end neural network approach**。

**unified** 的意思是：不同 NLP 任务不再各自依赖一套复杂的人工特征工程，而是尽量用同一种神经网络框架处理。

**end-to-end** 的意思是：从输入文本到输出标签，中间的表示不由人手工设计，而是由模型通过训练自动学习。词向量、上下文特征提取层、输出层可以一起根据任务 loss 更新。

文献 [2] 记成：

```text
embedding / lookup table
→ window 或 convolution 组合上下文
→ hidden layer 提取特征
→ 输出 POS / NER / chunking / SRL 等任务标签
```

这里要注意：神经网络没有替代人工 label。下游任务的 label 仍然通常来自人工标注。神经网络替代的是 **人工特征工程**。也就是说：

```text
label 告诉模型正确答案是什么；
神经网络自己学习应该从文本里提取什么特征。
```

这也是文献 [1] 和 [2] 的区别：

```text
[1]：在语言模型任务中学习词向量。
[2]：把词向量和神经表示学习用于具体 NLP 下游任务。
```

---

然后文章提到 word2vec [19][20]。这一部分的重点是：**语言模型进一步被工具化，成为高效学习词向量的方法**。

文献 [1] 是完整的神经语言模型：它的任务是预测下一个词，词向量是在这个过程中学出来的。word2vec 则更直接：它不追求建立复杂完整的语言模型，而是用一个非常浅的神经网络，高效学习词向量。

所以 word2vec 和 [1] 的关系可以这样理解：

```text
[1]：做神经语言模型，顺便学词向量。
word2vec：主要目标就是学词向量，预测任务只是训练手段。
```

word2vec 的两个基本结构是 **CBOW** 和 **Skip-gram**。

**CBOW** 是用上下文预测中心词：

```text
context → center word
```

例如：

```text
I like deep ___ very much
```

输入周围词：

```text
I, like, deep, very, much
```

预测中心词：

```text
learning
```

**Skip-gram** 则反过来，用中心词预测上下文：

```text
center word → context
```

例如输入：

```text
learning
```

预测周围词：

```text
deep, very, like, much
```

word2vec 训练结束后，真正有价值的是中间学出来的词向量，而不是预测器本身。

文献 [20] 又进一步改进 word2vec，提出了几个重要技巧。

**negative sampling** 是负采样。原本预测一个词时，如果要对整个词表做 softmax，计算量很大。负采样的思路是：不和整个词表比较，只抽几个错误词作为反例。

例如正样本是：

```text
learning → deep
```

负样本可以是：

```text
learning → banana
learning → car
learning → table
```

模型要学会让真实共现的词更接近，让随机噪声词更远。

**subsampling** 是高频词降采样。像 `the`、`of`、`is` 这种词出现太多，但语义区分度不强。训练中保留太多这类词会拖慢训练，并引入噪声。所以 word2vec 会随机丢弃一部分高频低信息词。

**phrase vectors** 是短语向量。很多表达不能拆开理解，例如：

```text
New York
machine learning
United States
```

word2vec 会把这类常见短语合并成一个 token：

```text
New_York
machine_learning
United_States
```

然后像普通词一样给它们学习向量。

这一步说明，语言模型训练已经不只是为了预测词序列，而是为了得到可迁移的文本表示。

文章最后说：
These studies have initiated the use of language models for representation learning
(beyond word sequence modeling).

**word sequence modeling** 指的是传统语言模型的目标：建模词序列概率，预测下一个词。

**beyond word sequence modeling** 的意思是：语言模型的价值不再只停留在“预测下一个词”，而是扩展到了“学习文本表示”。这些表示可以迁移到 POS、NER、chunking、SRL、情感分类、检索、翻译等任务中。

整段脉络可以压缩成一条线：

```text
n-gram / SLM：
语言模型靠统计频率预测下一个词，但有数据稀疏问题。

Bengio 2003 / NLM：
用神经网络预测下一个词，同时学习词的分布式表示。

Collobert 2011：
把这种神经表示学习思想用于具体 NLP 下游任务，减少人工特征工程。

word2vec：
用浅层神经网络高效学习词向量，使语言模型训练成为表示学习工具。

最终转变：
语言模型不只是 word sequence modeling，而开始成为 representation learning 的核心方法。
```

# PLM

在 word2vec 之后，语言模型的作用已经从单纯的 **word sequence modeling** 扩展到 **representation learning**。但是 word2vec 学到的是 **fixed word representation**，也就是一个词对应一个固定向量。

例如：

```text
bank → 一个固定向量
```

无论出现在：

```text
bank account
river bank
```

word2vec 中 `bank` 的向量都是同一个。  
这说明 word2vec 虽然利用上下文来训练词向量，但训练结束后，每个词仍然只有一个静态表示。

PLM，**Pre-trained Language Model**，进一步解决了这个问题。PLM 的核心变化是：

```text
从 fixed word representation
转向 context-aware word representation
```

也就是：同一个词在不同语境中可以得到不同表示。

例如：

```text
I deposited money in the bank.
I sat by the river bank.
```

在 PLM 中，`bank` 的底层 token embedding 仍然是查表得到的固定向量，但它经过后续的 biLSTM 或 Transformer 编码后，会融合当前句子的上下文信息，因此最终 hidden state 不同：

```text
embedding(bank) 是固定的
h_bank = f(bank + 当前上下文)
```

所以，PLM 中所谓的 **context-aware word representation**，不是指最底层 embedding table 本身变成上下文相关，而是指：

```text
token embedding
→ 上下文编码网络
→ contextual hidden state
```

最终得到的 hidden state 是上下文相关的。

---

## ELMo

ELMo 是 PLM 的早期代表工作。它使用 **bidirectional LSTM, biLSTM** 来得到上下文相关词表示。

普通 LSTM 按顺序处理句子，例如从左到右：

```text
w1 → w2 → w3 → w4
```

每个位置的表示依赖前面位置。

ELMo 使用双向 LSTM：

```text
正向 LSTM：从左到右读取句子
反向 LSTM：从右到左读取句子
```

然后把两个方向的信息结合起来：

```text
h_i = [forward_h_i ; backward_h_i]
```

这样，每个词的表示既包含左侧上下文，也包含右侧上下文。

例如：

```text
The bank raised interest rates.
The river bank was quiet.
```

在两句话中，`bank` 的初始 embedding 一样，但经过 biLSTM 后得到的上下文表示不同。  
这就是 ELMo 相比 word2vec 的主要进步。

可以记成：

```text
word2vec：一个词一个固定向量。
ELMo：一个词在不同句子中有不同上下文表示。
```

---

## Transformer 与 BERT

ELMo 使用 biLSTM，但 LSTM 有一个问题：序列计算依赖前一步结果，不容易并行。

例如：

```text
h1 = f(w1)
h2 = f(w2, h1)
h3 = f(w3, h2)
```

`h3` 必须等 `h2` 算完，`h2` 又必须等 `h1` 算完。  
这种顺序依赖限制了大规模训练效率。

Transformer 使用 **self-attention**，可以一次性处理整个序列中的 token。  
它通过矩阵运算计算 token 之间的关系：

```text
Q = XW_Q
K = XW_K
V = XW_V

Attention = softmax(QK^T / sqrt(d))V
```

这里的 `QK^T` 可以一次性得到所有 token 之间的注意力分数。  
所以文章说 Transformer 是 **highly parallelizable architecture**，意思是：

```text
Transformer 可以在训练时并行计算序列中多个位置的表示，
不像 LSTM 必须按时间步顺序计算。
```

BERT 基于 Transformer encoder，并通过特殊预训练任务学习双向上下文表示。

BERT 的核心预训练任务是 **Masked Language Modeling, MLM**：

```text
The cat is on the [MASK].
```

模型需要根据左右上下文预测：

```text
[MASK] = mat
```

BERT 的 self-attention 是双向的，因此 `[MASK]` 可以同时看左边和右边上下文。

所以 BERT 可以记成：

```text
encoder-only Transformer
+ bidirectional self-attention
+ masked language modeling
```

它适合做理解类任务，例如：

```text
文本分类
NER
句子匹配
阅读理解
检索表示
```

---

## Encoder-only、Decoder-only、Encoder-decoder

Transformer 原始结构包括 encoder 和 decoder。  
两者底层都由 attention block 堆叠而成，但主要区别在于：

```text
1. self-attention 能看哪些 token
2. 有没有 cross-attention
3. 任务形式是理解还是生成
```

### Encoder-only

Encoder 的 self-attention 通常是双向的。  
第 `i` 个 token 可以看整个输入序列：

```text
h_i = f(x_1, x_2, ..., x_n)
```

代表模型：

```text
BERT
RoBERTa
```

适合任务：

```text
分类
标注
句子匹配
阅读理解
```

可以记成：

```text
Encoder：双向看，偏理解。
```

### Decoder-only

Decoder-only 模型使用 **causal mask**，也就是第 `i` 个 token 只能看自己和左侧 token，不能看未来 token：

```text
h_i = f(x_1, x_2, ..., x_i)
```

代表模型：

```text
GPT
GPT-2
GPT-3
```

训练目标通常是 **next-token prediction**：

```text
The cat is on the
→ mat
```

可以记成：

```text
Decoder：向左看，偏生成。
```

需要注意：decoder-only 不是“只有输出层”。GPT 的 decoder 本身就是深层 Transformer 主干网络，内部也有 masked self-attention、FFN、LayerNorm、residual connection。  
因此 GPT 也能产生上下文相关表示，只是这种上下文相关是单向的，只依赖左侧上下文。

### Encoder-decoder

Encoder-decoder 同时包含两部分：

```text
Encoder：双向理解输入
Decoder：自回归生成输出
```

decoder 生成时除了看已生成 token，还通过 **cross-attention** 看 encoder 输出。

代表模型：

```text
BART
T5
```

适合任务：

```text
翻译
摘要
改写
问答生成
去噪重建
```

可以记成：

```text
Encoder-decoder：先理解输入，再生成输出。
```

---

## Pre-training + Fine-tuning

PLM 阶段形成了典型的 **pre-training and fine-tuning paradigm**。

流程是：

```text
大规模无标注文本预训练
→ 得到通用语言模型 backbone
→ 针对具体下游任务加任务头
→ 用任务标注数据 fine-tune
```

例如 BERT 做情感分类：

```text
输入句子
→ BERT encoder
→ [CLS] 表示
→ 分类头
→ positive / negative
```

BERT 做 NER：

```text
输入句子
→ BERT encoder
→ 每个 token 的表示
→ token-level classifier
→ 实体标签
```

所以 fine-tuning 的含义是：

```text
保留预训练主干模型
根据具体任务增加或替换输出层
再用任务数据继续训练模型参数
```

PLM 阶段通常仍然需要针对不同任务 fine-tune。  
这和后来的 LLM prompt / in-context learning 不同。

---

## PLM 后续工作：架构与预训练策略

BERT 之后，大量 PLM 工作主要沿两个方向发展：

```text
1. 改模型架构
2. 改预训练策略
```

### 不同架构

#### BART [24]

BART 是 encoder-decoder 架构，使用 **denoising pre-training**。

训练方式是：

```text
原始文本
→ 破坏文本
→ 模型恢复原始文本
```

例如：

```text
原句：The cat is sitting on the mat.
破坏后：The cat [MASK] on mat.
目标：The cat is sitting on the mat.
```

BART 可以理解为：

```text
BERT 式双向 encoder
+ GPT 式自回归 decoder
```

适合：

```text
摘要
翻译
文本生成
文本改写
```

#### Switch Transformer [25]

Switch Transformer 属于 **Mixture-of-Experts, MoE** 架构。

普通 Transformer 中，每个 token 都经过同一套 FFN 参数。  
Switch Transformer 中，有多个 expert，每个 token 只路由到其中一个 expert：

```text
token A → expert 3
token B → expert 7
```

这样总参数量可以很大，但每次计算只激活一部分参数。

可以记成：

```text
Switch Transformer：用稀疏专家结构扩大模型参数规模，同时控制计算成本。
```

#### GPT-2 [26]

GPT-2 是 decoder-only Transformer，使用 next-token prediction 训练。

```text
输入：The cat is on the
目标：mat
```

GPT-2 说明 decoder-only 自回归语言模型在大规模无监督文本训练下具有较强生成能力。  
但与 GPT-3 相比，GPT-2 的 few-shot in-context learning 能力仍然有限。

---

### 改进预训练策略

#### RoBERTa [27]

RoBERTa 不是提出全新架构，而是优化 BERT 的预训练方式。

主要改进包括：

```text
更多训练数据
更长训练时间
更大 batch
动态 masking
去掉 NSP 任务
```

BERT 原始预训练有：

```text
MLM：Masked Language Modeling
NSP：Next Sentence Prediction
```

RoBERTa 认为 NSP 帮助有限，因此去掉 NSP，并更充分地训练 MLM。

可以记成：

```text
RoBERTa = 更充分、更稳健地训练 BERT。
```

#### T0 / Multitask Prompted Training [28]

T0 方向把大量任务改写成 prompt 形式，然后做多任务训练。

例如情感分类可以写成：

```text
Review: This movie is wonderful.
Question: Is the sentiment positive or negative?
Answer: positive
```

通过多任务 prompt 训练，模型可以更好地泛化到没有见过的新任务。

可以记成：

```text
T0：多任务 prompt 训练，增强 zero-shot generalization。
```

#### 架构与预训练目标比较 [29]

这类工作系统比较：

```text
不同 architecture
不同 pre-training objective
```

对 zero-shot generalization 的影响。

它关注的问题是：

```text
什么结构、什么预训练目标，更有利于模型迁移到未见过的任务？
```

---

# LLM

LLM 阶段是在 PLM 基础上继续扩大规模形成的。

文章这一段的核心逻辑是：

```text
研究者发现 scaling PLM 能提升模型能力
→ 于是训练更大的 PLM
→ 大模型表现出小模型没有的新能力
→ 这些大规模 PLM 被称为 LLM
```

---

## Scaling Law

**Scaling law** 指经验规律：

```text
模型参数量、训练数据量、计算量增加时，
语言模型 loss 通常下降，
下游任务能力通常提升。
```

scale 主要包括：

```text
model size：模型参数量
data size：训练数据量
compute：训练计算量
```

例如文章提到：

```text
BERT：330M
GPT-2：1.5B
GPT-3：175B
PaLM：540B
```

这些模型规模不断增大，通常会带来更强的语言建模能力和任务表现。

可以记成：

```text
Scaling law：模型越大、数据越多、算力越多，通常越强。
```

但这不是严格数学定理，而是大规模实验中观察到的经验规律。

---

## Emergent Ability

**Emergent ability**，涌现能力，指：

```text
小模型中不明显或不存在，
但模型规模达到一定程度后突然表现出来的能力。
```

它强调的不是平滑提升，而是类似“跨过临界点后出现新能力”。

典型例子是 GPT-3 的 **in-context learning**。

GPT-2 很难可靠完成 few-shot 任务，但 GPT-3 可以在 prompt 中看到几个示例后，不更新参数，直接完成新样本。

例如：

```text
Translate English to Chinese:

apple -> 苹果
book -> 书
computer ->
```

模型根据上下文示例推断任务模式，然后输出：

```text
电脑
```

这里没有 fine-tuning，也没有梯度更新。  
任务信息完全来自 prompt 中的上下文。

可以记成：

```text
In-context learning：
在 prompt 中给任务说明或少量示例，
模型不更新参数，直接完成任务。
```

Scaling law 和 emergent ability 的区别：

```text
Scaling law：规模变大，整体能力通常变强。
Emergent ability：某些能力在小模型中没有，到大规模后才显现。
```

---

## PLM 到 LLM 的范式变化

PLM 阶段通常是：

```text
预训练模型
→ 针对每个任务 fine-tune
→ 得到任务专用模型
```

LLM 阶段开始出现：

```text
大模型
→ 通过 prompt / few-shot examples 完成多种任务
→ 不一定需要每个任务 fine-tune
```

所以 LLM 不只是“大一点的 PLM”，而是表现出了新的使用方式：

```text
从 pre-training + fine-tuning
转向 prompting / in-context learning
```

当然，LLM 仍然可以 fine-tune，但它已经具备更强的通用任务求解能力。

可以记成：

```text
LLM = 大规模 PLM 经 scaling 后形成的新阶段，
具有更强的通用任务求解能力和部分涌现能力。
```

---

# LLM 对 AI 研究与应用的影响

文章接着讨论 LLM 对整个 AI 社区的影响。  
重点不是继续介绍模型结构，而是说明 LLM 已经开始影响 NLP、IR、CV、多模态、办公软件、工具调用和 AGI 讨论。

---

## AGI 讨论

ChatGPT 和 GPT-4 的出现让研究社区重新讨论 **Artificial General Intelligence, AGI** 的可能性。

OpenAI 的 **Planning for AGI and beyond** 讨论的是：

```text
AGI 的发展路线
部署策略
社会影响
安全与治理问题
```

它说明大模型已经被放进 AGI 路线和 AI 安全框架中讨论。

另一篇 **Sparks of Artificial General Intelligence** 通过多领域任务测试 GPT-4，并提出 GPT-4 可能表现出早期 AGI 特征。

需要注意：

```text
这类说法是论证性观点，不等于 GPT-4 已经实现 AGI。
```

更稳妥的理解是：

```text
LLM 让研究者重新认真讨论通向 AGI 的技术路线，
但当前模型距离稳定、可靠、完整的 AGI 仍有明显差距。
```

---

## NLP：通用语言任务求解器

在 NLP 中，LLM 可以在一定程度上作为 **general-purpose language task solver**。

过去 NLP 通常是：

```text
一个任务
→ 一个数据集
→ 一个模型或一次 fine-tuning
```

LLM 出现后，很多任务可以写成 prompt：

```text
请翻译这句话
请总结这段文字
请判断情感
请抽取实体
请回答问题
```

模型直接生成答案。

所以 NLP 范式发生变化：

```text
从 task-specific modeling
转向 LLM-based prompting / instruction following
```

LLM 不只是提供文本特征，而是直接承担任务求解器角色。

---

## IR：信息检索方式变化

IR 是 **Information Retrieval，信息检索**。

传统搜索引擎的流程是：

```text
用户输入关键词
→ 检索网页
→ 排序
→ 返回链接列表
```

LLM chatbot 带来的新方式是：

```text
用户自然语言提问
→ 系统检索或整合信息
→ 生成直接答案
```

New Bing 是搜索引擎和 LLM 结合的早期代表。

这说明信息获取方式从：

```text
找链接，自己读
```

转向：

```text
对话式提问，模型组织答案
```

但 LLM 并不天然替代搜索引擎。  
因为 LLM 有知识过期、幻觉和引用不可靠的问题，所以真实系统通常仍然需要检索模块。

可以记成：

```text
LLM 改变 IR 的交互方式：
从 keyword search 转向 conversational information seeking。
```

---

## CV 与多模态模型

在 CV 领域，ChatGPT 的成功推动了 **vision-language model** 和多模态大模型发展。

核心目标是：

```text
模型不只处理文本，
还可以处理图像、视频、音频等模态，
并进行多模态对话、问答和推理。
```

---

## KOSMOS-1 [42]

KOSMOS-1 强调：

```text
Language is not all you need.
```

也就是通用智能不能只依赖语言，还需要感知信息。

它尝试把语言和图像等多模态信息对齐，使模型能够完成图文理解、视觉问答、图像描述等任务。

可以记成：

```text
KOSMOS-1：把感知模态接入语言模型，推动多模态大模型。
```

---

## AIGC Survey [43]

这是一篇综述，讨论 AIGC 的发展，包括：

```text
文本生成
图像生成
多模态生成
从 GAN 到 ChatGPT 的生成式 AI 演化
```

它在文章中的作用是说明：LLM 的影响不止 NLP，还推动了整个生成式 AI 生态。

---

## PaLM-E [44]

PaLM-E 是 **Embodied Multimodal Language Model**。

它把：

```text
文本
图像
机器人状态
环境感知信息
```

接入大语言模型，使模型可以用于：

```text
视觉问答
图像描述
机器人规划
具身推理
```

这说明 LLM 正在从纯文本模型扩展到真实环境中的感知与行动。

可以记成：

```text
PaLM-E：多模态 + 具身智能，把 LLM 接入机器人和环境状态。
```

---

## MiniGPT-4 / LLaVA 类视觉语言助手 [45]

这类模型的代表思路是：

```text
视觉编码器
→ 投影层 / adapter
→ LLM
```

图像先经过 vision encoder 得到视觉特征，再通过 projection layer 映射到 LLM 的 hidden dimension，作为 visual tokens 输入语言模型。

它不是把图像直接转成文字后再输入，而是：

```text
image
→ visual features
→ projected visual tokens
→ LLM
```

然后 LLM 在图像和文本共同条件下生成答案。

可以记成：

```text
视觉语言助手：把图像特征对齐到 LLM 表示空间，使 LLM 能看图对话。
```

---

## GPT-4 [46]

GPT-4 支持图像和文本输入，并输出文本。  
这说明 LLM 从纯文本输入扩展到多模态输入。

GPT-4 Technical Report 中强调：

```text
模型仍然基于 next-token prediction 训练
后训练对齐提升事实性和符合人类期望的行为
```

这里需要区分两个概念：

### Next-token prediction

多模态模型中，输出端仍然可以是预测文本 token：

```text
给定图像 + 文本提示 + 已生成前文
→ 预测下一个文本 token
```

例如：

```text
输入：一张狗的图片 + Describe this image.
目标：A dog is running on the grass.
```

训练时 loss 计算在文本 token 上，但图像作为条件输入参与计算。  
如果视觉表示无效，模型就无法正确预测 “dog”“grass”“running” 等 token。  
因此图像模块可以通过文本生成 loss 被训练或对齐。

### 图像如何输入 LLM

典型流程是：

```text
图像
→ vision encoder
→ visual features
→ projection layer / adapter / Q-Former
→ visual tokens
→ 与文本 token embeddings 拼接
→ 输入 LLM
→ 预测文本 token
```

更准确地说：

```text
图像不是变成具体文字 token，
而是变成一组连续向量 visual tokens。
```

这些 visual tokens 被投影到 LLM 的 hidden space，和文本 token embedding 一起参与 attention。

---

## Post-training Alignment

**后训练对齐** 指：

```text
模型先通过大规模预训练学会语言、知识和推理模式；
再通过额外训练，让模型更符合人类意图、安全规范和对话需求。
```

预训练阶段主要是：

```text
next-token prediction
```

但原始预训练模型不一定会：

```text
听指令
按格式回答
拒绝危险请求
减少幻觉
承认不确定
保持对话风格
```

因此需要后训练对齐。

常见方法包括：

```text
SFT：supervised fine-tuning，有监督指令微调
RLHF：reinforcement learning from human feedback，人类反馈强化学习
DPO / preference optimization：偏好优化
Safety tuning：安全与拒答训练
```

可以记成：

```text
预训练：学能力。
后训练对齐：调行为。
```

---

## 应用生态：Copilot 与 Tools

LLM 的影响不只在研究中，也进入真实应用生态。

Microsoft 365 Copilot 展示了：

```text
LLM + 办公软件 + 用户数据 + 工作流
```

的方向。

ChatGPT plugins / tools / function calling 展示了：

```text
LLM + 外部工具
```

的方向。

LLM 可以调用搜索、代码执行、数据库、文件系统、第三方 API 等工具，从而弥补纯语言模型的不足。

可以记成：

```text
LLM 正在从“会生成文本的模型”
变成“能接入工具和工作流的智能系统接口”。
```

---

# 通用大模型与具身智能

LLM 后续发展趋势不是简单停留在纯文本模型，而是向更通用的基础模型扩展。

可以分成几层：

```text
语言大模型：
文本输入，文本输出。

多模态大模型：
文本 + 图像 + 音频 + 视频等输入。

工具增强模型 / Agent：
模型可以调用工具、检索信息、执行多步任务。

具身智能：
模型接入真实环境感知，并输出动作。
```

具身智能与 LLM 的关系是：

```text
具身智能 = 通用大模型进入物理世界后的重要方向。
```

它要求模型不仅能处理语言，还要具备：

```text
感知环境
理解任务
规划步骤
执行动作
接收环境反馈
继续决策
```

所以具身智能中常见方向是 **Vision-Language-Action, VLA**：

```text
视觉 / 语言 / 状态输入
→ 模型推理
→ 输出机器人动作
```

因此，当前趋势可以概括为：

```text
文本 LLM
→ 多模态大模型
→ 工具增强 Agent
→ 具身智能 / 世界模型 / VLA
```

但需要注意：

```text
通用大模型的发展不等于 AGI 已经实现。
```

更准确的判断是：

```text
LLM 正在成为通用 AI 系统的核心底座，
但真正可靠的通用智能仍需要多模态感知、长期记忆、规划、工具使用、环境交互、世界模型和安全对齐。
```

---

# Introduction 总脉络

整段 Introduction 的发展线可以压缩成：

```text
SLM：
统计词频，预测下一个词。
问题是 n-gram 组合爆炸，数据稀疏，需要 smoothing。

NLM：
用神经网络预测下一个词，同时学习 distributed word representations。
语言模型开始具备 representation learning 的意义。

Collobert 2011：
把词向量和神经表示学习用于具体 NLP 下游任务，减少人工特征工程。

word2vec：
用浅层网络高效学习静态词向量，使语言模型进一步成为表示学习工具。

PLM：
从静态词向量转向上下文相关表示。
先在大规模无标注语料上预训练，再针对下游任务 fine-tune。
代表模型包括 ELMo、BERT、GPT-2、BART、RoBERTa 等。

LLM：
通过 scaling 扩大模型、数据和计算，模型表现出更强能力和 emergent abilities。
GPT-3 的 in-context learning 是典型例子。
LLM 使用方式从 fine-tuning 进一步转向 prompting 和通用任务求解。

LLM 之后：
LLM 影响 NLP、IR、CV、多模态、办公应用、工具调用和 AGI 讨论。
发展趋势从纯文本 LLM 扩展到多模态大模型、Agent、具身智能和通用大模型生态。
```

最短总线：

```text
统计预测词
→ 神经网络学词向量
→ 词向量用于下游任务
→ 预训练上下文表示
→ 大规模模型涌现能力
→ 多模态、工具、具身、通用 AI 系统
```