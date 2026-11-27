`parameters()` 是 PyTorch 中 `torch.nn.Module` 类的核心方法，用于获取神经网络模型中所有可训练参数的迭代器。以下是其核心特性和使用方法的详细总结：

------

### **1. 功能与作用**

- **参数范围**：返回模型中所有注册为 `nn.Parameter` 的可训练参数（如权重矩阵、偏置项），这些参数默认需要梯度计算（`requires_grad=True`）[1,5](https://tencent.yuanbao/@ref)。
- **递归遍历**：自动递归遍历模型的所有子模块（如嵌套的 `nn.Sequential` 或自定义层），确保不遗漏任何层级的参数[1,3](https://tencent.yuanbao/@ref)。
- **优化器对接**：主要用于将参数传递给优化器（如 `optim.SGD` 或 `optim.Adam`），以便在训练过程中更新参数[3,5](https://tencent.yuanbao/@ref)。

------

### **2. 基本用法示例**

#### **(1) 获取并打印参数**

```
import torch.nn as nn

model = nn.Linear(10, 5)  # 定义一个线性层
for param in model.parameters():
    print(param.shape)  # 输出权重 (5, 10) 和偏置 (5) 的形状
```

#### **(2) 统计参数量**

```
total_params = sum(p.numel() for p in model.parameters())
print(f"总参数量: {total_params}")  # 示例输出: 55 (10 * 5 + 5)[1,5](@ref)
```

#### **(3) 与优化器配合**

```
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)  # 将参数传递给优化器[3,4](@ref)
```

------

### **3. 进阶功能**

- 过滤可训练参数：通过 requires_grad筛选需更新的参数，例如冻结预训练层：

  ```
  trainable_params = [p for p in model.parameters() if p.requires_grad][1,4](@ref)
  ```

- 参数分组：为不同层设置不同学习率（如微调模型）：

  ```
  optimizer = optim.SGD([
      {'params': model.features.parameters(), 'lr': 1e-4},
      {'params': model.classifier.parameters(), 'lr': 1e-3}
  ])[4,8](@ref)
  ```

------

### **4. 底层实现**

- **与 `_parameters` 的关系**：`parameters()` 返回的迭代器实际基于 `nn.Module` 内部的 `OrderedDict` 类型变量 `_parameters`，后者存储了所有参数的名称和 `Parameter` 对象[2,5](https://tencent.yuanbao/@ref)。
- **状态保存**：通过 `state_dict()` 方法可获取参数的持久化字典，用于模型保存与加载[2,4](https://tencent.yuanbao/@ref)。

------

### **5. 注意事项**

- **非参数张量**：普通张量需通过 `nn.Parameter` 包装才会被 `parameters()` 包含[3](https://tencent.yuanbao/@ref)。
- **设备一致性**：若模型分布在多个设备（如GPU），需确保参数在同一设备上操作[4](https://tencent.yuanbao/@ref)。
- **性能优化**：结合 `num_workers` 和 `pin_memory` 可加速数据加载与参数更新[1,3](https://tencent.yuanbao/@ref)。

------

### **总结**

`parameters()` 是 PyTorch 模型训练的核心工具，通过统一的接口管理参数，支持灵活的参数访问、统计与优化配置。其递归遍历和模块化设计使其适用于复杂模型结构，是深度学习工作流中不可或缺的组成部分[1,3,5](https://tencent.yuanbao/@ref)。