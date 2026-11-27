`numpy()` 是 **PyTorch 张量（`torch.Tensor`）** 的一个方法，用于将张量转换为 **NumPy 数组（`numpy.ndarray`）**。它是 PyTorch 与 NumPy 互操作的关键接口之一。

---

## 📌 基本语法

```python
ndarray = tensor.numpy()
```

- **输入**：一个 `torch.Tensor` 对象。
- **输出**：一个 `numpy.ndarray`，与原张量共享底层数据（在满足条件时）。

---

## ✅ 使用前提（必须满足）

1. **张量必须位于 CPU 上**  
    → 如果在 GPU（CUDA）上，需先调用 `.cpu()`
    
2. **张量不能需要梯度（`requires_grad=False`）**  
    → 如果 `requires_grad=True`，需先调用 `.detach()`
    

> 🔸 否则会抛出 `RuntimeError`！

---

## ✅ 正确使用示例

### 1. 普通 CPU 张量（最简单）

```python
import torch
import numpy as np

t = torch.tensor([1, 2, 3])
arr = t.numpy()
print(arr)          # [1 2 3]
print(type(arr))    # <class 'numpy.ndarray'>
```

### 2. GPU 张量 → 先移到 CPU

```python
t_gpu = torch.tensor([1, 2, 3]).cuda()  # 或 .to('cuda')
arr = t_gpu.cpu().numpy()
```

### 3. 带梯度的张量（如模型输出）→ 先 detach

```python
t_grad = torch.tensor([1.0, 2.0], requires_grad=True)
arr = t_grad.detach().numpy()
```

### 4. 通用安全写法（推荐！适用于所有情况）

```python
arr = tensor.detach().cpu().numpy()
```

> 这一行可以处理：
> 
> - GPU / CPU
> - 有/无梯度
> - 训练/推理阶段

---

## ⚠️ 重要特性：内存共享（仅限非梯度、CPU 张量）

当张量满足 `.is_leaf and not tensor.requires_grad` 且在 CPU 上时，`.numpy()` 返回的数组**与张量共享内存**：

```python
t = torch.tensor([1, 2, 3])
n = t.numpy()

n[0] = 999
print(t)  # tensor([999,   2,   3]) ← 被修改了！
```

### 如何避免共享内存？

- 使用 `.clone()`：
    
    ```python
    n = t.clone().numpy()
    ```
    
- 或用 `np.array()` 包裹：
    
    ```python
    n = np.array(t)  # 总是复制
    ```
    

---

## ❌ 常见错误

### 错误 1：GPU 张量直接调用 `.numpy()`

```python
t = torch.tensor([1, 2]).cuda()
t.numpy()  # ❌ RuntimeError: Can't call numpy() on CUDA tensor
```

### 错误 2：带梯度的张量直接调用 `.numpy()`

```python
t = torch.tensor([1.0], requires_grad=True)
t.numpy()  # ❌ RuntimeError: Can't call numpy() on Tensor that requires grad
```

### 错误 3：拼写错误 `.to_numpy()`

```python
t.to_numpy()  # ❌ AttributeError: 'Tensor' object has no attribute 'to_numpy'
```

✅ 正确方法是 `.numpy()`

---

## 🔄 反向操作：NumPy → PyTorch

```python
arr = np.array([1, 2, 3])
t = torch.from_numpy(arr)  # 共享内存（注意！）
# 或
t = torch.tensor(arr)      # 总是复制
```

> 注意：`torch.from_numpy()` 也共享内存，修改会影响彼此！

---

## 📝 总结

|操作|方法|
|---|---|
|Tensor → NumPy|`tensor.detach().cpu().numpy()`|
|NumPy → Tensor|`torch.from_numpy(arr)` 或 `torch.tensor(arr)`|
|安全复制（不共享）|`np.array(tensor)` 或 `tensor.clone().numpy()`|

> 💡 **最佳实践**：在保存、可视化或传给非 PyTorch 库（如 scikit-learn、OpenCV）前，统一用：

```python
data_np = your_tensor.detach().cpu().numpy()
```

这样可避免 99% 的运行时错误。

如有具体场景（如 DataLoader 输出、模型预测结果等），欢迎提供代码，我可以给出针对性建议！