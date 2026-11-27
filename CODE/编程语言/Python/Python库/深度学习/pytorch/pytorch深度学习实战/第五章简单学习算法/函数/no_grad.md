`torch.no_grad()` 是 PyTorch 提供的一个**上下文管理器**（Context Manager），用于临时禁用自动梯度计算（Autograd），从而优化内存使用和计算效率，特别适用于不需要反向传播的场景（如模型评估、推理或参数手动操作）。以下是其核心要点：

------

### 1. **核心功能**

- **禁用梯度计算**：在 `torch.no_grad()` 作用域内，所有张量操作的 `requires_grad` 属性会被强制设为 `False`，不会构建计算图或存储中间梯度[1,2,3](https://tencent.yuanbao/@ref)。
- **节省资源**：避免梯度计算可减少显存占用（尤其对大模型或批量数据），并提升前向传播速度（实验显示速度可提升20%-30%）[2,5](https://tencent.yuanbao/@ref)。

------

### 2. **使用场景**

- 模型评估/推理：在验证集或测试集上计算预测结果时，无需梯度反向传播。

  ```
  model.eval()
  with torch.no_grad():
      outputs = model(inputs)
  ```

- 参数初始化或修改：直接操作模型权重（如填充、随机初始化）时避免梯度干扰

  ```
  with torch.no_grad():
      model.weight.fill_(0.1)
  ```

- **数据预处理**：对输入数据进行非可导变换（如归一化、量化）时禁用梯度跟踪[2](https://tencent.yuanbao/@ref)。

------

### 3. **与 `model.eval()` 的区别**

- **`torch.no_grad()`**：仅控制梯度计算，不影响模型层的行为（如Dropout、BatchNorm）[1,3](https://tencent.yuanbao/@ref)。
- **`model.eval()`**：切换模型到评估模式（关闭Dropout、固定BatchNorm统计量），但不禁用梯度。两者常结合使用[1,5](https://tencent.yuanbao/@ref)。

------

### 4. **底层原理**

- PyTorch 的 Autograd 系统通过计算图跟踪张量操作链。`torch.no_grad()` 临时关闭该机制，使新生成的张量不记录操作历史，即使输入张量 `requires_grad=True`[2,4](https://tencent.yuanbao/@ref)。

------

### 5. **扩展用法**

- 装饰器模式：用 @torch.no_grad() 修饰函数，使整个函数内禁用梯度1,2。

  ```
  @torch.no_grad()
  def predict(model, inputs):
      return model(inputs)
  ```

- **嵌套作用域**：内层 `no_grad()` 仍保持梯度禁用状态，退出作用域后自动恢复[3,5](https://tencent.yuanbao/@ref)。

------

### 6. **注意事项**

- **原地操作（In-place）**：在 `no_grad()` 中修改叶子张量（如模型参数）可能破坏梯度链，需谨慎[2](https://tencent.yuanbao/@ref)。
- **性能对比**：与 `torch.set_grad_enabled(False)` 或 `detach()` 相比，`no_grad()` 更适合局部代码块[2,5](https://tencent.yuanbao/@ref)。

------

通过合理使用 `torch.no_grad()`，可以在保证功能正确性的同时显著提升模型推理和评估的效率，尤其在资源受限的环境中效果更明显[1,5](https://tencent.yuanbao/@ref)。