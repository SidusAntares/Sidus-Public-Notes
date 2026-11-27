在深度学习和张量计算中，**`tensor.sum()`**​ 是一个非常常用的函数，它用于对张量（Tensor）中的元素进行**求和操作**。这个函数在诸如 **PyTorch**、**TensorFlow**​ 等张量库中都有提供，语义基本相同。下面我们主要以 **PyTorch**​ 为例来详细讲解 `tensor.sum()`函数的用法，同时也简单对比 TensorFlow 的情况。

---

## 一、PyTorch 中的 `tensor.sum()`

### 🔹 基本语法

```
torch.Tensor.sum(dim=None, keepdim=False, dtype=None)
```

### 🔹 功能

返回输入张量中**所有元素的总和**，或者**沿着某个维度（dim）的所有元素之和**。

---

### 🔸 1. 对整个张量所有元素求和（默认行为）

如果不指定 `dim`参数，`sum()`会对张量中的**所有元素进行求和，返回一个标量（0维张量）**。

#### ✅ 示例：

```
import torch

x = torch.tensor([[1, 2], [3, 4]])

# 对所有元素求和
total_sum = x.sum()
print(total_sum)        # tensor(10)
print(total_sum.dtype)  # torch.int64（根据输入类型而定）
```

**解释：**​

1 + 2 + 3 + 4 = 10，返回一个标量张量（即 0 维张量）。

---

### 🔸 2. 沿着某个维度求和（dim 参数）

你可以通过指定 `dim`参数，来**沿着张量的某一个维度进行求和**，结果会**减少该维度**（除非你设置 `keepdim=True`）。

#### 🧠 维度说明（重要！）：

- 张量的维度从 0 开始编号。
    
- 例如，形状为 `(2, 3)`的张量，dim=0 表示沿着第 0 维（行方向，跨行），dim=1 表示沿着第 1 维（列方向，跨列）。
    

#### ✅ 示例 1：沿着 dim=0（行方向，跨行求和）

```
x = torch.tensor([[1, 2, 3],
                  [4, 5, 6]])

sum_dim0 = x.sum(dim=0)  # 沿第0维（行）求和 → 每列求和
print(sum_dim0)
# 输出: tensor([5, 7, 9])
# 解释：1+4=5, 2+5=7, 3+6=9
```

#### ✅ 示例 2：沿着 dim=1（列方向，跨列求和）

```
sum_dim1 = x.sum(dim=1)  # 沿第1维（列）求和 → 每行求和
print(sum_dim1)
# 输出: tensor([ 6, 15])
# 解释：1+2+3=6，4+5+6=15
```

---

### 🔸 3. 保持维度（keepdim=True）

默认情况下，沿着某个维度求和后，**该维度会被“压缩”掉（维度减1）**。

如果你希望**保留该维度（长度为1）**，可以使用 `keepdim=True`。

#### ✅ 示例：

```
sum_keepdim = x.sum(dim=1, keepdim=True)
print(sum_keepdim)
# 输出: tensor([[ 6],
#               [15]])
# 原来形状 (2, 3)，沿着 dim=1 求和后变成 (2, 1)
```

这在某些需要**广播（broadcasting）**​ 或者保持张量形状一致的操作中非常有用。

---

### 🔸 4. 指定输出的数据类型（dtype）

你可以通过 `dtype`参数指定求和结果的数据类型，例如使用 `torch.float32`或 `torch.float64`，尤其在处理大数或需要更高精度时有用。

#### ✅ 示例：

```
x = torch.tensor([1, 2, 3], dtype=torch.int32)
s = x.sum(dtype=torch.float64)  # 使用 float64 类型输出
print(s)  # tensor(6., dtype=torch.float64)
```

---

## 二、TensorFlow 中的类似操作

在 **TensorFlow**​ 中，类似的求和函数是：

```
tf.reduce_sum(input_tensor, axis=None, keepdims=False)
```

- `input_tensor`: 输入张量
    
- `axis`: 指定求和的维度（相当于 PyTorch 的 dim）
    
- `keepdims`: 是否保持维度（相当于 PyTorch 的 keepdim）
    

用法逻辑和 PyTorch 的 `tensor.sum()`几乎一致，只是函数名和参数名略有不同。

---

## 三、总结：`tensor.sum()`的常见用法一览

|场景|用法|说明|
|---|---|---|
|**对所有元素求和**​|`x.sum()`|返回一个标量，所有元素相加的结果|
|**沿某一维度求和**​|`x.sum(dim=n)`|沿维度 n 求和，该维度会被压缩（除非 keepdim=True）|
|**沿维度求和并保留维度**​|`x.sum(dim=n, keepdim=True)`|沿维度 n 求和，但结果中该维度保留为 1|
|**指定输出数据类型**​|`x.sum(dtype=torch.float32)`|控制求和结果的数据精度|

---

## 四、举个综合例子（PyTorch）

```
import torch

x = torch.tensor([[[1, 2], [3, 4]],
                  [[5, 6], [7, 8]]])  # shape: (2, 2, 2)

print("原始张量:\n", x)

# 所有元素求和
print("所有元素总和:", x.sum())  # 1+2+3+4+5+6+7+8 = 36

# 沿 dim=0 求和（第一个维度，2个矩阵之间对应位置相加再求和）
sum_dim0 = x.sum(dim=0)
print("dim=0 求和结果 (shape:", sum_dim0.shape, "):\n", sum_dim0)

# 沿 dim=1 求和（每组中的行方向）
sum_dim1 = x.sum(dim=1)
print("dim=1 求和结果 (shape:", sum_dim1.shape, "):\n", sum_dim1)

# 沿 dim=2 求和（每组中的列方向，即每个小向量求和）
sum_dim2 = x.sum(dim=2)
print("dim=2 求和结果 (shape:", sum_dim2.shape, "):\n", sum_dim2)
```

---

## ✅ 小贴士

- `tensor.sum()`返回的是一个 **新的张量**（可能是标量，也可能是降维后的张量）。
    
- 如果你只是想计算张量的数值总和（比如做 loss 计算），通常直接用 `x.sum()`即可。
    
- 在神经网络训练中，经常对损失张量调用 `.sum()`或 `.mean()`来汇总 batch 的损失。
    

---

## ✅ 总结一句话：

> **`tensor.sum()`用于对张量中的元素求和，可以是对全部元素，也可以是沿着某个维度求和，常用于张量降维、损失计算、统计等场景。**
