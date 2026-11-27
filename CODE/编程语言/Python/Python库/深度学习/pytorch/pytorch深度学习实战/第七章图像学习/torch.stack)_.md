`torch.stack()` 是 PyTorch 中用于将多个张量沿**新维度**堆叠的核心函数，与 `torch.cat()` 不同，它会增加张量的总维度数。以下是其核心特性和用法详解：

------

### **1. 功能与参数**

- **功能**：将多个**形状相同**的张量沿指定维度堆叠，生成一个更高维度的张量。例如，将两个 2D 张量堆叠为 3D 张量[1,3](https://tencent.yuanbao/@ref)。

- 

  参数：

  - `tensors`：张量序列（列表或元组），所有张量形状必须完全一致。
  - `dim`：新维度的插入位置（默认 `dim=0`），取值范围为 `[-(d+1), d]`（`d` 为输入张量的维度）[4,7](https://tencent.yuanbao/@ref)。
  - `out`（可选）：指定输出张量的存储位置[2](https://tencent.yuanbao/@ref)。

------

### **2. 与 `torch.cat()` 的区别**

| **对比项**   | `torch.stack()`                        | `torch.cat()`                      |
| ------------ | -------------------------------------- | ---------------------------------- |
| **维度变化** | 新增一个维度（总维度数+1）             | 在现有维度上拼接（总维度数不变）   |
| **输入要求** | 所有张量形状必须完全相同               | 仅需在拼接维度外的其他维度形状一致 |
| **典型用途** | 构建批次数据、多通道组合、时间序列堆叠 | 合并同维度数据（如拼接多个特征图） |

**示例**：

- `stack`：将两个 `(3, 4)` 张量沿 `dim=0` 堆叠为 `(2, 3, 4)`[4](https://tencent.yuanbao/@ref)。
- `cat`：将两个 `(3, 4)` 张量沿 `dim=0` 拼接为 `(6, 4)`[3](https://tencent.yuanbao/@ref)。

------

### **3. 实际应用场景**

1. **批量数据处理**
    将多个单样本张量合并为批次数据，例如将 `N` 个 `(C, H, W)` 图像堆叠为 `(N, C, H, W)` 的批次[5,6](https://tencent.yuanbao/@ref)。

   ```
   batch = torch.stack([img1, img2, img3], dim=0)  # 形状 [3, 3, 224, 224]
   ```

2. **多通道数据组合**
    合并单通道图像为多通道（如 RGB 图像）：

   ```
   rgb_image = torch.stack([r, g, b], dim=0)  # 形状 [3, H, W][5](@ref)。
   ```

3. **时间序列构建**
    将多个时间步的数据堆叠为序列张量：

   ```
   time_series = torch.stack([step1, step2], dim=0)  # 形状 [T, B, C][5](@ref)。
   ```

4. **模型集成**
    合并多个模型的预测结果（如投票或平均）：

   ```
   ensemble = torch.stack([pred1, pred2], dim=0)[5](@ref)。
   ```

------

### **4. 注意事项**

- **形状一致性**：输入张量形状必须完全相同，否则会报错[3,7](https://tencent.yuanbao/@ref)。
- **维度边界**：`dim` 必须在 `[-(d+1), d]` 范围内，例如 2D 张量的 `dim` 有效值为 `-3` 到 `2`[4](https://tencent.yuanbao/@ref)。
- **性能优化**：`stack` 会复制数据，大张量堆叠时需注意内存占用[5](https://tencent.yuanbao/@ref)。

------

### **5. 示例代码**

```
import torch

# 示例1：堆叠1D张量
a = torch.tensor([1, 2, 3])
b = torch.tensor([4, 5, 6])
stacked_dim0 = torch.stack([a, b], dim=0)  # 形状 [2, 3]
stacked_dim1 = torch.stack([a, b], dim=1)  # 形状 [3, 2][1,6](@ref)。

# 示例2：堆叠2D张量
x = torch.tensor([[1, 2], [3, 4]])
y = torch.tensor([[5, 6], [7, 8]])
stacked_3d = torch.stack([x, y], dim=0)  # 形状 [2, 2, 2][4](@ref)。
```

------

通过 `torch.stack()`，PyTorch 提供了灵活的张量重组方式，特别适用于需要新增维度的数据操作场景。合理使用可显著简化深度学习中的数据预处理流程[3,5](https://tencent.yuanbao/@ref)。