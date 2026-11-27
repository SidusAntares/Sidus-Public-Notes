# PyTorch `torch.Tensor.permute()` 使用笔记

## 1. 基本概念

`permute()` 是 PyTorch 中用于**重新排列张量（Tensor）维度顺序**的方法。它不会改变张量中元素的值，仅改变其在内存中的逻辑布局（视图），因此是一个高效的操作（返回的是原张量的一个 view，不复制数据）。

---

## 2. 函数签名

```python
tensor.permute(*dims)
```

- **参数**：`*dims` —— 一个或多个整数，表示目标维度的新顺序。
- **返回值**：一个新的 Tensor 视图，其维度按照指定顺序重排。

> ⚠️ 注意：必须提供所有维度的索引，且不能重复或遗漏。

---

## 3. 使用示例

### 示例 1：二维张量转置

```python
import torch

x = torch.tensor([[1, 2, 3],
                  [4, 5, 6]])  # shape: (2, 3)

y = x.permute(1, 0)  # 等价于 x.t()
print(y.shape)       # torch.Size([3, 2])
print(y)
# tensor([[1, 4],
#         [2, 5],
#         [3, 6]])
```

### 示例 2：四维张量（如图像批量数据）调整通道位置

常见场景：将 `(batch, height, width, channel)` 格式转换为 PyTorch 默认的 `(batch, channel, height, width)`。

```python
# 假设从 NumPy 或其他框架读入的数据是 NHWC 格式
img_nhwc = torch.randn(4, 32, 32, 3)  # (N, H, W, C)

# 转换为 NCHW
img_nchw = img_nhwc.permute(0, 3, 1, 2)  # (N, C, H, W)
print(img_nchw.shape)  # torch.Size([4, 3, 32, 32])
```

### 示例 3：高维张量任意重排

```python
x = torch.randn(2, 3, 4, 5)  # shape: (2, 3, 4, 5)
y = x.permute(3, 0, 2, 1)    # 新顺序: dim3 → dim0, dim0 → dim1, ...
print(y.shape)               # torch.Size([5, 2, 4, 3])
```

---

## 4. 与 `.transpose()` 的区别

|方法|功能|参数|是否可链式|
|---|---|---|---|
|`permute()`|一次性重排**所有维度**|所有维度的新顺序|✅|
|`transpose()`|交换**两个指定维度**|两个维度索引|可多次调用|

```python
# 等价操作（对4D张量）
x = torch.randn(2, 3, 4, 5)

# 使用 permute
y1 = x.permute(0, 3, 2, 1)

# 使用多次 transpose
y2 = x.transpose(1, 3)  # 先交换 dim1 和 dim3
# 此时 shape: (2, 5, 4, 3)
# 已经等价于 permute(0,3,2,1)，因为只交换了1和3
# 若需更复杂重排，可能需要多次 transpose
```

> 💡 一般建议：**复杂维度重排优先使用 `permute()`，简单交换两个维度可用 `transpose()`。**

---

## 5. 注意事项

1. **必须指定所有维度**  
    错误示例：
    
    ```python
    x = torch.randn(2, 3, 4)
    x.permute(2, 0)  # ❌ 报错！缺少一个维度
    ```
    
2. **索引从 0 开始，不能越界或重复**
    
    ```python
    x.permute(0, 1, 1)  # ❌ 重复维度
    x.permute(0, 1, 4)  # ❌ 超出范围（只有3个维度）
    ```
    
3. **返回的是 view，不是副本**  
    修改 permute 后的张量会影响原张量（如果内存连续）：
    
    ```python
    x = torch.randn(2, 3)
    y = x.permute(1, 0)
    y[0, 0] = 999
    print(x[0, 0])  # 999（被修改了）
    ```
    
    如需独立副本，使用 `.contiguous().clone()` 或直接 `.clone()`。
    
4. **与 `.view()` / `.reshape()` 不同**
    
    - `permute()`：只改维度顺序，不改变元素总数和相对位置逻辑。
    - `view()` / `reshape()`：改变形状（可能合并/拆分维度），要求元素总数一致。

---

## 6. 常见应用场景

- 图像处理中 NHWC ↔ NCHW 转换
- RNN/LSTM 输入格式调整（如 `(seq_len, batch, features)` ↔ `(batch, seq_len, features)`）
- 多头注意力机制中维度重排（如将 `(batch, seq, d_model)` 拆分为 `(batch, seq, heads, head_dim)` 后重排）
- 与 `einsum`、`matmul` 等操作配合，确保维度对齐

---

## 7. 小技巧

- 使用 `-1`？❌ **`permute()` 不支持 `-1`**（不像 `view()`），必须显式写出所有维度索引。
- 快速获取维度数：`x.dim()` 或 `len(x.shape)`
- 动态 permute（例如根据条件）：
    
    ```python
    order = [0, 3, 1, 2] if is_nhwc else [0, 1, 2, 3]
    x = x.permute(*order)
    ```
    

---

✅ **总结**：`permute()` 是 PyTorch 中高效、安全地重排张量维度的核心工具，掌握它对构建灵活的深度学习模型至关重要。