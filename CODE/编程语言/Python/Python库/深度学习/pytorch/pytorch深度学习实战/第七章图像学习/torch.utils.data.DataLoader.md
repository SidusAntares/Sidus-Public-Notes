`torch.utils.data.DataLoader` 是 PyTorch 中用于高效加载和管理数据集的核心工具，尤其适用于深度学习中的批量训练和数据处理。以下是其核心功能、参数详解及使用方法的总结：

------

### **1. 核心功能**

- **批量加载**：将数据集划分为小批次（mini-batches），支持并行训练和内存优化。
- **数据打乱**：通过 `shuffle` 参数在每个训练周期（epoch）开始时随机打乱数据，提升模型泛化能力。
- **多进程加速**：通过 `num_workers` 参数启用多进程加载数据，减少 I/O 瓶颈。
- **自动批处理**：支持自定义 `collate_fn` 函数，灵活处理不同结构的数据（如变长序列）。
- **GPU 优化**：`pin_memory=True` 可将数据预加载到 CUDA 固定内存，加速 GPU 数据传输[2,5,7](https://tencent.yuanbao/@ref)。

------

### **2. 关键参数详解**

| 参数          | 作用                                            | 默认值 | 常见场景                               |
| ------------- | ----------------------------------------------- | ------ | -------------------------------------- |
| `dataset`     | 数据集对象（需继承 `torch.utils.data.Dataset`） | -      | 必须传入                               |
| `batch_size`  | 每批次样本数量                                  | 1      | 训练时设为 32/64，测试时可能更大       |
| `shuffle`     | 是否打乱数据顺序                                | False  | 训练集设为 `True`，测试集设为 `False`  |
| `num_workers` | 数据加载子进程数                                | 0      | 建议设为 CPU 核心数（如 4）            |
| `drop_last`   | 是否丢弃最后一个不完整的批次                    | False  | 当数据量不能被 `batch_size` 整除时启用 |
| `collate_fn`  | 自定义批次合并函数                              | `None` | 处理变长数据或特殊结构                 |
| `pin_memory`  | 是否使用 CUDA 固定内存                          | False  | GPU 训练时建议启用                     |

------

### **3. 基本使用示例**

#### **步骤 1：定义数据集**

```
from torch.utils.data import Dataset, DataLoader
import torch

class CustomDataset(Dataset):
    def __init__(self, data, labels):
        self.data = torch.tensor(data)
        self.labels = torch.tensor(labels)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx], self.labels[idx]

# 示例数据
data = [[1, 2], [3, 4], [5, 6]]
labels = [0, 1, 0]
dataset = CustomDataset(data, labels)
```

#### **步骤 2：创建 DataLoader**

```
dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=True,
    num_workers=2,
    pin_memory=True
)
```

#### **步骤 3：迭代数据批次**

```
for batch_data, batch_labels in dataloader:
    print("Batch data:", batch_data)
    print("Batch labels:", batch_labels)
```

输出示例：

```
Batch data: tensor([[3, 4], [1, 2]])
Batch labels: tensor([1, 0])
```

------

### **4. 进阶用法**

- **结合 `torchvision`**：
   使用 `torchvision.datasets.ImageFolder` 加载图像数据，并配合 `transforms` 进行预处理（如归一化、裁剪）[3,7](https://tencent.yuanbao/@ref)。

  ```
  from torchvision import datasets, transforms
  
  transform = transforms.Compose([
      transforms.ToTensor(),
      transforms.Normalize(mean=[0.5], std=[0.5])
  ])
  dataset = datasets.MNIST(root='./data', train=True, transform=transform)
  dataloader = DataLoader(dataset, batch_size=64, shuffle=True)
  ```

- **自定义 `collate_fn`**：
   处理变长序列或非对齐数据：

  ```
  def collate_fn(batch):
      data = [item[0] for item in batch]
      labels = [item[1] for item in batch]
      return torch.stack(data), torch.tensor(labels)
  
  dataloader = DataLoader(dataset, batch_size=2, collate_fn=collate_fn)
  ```

------

### **5. 注意事项**

- **Windows 系统**：`num_workers > 0` 时需将代码放在 `if __name__ == '__main__':` 下，避免多进程错误[2,6](https://tencent.yuanbao/@ref)。
- 性能调优：
  - 增大 `num_workers` 可加速数据加载，但需避免超过 CPU 核心数。
  - `pin_memory=True` 对 GPU 训练有显著加速效果[5,8](https://tencent.yuanbao/@ref)。

------

### **总结**

`DataLoader` 通过标准化数据加载流程，实现了高效、灵活的批处理和数据增强，是 PyTorch 模型训练的核心组件。合理配置参数（如 `batch_size`、`num_workers`）可显著提升训练效率，尤其适用于大规模数据集[1,5,7](https://tencent.yuanbao/@ref)。