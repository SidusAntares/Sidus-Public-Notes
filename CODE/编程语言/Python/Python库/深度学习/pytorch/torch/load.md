`torch.load()` 是 PyTorch 中用于**从磁盘加载保存的模型、张量或其他 Python 对象**的核心函数。它通常与 `torch.save()` 配合使用，用于模型的保存与恢复（如训练中断后继续训练、模型部署、迁移学习等）。

---

## 一、基本语法

```python
torch.load(f, map_location=None, pickle_module=pickle, **pickle_load_args)
```

### 参数说明：

|参数|说明|
|---|---|
|`f`|文件路径（字符串）或类文件对象（如 `io.BytesIO`）。通常是 `.pt`、`.pth` 或 `.pkl` 文件。|
|`map_location`|指定加载时将数据映射到哪个设备（CPU/GPU）。**非常重要！**  <br>• 字符串：如 `'cpu'`、`'cuda:0'`  <br>• 设备对象：如 `torch.device('cpu')`  <br>• 函数：自定义映射逻辑  <br>• `None`（默认）：按保存时的设备加载（可能出错）|
|`pickle_module`|用于反序列化的模块，默认是 Python 的 `pickle`。一般不用改。|
|`**pickle_load_args`|传递给 `pickle_module.load()` 的额外参数（高级用法）。|

---

## 二、常见用法示例

### ✅ 1. 加载模型权重（最常见）

```python
import torch
import torch.nn as nn

# 定义模型结构（必须与保存时一致！）
model = MyModel()  # 假设你已定义好网络结构

# 从文件加载 state_dict
state_dict = torch.load('model_weights.pth', map_location='cpu')

# 将权重加载到模型中
model.load_state_dict(state_dict)
```

> 🔔 注意：`torch.load()` 返回的是保存的内容（可能是 `state_dict`、整个模型、字典等），**不是直接的模型对象**。

---

### ✅ 2. 跨设备加载（避免 GPU/CPU 错误）

#### 场景：在 CPU 上加载一个在 GPU 上训练并保存的模型

```python
# 方法1：强制加载到 CPU
model.load_state_dict(
    torch.load('model.pth', map_location='cpu')
)

# 方法2：自动加载到当前可用设备
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.load_state_dict(
    torch.load('model.pth', map_location=device)
)
```

> ❗ 如果不指定 `map_location`，而当前机器没有 GPU，会报错：
> 
> ```
> RuntimeError: Attempting to deserialize object on a CUDA device ...
> ```

---

### ✅ 3. 加载整个模型（不推荐，但可行）

```python
# 保存时：torch.save(model, 'full_model.pth')
# 加载时：
model = torch.load('full_model.pth', map_location='cpu')
```

⚠️ **缺点**：

- 依赖模型类的定义（需先 import 对应类）；
- 不灵活，难以跨版本兼容；
- 文件更大。

✅ **推荐做法**：只保存和加载 `state_dict`。

---

### ✅ 4. 加载包含多个组件的检查点（Checkpoint）

训练中常保存优化器状态、epoch 等信息：

```python
# 保存时
torch.save({
    'epoch': epoch,
    'model_state_dict': model.state_dict(),
    'optimizer_state_dict': optimizer.state_dict(),
    'loss': loss,
}, 'checkpoint.pth')

# 加载时
checkpoint = torch.load('checkpoint.pth', map_location='cpu')
model.load_state_dict(checkpoint['model_state_dict'])
optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
epoch = checkpoint['epoch']
loss = checkpoint['loss']
```

---

## 三、注意事项

1. **安全性警告**：
    
    - `torch.load()` 使用 `pickle`，**不要加载不可信来源的文件**！可能执行任意代码。
    - 生产环境中建议对模型文件做校验。
2. **版本兼容性**：
    
    - 不同 PyTorch 版本之间 `state_dict` 通常兼容；
    - 但保存整个模型（`torch.save(model)`）可能因类定义变化而失效。
3. **文件格式**：
    
    - 推荐使用 `.pth` 或 `.pt` 作为扩展名（非强制，只是惯例）。
4. **`map_location` 是关键**：
    
    - 多数“加载失败”问题都源于设备不匹配，务必根据运行环境设置。

---

## 四、总结

|场景|推荐用法|
|---|---|
|加载模型权重|`model.load_state_dict(torch.load('xxx.pth', map_location=...))`|
|继续训练|加载 checkpoint 字典，恢复 model、optimizer、epoch|
|跨设备部署|始终指定 `map_location='cpu'` 或目标设备|
|安全加载|只加载可信来源的 `.pth` 文件|

> 💡 **最佳实践**：  
> **保存时用 `state_dict`，加载时显式指定 `map_location`**。
