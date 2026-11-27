## 一、功能概述

`expand`是PyTorch中Tensor的一个成员方法（或通过`torch.Tensor.expand`调用），用于**在不实际复制数据的情况下，将原始张量“逻辑上”扩展为更大的形状**。它通过**广播机制**重复原始数据，生成一个**视图（view）**（而非新内存拷贝），因此内存效率高，适用于需要扩展维度但不想占用额外显存的场景（如广播计算）。

---

## 二、核心特点

1. **不复制数据**：扩展后的张量与原张量共享底层存储（修改扩展后的张量会影响原张量，反之亦然）。
    
2. **仅支持非扩展维度为1**：原始张量中需要扩展的维度大小必须为1，非1的维度必须与目标形状对应维度完全一致。
    
3. **返回视图**：返回的张量是原始张量的视图（类似`view`/`reshape`），无实际数据拷贝。
    

---

## 三、语法

```
tensor.expand(*sizes) → Tensor
```

- **参数**：`*sizes`是目标形状的元组（或可迭代对象），需满足广播规则。
    
- **返回值**：扩展后的新张量（视图）。
    

---

## 四、使用规则与示例

### 规则1：原始张量的维度必须与目标形状兼容

- 目标形状的每个维度必须等于原始张量对应维度的大小，**或者原始张量对应维度大小为1**。
    
- 若原始张量的维度比目标形状少，需要在左侧补1（可通过`unsqueeze`或直接在`expand`中指定更长的形状）。
    

### 示例1：基础用法（1维扩展）

```
import torch

# 原始张量：shape (3,)，值为 [1, 2, 3]
x = torch.tensor([1, 2, 3])
print("原始张量:", x, "shape:", x.shape)  # shape: torch.Size([3])

# 扩展为 (3, 4)：第1维（原dim=0，大小为3）不能扩展（因为目标dim=0=3≠1），但实际需求是扩展第2维！
# 正确用法：先将x变为 (3, 1)，再扩展第2维到4
x_2d = x.unsqueeze(1)  # shape (3, 1)
expanded_x = x_2d.expand(3, 4)  # 第2维从1→4（合法）
print("扩展后:", expanded_x, "shape:", expanded_x.shape)
# 输出：
# tensor([[1, 1, 1, 1],
#         [2, 2, 2, 2],
#         [3, 3, 3, 3]])  shape: torch.Size([3, 4])
```

### 示例2：直接扩展多维张量

```
# 原始张量：shape (1, 2)，值为 [[10, 20]]
y = torch.tensor([[10, 20]])
print("原始张量:", y, "shape:", y.shape)  # shape: torch.Size([1, 2])

# 扩展为 (3, 2)：第0维从1→3（合法），第1维2→2（不变）
expanded_y = y.expand(3, 2)
print("扩展后:", expanded_y, "shape:", expanded_y.shape)
# 输出：
# tensor([[10, 20],
#         [10, 20],
#         [10, 20]])  shape: torch.Size([3, 2])
```

### 示例3：错误用法（维度大小不为1却尝试扩展）

```
z = torch.tensor([[1, 2], [3, 4]])  # shape (2, 2)
# 尝试扩展为 (3, 2)：第0维原大小为2（≠1且≠目标3），会报错！
# expand(3, 2) → 错误：RuntimeError: The expanded size of the tensor (3) 
# must match the existing size (2) at non-singleton dimension 0.
# 正确做法：若需扩展第0维，需原始张量第0维为1（例如 z.unsqueeze(0) 得到 shape (1, 2) 后再扩展）
```

---

## 五、常见应用场景

1. **广播计算**：与`broadcast_to`类似，但`expand`更灵活（可直接指定目标形状）。
    
    ```
    # 矩阵乘法中的扩展：将向量扩展为矩阵以匹配维度
    a = torch.randn(3, 1)  # shape (3, 1)
    b = torch.randn(1, 4)  # shape (1, 4)
    a_expanded = a.expand(3, 4)  # shape (3, 4)
    b_expanded = b.expand(3, 4)  # shape (3, 4)
    result = a_expanded + b_expanded  # 广播相加
    ```
    
2. **增加批次维度**：将单样本张量扩展为多批次（如从1个样本扩展到N个相同样本）。
    
    ```
    single_sample = torch.tensor([0.5])  # shape (1,)
    batch_samples = single_sample.expand(5,)  # shape (5,)，值为 [0.5, 0.5, ..., 0.5]
    ```
    
3. **与`unsqueeze`配合**：先调整维度再扩展。
    
    ```
    v = torch.tensor([1, 2, 3])  # shape (3,)
    v_2d = v.unsqueeze(0)        # shape (1, 3)
    v_expanded = v_2d.expand(4, 3)  # shape (4, 3)，每行都是 [1, 2, 3]
    ```
    

---

## 六、注意事项

1. **维度顺序**：`expand`的参数是目标形状的整体，需从左到右对应原始张量的维度。若原始张量维度不足，需在左侧补1（例如原始shape (2,) 扩展为 (3, 2) 需先变为 (1, 2)）。
    
2. **性能优势**：因不复制数据，适合大规模张量的轻量级扩展（如生成全1/全0的模拟数据时替代`repeat`）。
    
3. **与`repeat`的区别**：
    
    - `expand`：视图，不复制数据，仅当维度为1时可扩展。
        
    - `repeat`：实际复制数据，可任意重复各维度（无需维度为1），但内存开销大。
        
    
    ```
    # 对比 expand 和 repeat
    x = torch.tensor([1, 2])
    x_expand = x.unsqueeze(0).expand(3, 2)  # 视图，shape (3, 2)
    x_repeat = x.repeat(3, 1)               # 实际复制，shape (3, 2)
    ```
    

---

## 七、总结

- **何时用`expand`**：需要高效扩展张量维度（尤其是广播场景），且目标形状的扩展维度在原始张量中大小为1时。
    
- **关键点**：检查原始张量的维度是否满足“非1维度必须与目标一致，1的维度可扩展”的规则，必要时先用`unsqueeze`调整维度。
    

通过合理使用`expand`，可以避免不必要的内存拷贝，提升代码效率！ 🚀