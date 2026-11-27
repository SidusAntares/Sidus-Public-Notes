多层感知机（Multilayer Perceptron, MLP）是一种经典的前馈人工神经网络模型，广泛应用于分类、回归等机器学习任务。以下从结构、原理、训练方法及应用等方面对其进行系统介绍：

------

### 一、基本结构

MLP由输入层、至少一个隐藏层和输出层组成，层间通过全连接方式传递信息：

1. **输入层**
   - 节点数量与输入数据的特征维度一致（如28×28图像展平后为784个节点）。
   - 仅负责数据传递，不进行任何计算[4,7](https://tencent.yuanbao/@ref)。
2. **隐藏层**
   - 可包含一层或多层，每层神经元数量需根据任务复杂度调整（常见如128、256等）。
   - 通过非线性激活函数（如ReLU、Sigmoid）实现特征变换，提取高阶模式[2,6](https://tencent.yuanbao/@ref)。
3. **输出层**
   - 节点数量由任务决定：二分类任务通常为1个节点（Sigmoid激活），多分类任务为类别数（Softmax激活），回归任务为1个节点（无激活或线性激活）[4,8](https://tencent.yuanbao/@ref)。

------

### 二、核心原理

1. **前向传播**
    数据从输入层逐层传递至输出层，每层计算包括：
   - 加权求和：$z_j = \sum w_{ij}x_i + b_j$
   - 非线性激活：$h_j = f(z_j)$，其中`f`为激活函数[6,9](https://tencent.yuanbao/@ref)。
   
   ![image-20251006204604843](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\机器学习\模型\image-20251006204604843.png)
2. **反向传播**
    通过梯度下降优化权重：
   - 计算损失函数（如交叉熵、均方误差）的梯度。
   - 从输出层反向传播误差，利用链式法则更新权重和偏置[4,9](https://tencent.yuanbao/@ref)。
3. **激活函数**
   - **ReLU**：缓解梯度消失，计算高效，但存在神经元“死亡”问题。
   - **Sigmoid/Tanh**：输出有界，适合概率输出，但易导致梯度消失。
   - **Softmax**：多分类任务中输出概率分布[6,8](https://tencent.yuanbao/@ref)。

------

### 三、训练与优化

1. **损失函数**
   - 分类任务：交叉熵损失。
   - 回归任务：均方误差（MSE）或平均绝对误差（MAE）[6,9](https://tencent.yuanbao/@ref)。
2. **优化策略**
   - **优化器**：Adam、SGD等自适应学习率算法。
   - **正则化**：Dropout（随机丢弃神经元）、L2正则化防止过拟合。
   - **批归一化（BatchNorm）**：加速训练并提升稳定性[6,7](https://tencent.yuanbao/@ref)。
3. **超参数调优**
   - 隐藏层数与神经元数量：通常1-3层，神经元数从输入层逐层递减。
   - 学习率：通过学习率调度器动态调整[6,8](https://tencent.yuanbao/@ref)。

------

### 四、应用场景

1. 计算机视觉
   - 手写数字识别（MNIST）、简单图像分类[3,8](https://tencent.yuanbao/@ref)。
2. 自然语言处理
   - 文本分类、情感分析（需结合词嵌入）[2,5](https://tencent.yuanbao/@ref)。
3. 金融与医疗
   - 股票预测、疾病诊断（结构化数据处理）[4,8](https://tencent.yuanbao/@ref)。
4. 推荐系统
   - 用户行为建模与个性化推荐[5,6](https://tencent.yuanbao/@ref)。

------

### 五、优缺点分析

1. **优势**
   - 强大的非线性建模能力，可逼近任意复杂函数。
   - 端到端学习，减少人工特征工程需求[2,5](https://tencent.yuanbao/@ref)。
2. **局限性**
   - 计算成本高，参数量随层数指数增长。
   - 对高维稀疏数据（如文本、图像）效率较低，常需结合CNN/RNN[5,6](https://tencent.yuanbao/@ref)。

------

### 六、代码示例（Keras实现）

```py
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(128, activation='relu', input_shape=(784,)),  # 隐藏层
    Dense(64, activation='relu'),
    Dense(10, activation='softmax')  # 输出层
])
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
```

此代码构建了一个包含两个隐藏层的MLP，用于MNIST手写数字分类[1,6](https://tencent.yuanbao/@ref)。

------

### 七、前沿发展

近年来，MLP的变体如**MLP-Mixer**（纯MLP视觉模型）和**gMLP**（门控MLP）在特定任务中表现优异，挑战了CNN/Transformer的 dominance[6,8](https://tencent.yuanbao/@ref)。