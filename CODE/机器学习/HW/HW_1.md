```py
# Numerical Operations
import math
import numpy as np

# Reading/Writing Data
import pandas as pd
import os
import csv

# For Progress Bar
from tqdm import tqdm

# Pytorch
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader, random_split
```
# For plotting learning curve

## same_seed

```py
# For plotting learning curve
from torch.utils.tensorboard import SummaryWriter
def same_seed(seed):
    '''Fixes random number generator seeds for reproducibility.'''
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
```

> [!Note]
>
> `same_seed` 函数是一个用于确保深度学习实验可复现性的工具。它通过固定随机数生成器的种子（seed）来实现这一点。在深度学习中，随机数生成器的使用非常广泛，包括初始化网络权重、数据打乱、dropout操作等。如果不固定随机数生成器的种子，每次运行代码时可能会得到不同的结果，这会给实验的可复现性带来挑战。
>
> 下面是 `same_seed` 函数的详细解释：
>
> 1. **函数定义**:
>    ```python
>    def same_seed(seed):
>        ...
>    ```
>    这个函数接受一个参数 `seed`，即要设置的随机数生成器的种子。
>
> 2. **设置CuDNN的确定性**:
>    ```python
>    torch.backends.cudnn.deterministic = True
>    ```
>    这行代码将CuDNN（NVIDIA的深度学习加速库）的行为设置为确定性模式。在确定性模式下，CuDNN的算法选择将变得可预测，这有助于确保每次运行代码时得到相同的结果。但是，请注意，这可能会降低性能，因为CuDNN可能会选择不是最优但更确定的算法。
>
> 3. **禁用CuDNN的基准测试**:
>    ```python
>    torch.backends.cudnn.benchmark = False
>    ```
>    在基准测试模式下，CuDNN会自动选择最适合当前输入和数据布局的卷积算法，这可能会提高性能。但是，这也会导致每次输入不同时算法选择可能不同，从而影响实验的可复现性。因此，在需要可复现性的情况下，应该禁用基准测试模式。
>
> 4. **设置NumPy的随机数种子**:
>    ```python
>    np.random.seed(seed)
>    ```
>    这行代码设置了NumPy随机数生成器的种子。NumPy是Python中用于科学计算的基础库之一，它提供了多种随机数生成函数。
>
> 5. **设置PyTorch的CPU随机数种子**:
>    ```python
>    torch.manual_seed(seed)
>    ```
>    这行代码设置了PyTorch在CPU上使用的随机数生成器的种子。
>
> 6. **设置PyTorch的GPU随机数种子**:
>    ```python
>    if torch.cuda.is_available():
>        torch.cuda.manual_seed_all(seed)
>    ```
>    这几行代码首先检查CUDA（NVIDIA的并行计算平台和编程模型）是否可用，如果可用，则设置PyTorch在所有可用的GPU上使用的随机数生成器的种子。注意，这里使用的是 `manual_seed_all` 而不是 `manual_seed`，因为 `manual_seed_all` 会设置所有GPU的种子，而 `manual_seed`（如果存在于CUDA相关的API中，但在这个上下文中通常不会直接使用）可能只会设置单个GPU的种子。
>
> 通过调用 `same_seed` 函数并传入一个固定的种子值，你可以确保你的深度学习实验在每次运行时都使用相同的随机数序列，从而提高实验的可复现性。

## train_valid_split

```py
def train_valid_split(data_set, valid_ratio, seed):
    '''Split provided training data into training set and validation set'''
    valid_set_size = int(valid_ratio * len(data_set))
    train_set_size = len(data_set) - valid_set_size
    train_set, valid_set = random_split(data_set, [train_set_size, valid_set_size], generator=torch.Generator().manual_seed(seed))
    return np.array(train_set), np.array(valid_set)
```
> [!Note]
>
> `train_valid_split` 函数旨在将提供的数据集（`data_set`）分割为训练集和验证集。然而，函数的实现中存在一些问题和潜在的误解，特别是关于如何正确使用 PyTorch 的 `random_split` 函数以及如何处理数据集对象。下面是对该函数的详细解释和需要注意的点：
>
> 1. **函数定义**:
>    ```python
>    def train_valid_split(data_set, valid_ratio, seed):
>        ...
>    ```
>    该函数接受三个参数：`data_set`（要分割的数据集），`valid_ratio`（验证集所占的比例），以及`seed`（用于随机数生成的种子）。
>
> 2. **计算验证集和训练集的大小**:
>    ```python
>    valid_set_size = int(valid_ratio * len(data_set))
>    train_set_size = len(data_set) - valid_set_size
>    ```
>    这两行代码根据提供的验证集比例计算验证集和训练集的大小。
>
> 3. **使用 `random_split` 分割数据集**:
>    ```python
>    train_set, valid_set = random_split(data_set, [train_set_size, valid_set_size], generator=torch.Generator().manual_seed(seed))
>    ```
>    这里有几个问题：
>
>    - `random_split` 函数通常接受一个 `Dataset` 对象和一个长度列表作为输入，用于指定每个分割部分的大小。但是，`random_split` 并不直接接受一个 `numpy.array` 或其他类型的数据结构作为输入；它期望的是一个 `Dataset` 对象。
>
>    > ==可以运行==
>
>    - `random_split` 的 `generator` 参数应该是一个 `torch.Generator` 对象，用于生成随机数。然而，在这个代码片段中，每次调用 `train_valid_split` 时都会创建一个新的 `torch.Generator()` 对象并设置其种子。更好的做法是使用一个持久的 `Generator` 对象（如果需要在多个地方使用相同的随机性）或者简单地使用 `torch.manual_seed()` 和 `torch.cuda.manual_seed_all()`（如果涉及 CUDA）来设置全局随机数生成器的状态。但是，请注意，从 PyTorch 1.10 开始，`random_split` 的 `generator` 参数已被弃用，并且现在使用全局的随机数生成器状态。
>    - `random_split` 返回的是两个 `Subset` 对象（`Dataset` 的子类），而不是 `numpy.array`。因此，将返回的结果转换为 `numpy.array` 是不正确的，并且会导致错误。
>
>    > 在PyTorch的`torch.utils.data.random_split()`函数中，`generator`参数是一个用于生成随机数的生成器（generator）对象。这个生成器用于控制数据集的随机划分过程，确保每次调用`random_split()`时都能以可复现的方式（如果提供了相同的生成器种子）或者不同的方式（如果生成器是新的或种子不同）划分数据集。
>    >
>    > ### 参数说明
>    >
>    > - `dataset`（Dataset）：要划分的数据集对象。
>    > - `lengths`（sequence）：一个整数序列，指定每个划分应该包含多少个样本。这些整数的总和应该等于`dataset`的长度。
>    > - `generator`（torch.Generator，可选）：一个用于生成随机索引的生成器。如果未指定，将使用默认的随机数生成器。
>    >
>    > ### 使用示例
>    >
>    > ```python
>    > import torch
>    > from torch.utils.data import random_split, TensorDataset
>    > 
>    > # 创建一个简单的张量数据集
>    > data = torch.tensor([[1, 2], [3, 4], [5, 6], [7, 8]])
>    > dataset = TensorDataset(data)
>    > 
>    > # 指定每个划分应该包含的样本数
>    > lengths = [2, 2]  # 总和为4，与dataset的长度相同
>    > 
>    > # 创建一个随机数生成器，并设置种子以确保可复现性
>    > generator = torch.Generator().manual_seed(42)
>    > 
>    > # 使用random_split进行数据集划分
>    > train_set, test_set = random_split(dataset, lengths, generator=generator)
>    > 
>    > # 输出划分结果
>    > print(f"Train set: {list(train_set)}")
>    > print(f"Test set: {list(test_set)}")
>    > ```
>    >
>    > 在这个例子中，我们创建了一个包含4个样本的`TensorDataset`，并指定了两个划分，每个划分包含2个样本。通过提供一个设置了种子的`torch.Generator`对象作为`generator`参数，我们确保了每次运行代码时都会得到相同的划分结果。
>    >
>    > ### 注意事项
>    >
>    > - 如果不提供`generator`参数，`random_split()`将使用全局的随机数生成器，这可能导致每次运行代码时得到不同的划分结果。
>    > - `torch.Generator`提供了更细粒度的随机数控制，允许你设置不同的种子、选择不同的随机数算法等。
>    > - 在进行科学实验或需要可复现性的场景中，建议始终使用设置了种子的随机数生成器。
>    
> 4. **返回类型**:
>    ```python
>    return np.array(train_set), np.array(valid_set)
>    ```
>    如前所述，`train_set` 和 `valid_set` 是 `Subset` 对象，不能直接转换为 `numpy.array`。返回它们作为 `Dataset` 对象通常是更合适的做法。
>
>    > 在NumPy库中，`np.array()` 函数的主要功能是将输入数据转换（或构造）为一个NumPy数组（ndarray对象）。这一转换过程不仅涉及数据类型的转变（如果必要），更重要的是，它赋予了数据NumPy数组所拥有的强大功能和操作特性。
>    >
>    > 当你利用`np.array()`创建一个数组时，NumPy会尝试推断输入数据的类型，并据此创建一个同类型的新数组。如果输入数据的类型不一致，NumPy会遵循特定的类型转换规则来确定新数组的元素类型。例如，若输入包含整数和浮点数，NumPy通常会选择浮点数类型作为新数组的类型，以确保能够表示所有输入值而不丢失精度。
>    >
>    > 以下是一个简单的示例，展示了`np.array()`如何进行类型转换：
>    >
>    > ```python
>    > import numpy as np
>    > 
>    > # 创建一个包含整数和浮点数的列表
>    > data = [1, 2, 3.5]
>    > 
>    > # 使用np.array()将其转换为NumPy数组
>    > array = np.array(data)
>    > 
>    > # 输出数组及其类型
>    > print(array)  # 输出: [1.  2.  3.5]
>    > print(array.dtype)  # 输出: float64
>    > ```
>    >
>    > 在此示例中，尽管原始列表`data`包含整数和浮点数，但`np.array()`创建的NumPy数组`array`却是一个浮点数数组（dtype为`float64`）。这是因为NumPy选择了能够容纳所有输入值（包括浮点数）的最广泛数据类型。
>    >
>    > 然而，值得注意的是，`np.array()`的转换功能并不仅限于数据类型。它还能将其他数据结构（如列表、元组、集合等）以及符合特定条件的NumPy数组子集高效地转换为新的NumPy数组。
>    >
>    > 如果你希望明确指定新数组的数据类型，可以在`np.array()`函数中利用`dtype`参数进行指定。例如：
>    >
>    > ```python
>    > # 创建一个整数数组，即使输入包含浮点数
>    > int_array = np.array(data, dtype=int)
>    > print(int_array)  # 输出可能因浮点数到整数的转换方式而异，例如: [1 2 3]
>    > ```
>    >
>    > 但请注意，在强制类型转换（如浮点数到整数）时，可能会发生数据丢失或精度下降的情况。因此，在进行类型转换时，请务必谨慎并充分了解潜在的后果。
>
> **修正后的函数**:
>
> 如果你的 `data_set` 是一个 `Dataset` 对象，并且你使用的是 PyTorch 1.10 或更高版本（其中 `random_split` 的 `generator` 参数已被弃用），则函数可以修改如下：
>
> ```python
> def train_valid_split(data_set, valid_ratio, seed):
>     '''Split provided training Dataset into training set and validation set'''
>     # 确保数据集是 PyTorch Dataset 对象
>     if not isinstance(data_set, torch.utils.data.Dataset):
>         raise TypeError("data_set must be a torch.utils.data.Dataset object")
> 
>     # 计算验证集和训练集的大小
>     valid_set_size = int(valid_ratio * len(data_set))
>     train_set_size = len(data_set) - valid_set_size
> 
>     # 设置全局随机数生成器的种子
>     torch.manual_seed(seed)
>     if torch.cuda.is_available():
>         torch.cuda.manual_seed_all(seed)
> 
>     # 使用 random_split 分割数据集（注意：这里不再需要 generator 参数）
>     train_set, valid_set = random_split(data_set, [train_set_size, valid_set_size])
> 
>     # 返回 Subset 对象（Dataset 的子类）
>     return train_set, valid_set
> ```
>
> 注意，这个函数现在返回的是两个 `Dataset` 对象（`train_set` 和 `valid_set`），你可以使用 `DataLoader` 来迭代它们。

## predict

```py
def predict(test_loader, model, device):
    model.eval() # Set your model to evaluation mode.
    preds = []
    for x in tqdm(test_loader):
        x = x.to(device)
        with torch.no_grad():
            pred = model(x)
            preds.append(pred.detach().cpu())
    preds = torch.cat(preds, dim=0).numpy()
    return preds
```
> [!Note]
>
> 这段代码定义了一个名为 `predict` 的函数，用于在给定测试数据加载器（`test_loader`）、模型（`model`）和设备（`device`）的情况下，对测试数据进行预测。这个函数通常用于机器学习或深度学习项目中，特别是在使用PyTorch框架时。下面是对这段代码的逐行解释：
>
> 1. `def predict(test_loader, model, device):`
>
>    这一行定义了函数 `predict`，它接受三个参数：`test_loader`（测试数据加载器），`model`（要用于预测的模型），和 `device`（模型和数据应该在其上运行的设备，例如 CPU 或 GPU）。
>
>    > `test_loader` 是一个参数，它被设计为接收测试数据加载器。在深度学习和 PyTorch 框架的上下文中，数据加载器（DataLoader）是一个非常重要的概念，它用于封装数据集，并允许我们以批处理（batch）的方式迭代数据。这种方式对于管理内存、加速训练过程以及应用诸如数据增强等技术至关重要。
>    >
>    > `test_loader` 作为一个测试数据加载器，其典型用途是在模型训练完成后，用于评估模型的性能。它应该包含与训练数据独立的一组数据，以确保评估结果的公正性。
>    >
>    > ### `test_loader` 的构成
>    >
>    > 1. **数据集**：`test_loader` 封装的数据集应包含测试样本及其对应的标签（对于监督学习任务）。这些样本应该是模型未见过的，以确保评估的准确性。
>    >
>    > 2. **批处理**：数据加载器通常会将数据集分成多个小批量（batch），每个批量包含一定数量的样本。这有助于在评估模型时更有效地利用内存和计算资源。
>    >
>    > 3. **打乱**：在迭代测试数据集之前，通常会将其打乱，以确保每个批量的数据具有代表性，并减少由于数据顺序引起的偏差。
>    >
>    > 4. **并行加载**（可选）：对于大型数据集，数据加载器可以使用多个工作线程来并行加载数据，从而加快数据预处理和加载的速度。
>    >
>    > ### `test_loader` 的示例
>    >
>    > 以下是一个使用 PyTorch 创建 `test_loader` 的简单示例：
>    >
>    > ```python
>    > import torch
>    > from torch.utils.data import DataLoader, TensorDataset
>    > 
>    > # 假设我们有一些测试数据和对应的标签
>    > test_data = torch.randn(100, 3)  # 100个样本，每个样本有3个特征
>    > test_labels = torch.randint(0, 2, (100,))  # 100个标签，假设是二分类任务
>    > 
>    > # 创建一个TensorDataset对象
>    > test_dataset = TensorDataset(test_data, test_labels)
>    > 
>    > # 创建一个DataLoader对象
>    > test_loader = DataLoader(test_dataset, batch_size=10, shuffle=False)
>    > 
>    > # 现在我们可以迭代test_loader来获取测试数据和标签
>    > for data, labels in test_loader:
>    >     # 在这里，data和labels分别是当前批量的测试数据和标签
>    >     # 我们可以使用这些数据来评估模型
>    >     pass
>    > ```
>    >
>    > 在这个例子中，我们创建了一个包含100个样本和对应标签的测试数据集，并将其封装在 `TensorDataset` 对象中。然后，我们创建了一个 `DataLoader` 对象 `test_loader`，它将以批量大小为10的方式迭代测试数据集。注意，我们在这里将 `shuffle` 参数设置为 `False`，因为在评估模型时，我们通常不需要打乱数据顺序。
>    >
>    > 希望这个解释和示例能够帮助您更好地理解 `test_loader` 的作用和构成。如果您有任何其他问题或需要进一步的澄清，请随时提问。
>
> 2. `model.eval()`
>
>    这行代码将模型设置为评估模式。在评估模式下，模型的行为会略有不同，比如某些层（如 Dropout 和 Batch Normalization）会按照评估时的行为来运行，而不是训练时的行为。这对于获得准确的预测结果非常重要。
>
> 3. `preds = []`
>
>    初始化一个空列表 `preds`，用于存储所有的预测结果。
>
> 4. `for x in tqdm(test_loader):`
>
>    这行代码使用 `tqdm` 库来迭代 `test_loader`。`tqdm` 是一个快速、可扩展的Python进度条库，可以在长循环中添加一个进度提示信息，用户只需封装任意的迭代器 `test_loader`。这里，`x` 代表从 `test_loader` 中取出的一个批次的数据。
>
> 5. `x = x.to(device)`
>
>    将输入数据 `x` 移动到指定的设备（CPU 或 GPU）上，==以确保数据和模型在同一设备上运行==
>
> 6. `with torch.no_grad():`
>
>    使用 `torch.no_grad()` 上下文管理器来禁用梯度计算。在预测时，我们不需要计算梯度，因此禁用梯度计算可以减少内存消耗并加速计算。
>
> 7. `pred = model(x)`
>
>    通过模型对输入数据 `x` 进行前向传播，得到预测结果 `pred`。
>
> 8. `preds.append(pred.detach().cpu())`
>
>    将预测结果 `pred` 从当前设备（可能是 GPU）移动到 CPU，并使用 `.detach()` 方法从计算图中分离出来（因为我们已经不需要梯度了）。然后，将处理后的预测结果添加到 `preds` 列表中。
>
>    > 实际上，这里的`.detach()`由于`with torch.no_grad():`失去作用，因为已经禁用梯度计算，那么本来也不会参与反向传播，但可以认为这里是为了代码清晰性
>
>    > 在PyTorch中，`.cpu()`方法用于将张量（Tensor）从GPU（如果它原本在GPU上）移动到CPU。这个操作通常是在你希望将计算结果带回主机内存以进行进一步处理或保存时进行的。
>    >
>    > 在你提供的`predict`函数中，`preds.append(pred.detach().cpu())`这行代码执行了两个操作：
>    >
>    > 1. `.detach()`：如之前所述，在这个上下文中，`.detach()`实际上是多余的，因为`torch.no_grad()`已经确保了`pred`张量不会参与梯度计算。不过，显式地调用`.detach()`有时可以提高代码的可读性，或者作为一种防御性编程措施。
>    >
>    > 2. `.cpu()`：这个操作是必要的，尤其是当你的模型在GPU上运行（即`device`是CUDA设备）时。在`torch.no_grad()`上下文中计算得到的`pred`张量会保留在GPU上（如果模型和数据都在GPU上）。为了在主机（CPU）上处理这些预测结果（比如将它们添加到列表中或转换为NumPy数组），你需要将它们从GPU移动到CPU。`.cpu()`方法正是用来做这个的。
>    >
>    > 因此，`.cpu()`的调用不是关于梯度计算的，而是关于数据位置的。它确保了预测结果可以被主机上的Python代码进一步处理。
>    >
>    > 最后，`torch.cat(preds, dim=0).numpy()`这行代码将所有批次的预测结果拼接成一个大的NumPy数组，这样就可以在主机上作为整体进行进一步的分析或处理了。
>
> 9. `preds = torch.cat(preds, dim=0).numpy()`
>
>    使用 `torch.cat` 函数将所有批次的预测结果沿着第一个维度（`dim=0`）拼接起来，得到一个完整的预测结果张量。然后，使用 `.numpy()` 方法将这个张量转换为 NumPy 数组，以便后续处理或分析。
>
> 10. `return preds`
>
>     返回预测结果数组。
>
> 总之，这个函数通过迭代测试数据加载器，对每一批数据进行预测，并收集所有的预测结果，最后将它们拼接并转换为 NumPy 数组返回。

# datatest

```py
# datatest
class COVID19Dataset(Dataset):
    '''
    x: Features.
    y: Targets, if none, do prediction.
    '''
    def __init__(self, x, y=None):
        if y is None:
            self.y = y
        else:
            self.y = torch.FloatTensor(y)
        self.x = torch.FloatTensor(x)

    def __getitem__(self, idx):
        if self.y is None:
            return self.x[idx]
        else:
            return self.x[idx], self.y[idx]

    def __len__(self):
        return len(self.x)
```
> [!NOte]
>
> 这段代码定义了一个名为 `COVID19Dataset` 的类，它继承自 PyTorch 的 `Dataset` 类。这个类是为了处理与 COVID-19 相关的数据集而设计的，尽管它的名称和构造函数参数是通用的，可以适用于任何类型的数据集。下面是对这段代码的详细解释：
>
> ### 类定义
>
> ```python
> class COVID19Dataset(Dataset):
> ```
>
> - 这行代码定义了一个名为 `COVID19Dataset` 的新类，它继承自 PyTorch 的 `torch.utils.data.Dataset` 类。通过继承 `Dataset` 类，`COVID19Dataset` 可以利用 PyTorch 的数据加载和批处理功能。
>
> ### 文本解释
>
> ```py
>     '''
>     x: Features.
>     y: Targets, if none, do prediction.
>     '''
> ```
>
> `x` 和 `y` 被用作变量名
>
> - **x: Features**
>
>   `x` 通常代表特征（Features），这是机器学习模型用来进行预测或分类的输入数据。特征可以是数值型的、类别型的、文本型的等，具体取决于问题的性质和所使用的模型。在训练模型时，这些特征被提供给模型，模型学习如何根据这些特征来预测目标变量（如果有的话）。
>
> - **y: Targets, if none, do prediction.**
>
>   `y` 通常代表目标（Targets）或标签（Labels），这是机器学习模型试图预测的值。在监督学习问题中，每个输入特征集（`x`）都对应一个目标值（`y`），模型的任务是学习从特征到目标的映射。如果提供了目标值，模型将使用这些值进行训练。如果没有提供目标值（即 `y` 为 `None` 或未定义），则通常意味着模型将用于预测或推理模式，即使用已训练的模型来预测新的、未见过的数据的目标值。
>
>   在预测或推理阶段，模型将接收新的特征集（`x`），并输出相应的预测目标值（尽管在这种情况下，我们不会将这些输出称为 `y`，而是可能会使用其他变量名，如 `y_pred` 或 `predictions`，来表示这些预测值）。
>
> 简而言之，`x` 是输入特征，用于为模型提供信息，而 `y` 是输出目标，是模型试图预测的值。如果只有 `x` 而没有 `y`，则意味着模型处于预测模式。
>
> ### 构造函数 `__init__`
>
> ```python
> def __init__(self, x, y=None):
> ```
>
> - 构造函数接受两个参数：`x` 和 `y`。`x` 是特征数据，而 `y` 是目标数据（标签或输出）。如果 `y` 为 `None`，则意味着这个数据集仅用于预测（无监督学习或仅特征提取）。
>
> ```python
> if y is None:
>     self.y = y
> else:
>     self.y = torch.FloatTensor(y)
> self.x = torch.FloatTensor(x)
> ```
>
> - 如果 `y` 为 `None`，则 `self.y` 也被设置为 `None`。否则，`y` 被转换为一个 PyTorch 的浮点张量 `torch.FloatTensor(y)` 并存储在 `self.y` 中。
> - 特征数据 `x` 被转换为一个 PyTorch 的浮点张量 `torch.FloatTensor(x)` 并存储在 `self.x` 中。
>
> ### 获取项方法 `__getitem__`
>
> ```python
> def __getitem__(self, idx):
> ```
>
> - 这个方法允许通过索引 `idx` 访问数据集中的单个样本。
>
> ```python
> if self.y is None:
>     return self.x[idx]
> else:
>     return self.x[idx], self.y[idx]
> ```
>
> - 如果 `self.y` 为 `None`（即数据集仅用于预测），则仅返回特征数据 `self.x[idx]`。
> - 否则，返回特征数据 `self.x[idx]` 和对应的目标数据 `self.y[idx]`。
>
> ### 长度方法 `__len__`
>
> ```python
> def __len__(self):
>     return len(self.x)
> ```
>
> - 这个方法返回数据集中的样本总数，即特征数据 `self.x` 的长度。
>
> ### 使用注意事项
>
> - 在创建 `COVID19Dataset` 实例时，确保 `x` 和 `y`（如果提供）都是可以被转换为 `torch.FloatTensor` 的类型，例如列表、NumPy 数组等。
> - 如果 `y` 为 `None`，则数据集被视为仅用于预测；否则，它将被用于监督学习。
> - 使用 PyTorch 的 `DataLoader` 类可以方便地从这个数据集中批量加载数据，并支持多线程/多进程加载、打乱数据顺序等功能。

# Neural Network Model

```py
# Neural Network Model
class My_Model(nn.Module):
    def __init__(self, input_dim):
        super(My_Model, self).__init__()
        # TODO: modify model's structure, be aware of dimensions.
        self.layers = nn.Sequential(
            nn.Linear(input_dim, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 1)
        )

    def forward(self, x):
        x = self.layers(x)
        x = x.squeeze(1) # (B, 1) -> (B)
        return x
```
> [!Note]
>
> 这个`My_Model`类是一个使用PyTorch框架定义的简单神经网络模型。它继承自`nn.Module`，这是构建所有神经网络模型的基类。下面是对这个类及其方法的详细解释：
>
> ### 类定义
>
> - `class My_Model(nn.Module)`: 这行代码定义了一个名为`My_Model`的新类，它继承自`nn.Module`。
>
> ### 初始化方法
>
> - `def __init__(self, input_dim)`: 这是类的初始化方法（构造函数），它接受一个参数`input_dim`，表示输入数据的维度。
> - `super(My_Model, self).__init__()`: 这行代码调用了父类`nn.Module`的初始化方法，是面向对象编程中的标准做法，以确保父类被正确初始化。
> - `self.layers = nn.Sequential(...)`: 这行代码定义了一个顺序容器，它按照添加的顺序包含多个层。在这个例子中，顺序容器包含三个线性层（`nn.Linear`）和两个ReLU激活函数层（`nn.ReLU()`）。
>   
>   - 第一个线性层将输入数据从`input_dim`维映射到16维。
>   - 第一个ReLU层对第一个线性层的输出应用非线性激活。
>   - 第二个线性层将16维数据映射到8维。
>   - 第二个ReLU层对第二个线性层的输出应用非线性激活。
>   - 第三个线性层将8维数据映射到1维，这通常用于回归任务或二分类任务的输出（如果配合适当的激活函数，如sigmoid）。
>   
>   > ### 输出特征数大小设置的原因
>   >
>   > 在`self.layers`中，`nn.Linear`层的输出特征数大小被设置为16, 8, 和1，这些数字的选择通常基于以下几个因素：
>   >
>   > 1. **输入特征数 (`input_dim`)**: 第一个`nn.Linear`层的输入特征数是由`input_dim`决定的，这是模型外部传入的参数，表示输入数据的特征数量。
>   > 2. **隐藏层特征数**: 中间的两个`nn.Linear`层（16到8的转换）是隐藏层，它们的输出特征数（即隐藏单元的数量）是设计模型时需要决定的超参数。这些数字的选择通常依赖于问题的复杂性、数据的规模以及实验的结果。较大的隐藏单元数量可以增加模型的容量，使其能够学习更复杂的函数，但也可能导致过拟合。较小的数量则可能限制模型的性能。
>   >    - **16个隐藏单元**: 从`input_dim`到16个隐藏单元的转换是一个降维或特征提取的过程，取决于`input_dim`的大小，这可以帮助模型从输入数据中提取关键信息。
>   >    - **8个隐藏单元**: 从16到8的进一步转换可能是为了进一步降维或提取更高级别的特征。
>   > 3. **输出特征数**: 最后一个`nn.Linear`层的输出特征数是1，这通常意味着模型是在执行一个回归任务（预测一个连续值）。如果是一个二分类任务，通常会使用`nn.Sigmoid`作为激活函数并将输出特征数设置为1（输出一个0到1之间的概率值），或者如果是一个多分类任务，则可能会使用`nn.Softmax`（通常与`nn.LogSoftmax`和`nn.NLLLoss`一起使用）和与类别数相等的输出特征数。
>   >
>   > 总之，输出特征数的大小设置是基于任务的性质（回归、分类等）、输入数据的特征数量以及模型的复杂度和容量需求。这些选择通常需要通过实验和验证来确定最优配置。
>   
>   > 在构建神经网络时，**每个隐藏层之后都跟着一个 `nn.ReLU()` 激活函数**，这一设计在深度学习中扮演着至关重要的角色。`nn.ReLU()`，即修正线性单元（Rectified Linear Unit），是一种非线性激活函数，它对于输入的每个元素都应用 `ReLU(x) = max(0, x)` 的操作。下面详细解释这种设计的作用：
>   >
>   > ### 1. 引入非线性
>   >
>   > 神经网络的基本组成单元是神经元，它们通过权重和偏置对输入进行线性变换。然而，仅仅通过线性变换，神经网络无法学习复杂的非线性关系。为了解决这个问题，我们在每个隐藏层之后引入非线性激活函数，如 `nn.ReLU()`。这样，即使网络由多个线性层组成，由于激活函数的非线性特性，整个网络仍然能够学习到输入和目标之间的非线性映射。
>   >
>   > ### 2. 稀疏性
>   >
>   > `nn.ReLU()` 激活函数在输入为负时输出为 0，这导致了网络的稀疏性。在训练过程中，一部分神经元（即那些输入为负的神经元）会被“关闭”，即它们的输出为 0，不再对网络的输出产生贡献。这种稀疏性有助于减少模型的过拟合风险，因为网络不会过度依赖于所有神经元，而是能够学习到更加鲁棒的特征表示。
>   >
>   > ### 3. 梯度消失问题的缓解
>   >
>   > 在深度神经网络中，梯度消失是一个常见的问题，它指的是在反向传播过程中，梯度随着层数的增加而逐渐减小，导致浅层神经元的权重更新变得非常缓慢。`nn.ReLU()` 激活函数在输入为正时具有恒定的梯度（即 1），这有助于缓解梯度消失问题。因为当输入为正时，ReLU 的梯度不会衰减，从而允许信息在网络中更有效地传播。
>   >
>   > ### 4. 计算效率
>   >
>   > `nn.ReLU()` 激活函数非常简单，只需要进行比较和乘法操作（实际上是与 0 的比较，乘法在输入为正时可以视为没有操作），这使得它在计算上非常高效。这对于大规模神经网络的训练和推理至关重要，因为激活函数的计算开销在总计算量中占有一定的比例。
>   >
>   > ### 5. 促进特征学习
>   >
>   > 通过在每个隐藏层之后使用 `nn.ReLU()` 激活函数，网络能够学习到更加丰富的特征表示。每个隐藏层都会提取输入数据中的不同特征，并通过非线性变换将其传递给下一层。这种逐层特征提取的过程使得网络能够学习到输入数据的复杂结构和模式。
>   >
>   > 综上所述，每个隐藏层之后都跟着一个 `nn.ReLU()` 激活函数的设计在深度学习中具有重要的作用。它不仅引入了非线性，使得网络能够学习到复杂的非线性关系，还通过稀疏性、梯度消失问题的缓解、计算效率以及特征学习的促进等方面提高了模型的性能和表达能力。
>
> ### 前向传播方法
>
> - `def forward(self, x)`: 这定义了模型的前向传播逻辑。`x`是输入数据。
> - `x = self.layers(x)`: 这行代码通过之前定义的顺序容器（`self.layers`）传递输入数据`x`。顺序容器会按照定义的顺序应用每个层。
> - `x = x.squeeze(1)`: 这行代码用于移除数据张量中维度为1的维度。在这个模型中，最后一个线性层的输出是一个形状为`(B, 1)`的张量，其中`B`是批次大小。`squeeze(1)`操作会移除第二个维度（索引为1的维度，因为索引从0开始），使得输出张量的形状变为`(B,)`，即一个一维张量，其中包含了每个样本的预测值。
>   > 在PyTorch中，`nn.Linear`层的输出是一个二维张量，其中第一个维度是批次大小（batch size），通常用`B`表示，第二个维度是该层的输出特征数。在你提供的`My_Model`类中，最后一个`nn.Linear`层的输出特征数是1，因此它的输出形状是`(B, 1)`，其中`B`是批次大小。
>   >
>   > 这里的代码段：
>   >
>   > ```python
>   > x = self.layers(x)
>   > x = x.squeeze(1) # (B, 1) -> (B)
>   > return x
>   > ```
>   >
>   > `self.layers(x)`通过模型的所有层传递输入`x`。由于最后一个`nn.Linear`层的输出特征数是1，所以`self.layers(x)`的输出形状是`(B, 1)`。
>   >
>   > `x.squeeze(1)`是一个操作，它从输入张量中移除所有维度为1的维度。在这个例子中，`x.squeeze(1)`将形状为`(B, 1)`的张量压缩，移除了第二个维度（因为其大小为1），结果是一个形状为`(B)`的张量，即一维张量，其中包含了批次中每个样本的输出。
>   >
>   > 因此，模型的最终输出是一个形状为`(B)`的张量，而不是`(B, 1)`。这意味着每个样本的输出只是一个单独的数值，而不是一个包含单个元素的向量。这种输出形状通常用于回归任务，其中每个输入样本对应一个连续的输出值。
>
> 
>
> ### 使用场景
>
> 这个模型可以用于各种简单的回归或二分类任务，具体取决于输出层之后是否添加了适当的激活函数（在这个例子中，没有添加，所以输出是线性的，适合回归任务）。如果用于二分类任务，可以在最后一个线性层之后添加一个sigmoid激活函数，将输出转换为0到1之间的概率值。
>
> ### 注意
>
> - 在实际使用中，你可能需要根据你的具体任务调整模型的层数、每层的神经元数量以及是否使用其他类型的层（如卷积层、池化层等）。
> - 你还需要定义损失函数和优化器来训练这个模型。
> - 在训练过程中，你需要将模型、损失函数和优化器放在适当的循环中，以便在训练数据上迭代，并更新模型的权重。
>
> > 在Python中，当你创建一个继承自另一个类的子类时，`super()`函数用于调用父类（超类）的一个方法。这在初始化子类实例时尤其重要，因为它确保了父类被正确初始化。
> >
> > 在你提供的`My_Model`类的例子中，`My_Model`继承自`nn.Module`。`nn.Module`是PyTorch中所有神经网络模块的基类，它提供了很多用于构建神经网络的基础设施，比如参数管理、模块注册、前向传播的定义等。
> >
> > 当你定义`My_Model`的`__init__`方法时，你需要首先确保`nn.Module`的`__init__`方法被调用。这是因为`nn.Module`的`__init__`方法负责设置一些关键的属性和方法，这些对于你的`My_Model`来说也是必需的。这些包括：
> >
> > - 初始化`_parameters`、`_buffers`、`_modules`等字典，用于存储模型的参数、缓冲区和子模块。
> > - 设置`training`属性，用于标记模型是否处于训练模式。
> > - 提供一些用于参数管理、模块注册和状态字典操作的方法。
> >
> > 通过调用`super(My_Model, self).__init__()`，你实际上是在说：“首先，按照`nn.Module`的方式初始化这个对象，然后再添加我`My_Model`特有的东西。”这样，你的`My_Model`实例就会拥有`nn.Module`的所有功能，同时你还可以添加自己的层和其他特性。
> >
> > 从Python 3.x开始，你还可以使用更简洁的`super().__init__()`语法（在类定义内部时），它会自动为你处理`self`和类名的解析。所以，你的`My_Model`类的`__init__`方法也可以写成这样：
> >
> > ```python
> > class My_Model(nn.Module):
> >     def __init__(self, input_dim):
> >         super().__init__()  # 更简洁的调用父类初始化方法
> >         # ... 其余代码不变 ...
> > ```
> >
> > 这种写法在大多数情况下都是等价的，并且更加简洁易读。

# feature selection

```py
# feature selection

    def select_feat(train_data, valid_data, test_data, select_all=True):
        '''Selects useful features to perform regression'''
        y_train, y_valid = train_data[:, -1], valid_data[:, -1]
        raw_x_train, raw_x_valid, raw_x_test = train_data[:, :-1], valid_data[:, :-1], test_data

        if select_all:
            feat_idx = list(range(raw_x_train.shape[1]))
        else:
            feat_idx = [0, 1, 2, 3, 4]  # TODO: Select suitable feature columns.

        return raw_x_train[:, feat_idx], raw_x_valid[:, feat_idx], raw_x_test[:, feat_idx], y_train, y_valid

```
> [!Note]
>
> 该代码段定义了一个名为 `select_feat` 的函数，旨在从给定的训练、验证和测试数据集中选择有用的特征以进行回归分析。下面是对该函数的详细解释：
>
> ### 函数签名
>
> ```python
> def select_feat(train_data, valid_data, test_data, select_all=True):
> ```
>
> - `train_data`: 训练数据集，假设是一个二维数组（或类似数组的结构），其中每一行代表一个样本，最后一列是目标变量（即要预测的变量），其余列是特征。
> - `valid_data`: 验证数据集，格式与训练数据集相同。
> - `test_data`: 测试数据集，格式与训练数据集相似，但通常不包含目标变量（因为测试集用于评估模型性能）。
> - `select_all`: 一个布尔值（默认为 `True`），用于控制是否选择所有特征。如果为 `False`，则需要从代码中的 `TODO` 部分指定要选择的特征列。
>
> ### 函数体
>
> 1. **分离目标变量和特征**：
>
>     ```python
>     y_train, y_valid = train_data[:, -1], valid_data[:, -1]
>     raw_x_train, raw_x_valid, raw_x_test = train_data[:, :-1], valid_data[:, :-1], test_data
>     ```
>
>     - `y_train` 和 `y_valid` 分别从训练数据和验证数据中提取目标变量（即最后一列）。
>     - `raw_x_train`, `raw_x_valid`, `raw_x_test` 分别提取训练数据、验证数据和测试数据中的特征（即除了最后一列之外的所有列）。注意，测试数据没有目标变量，所以直接赋值给 `raw_x_test`。
>
> 2. **选择特征**：
>
>     ```python
>     if select_all:
>         feat_idx = list(range(raw_x_train.shape[1]))
>     else:
>         feat_idx = [0, 1, 2, 3, 4]  # TODO: Select suitable feature columns.
>     ```
>
>     - 如果 `select_all` 为 `True`，则选择所有特征，`feat_idx` 将是一个包含所有特征索引的列表（从0到 `raw_x_train.shape[1] - 1`）。
>     - 如果 `select_all` 为 `False`，则 `feat_idx` 应该包含要选择的特征的索引。这里的 `[0, 1, 2, 3, 4]` 是一个占位符，实际使用时应该根据数据的具体情况选择适当的特征列。
>
> 3. **返回选择的特征和目标变量**：
>
>     ```python
>     return raw_x_train[:, feat_idx], raw_x_valid[:, feat_idx], raw_x_test[:, feat_idx], y_train, y_valid
>     ```
>
>     - 函数返回根据 `feat_idx` 选择的特征的训练集、验证集和测试集，以及训练集和验证集的目标变量。
>
> ### 注意事项
>
> - 该函数假设输入数据是二维数组或类似数组的结构，并且特征和目标变量分别位于数组的最后一列和其余列中。
> - 如果 `select_all` 为 `False`，则需要仔细选择 `feat_idx` 中的特征索引，以确保它们对应于数据中有意义的特征。
> - 测试数据集 `test_data` 通常不包含目标变量，因此直接用作 `raw_x_test`。如果测试数据集包含目标变量，并且您希望在某个阶段使用它（例如，进行最终评估），则需要相应地调整代码。

# training loop

```py
# training loop
def trainer(train_loader, valid_loader, model, config, device):
    criterion = nn.MSELoss(reduction='mean')  # Define your loss function, do not modify this.

    # Define your optimization algorithm.
    # TODO: Please check https://pytorch.org/docs/stable/optim.html to get more available algorithms.
    # TODO: L2 regularization (optimizer(weight decay...) or implement by your self).
    optimizer = torch.optim.SGD(model.parameters(), lr=config['learning_rate'], momentum=0.9)

    writer = SummaryWriter()  # Writer of tensoboard.

    if not os.path.isdir('./models'):
        os.mkdir('./models')  # Create directory of saving models.

    n_epochs, best_loss, step, early_stop_count = config['n_epochs'], math.inf, 0, 0

    for epoch in range(n_epochs):
        model.train()  # Set your model to train mode.
        loss_record = []

        # tqdm is a package to visualize your training progress.
        train_pbar = tqdm(train_loader, position=0, leave=True)

        for x, y in train_pbar:
            optimizer.zero_grad()  # Set gradient to zero.
            x, y = x.to(device), y.to(device)  # Move your data to device.
            pred = model(x)
            loss = criterion(pred, y)
            loss.backward()  # Compute gradient(backpropagation).
            optimizer.step()  # Update parameters.
            step += 1
            loss_record.append(loss.detach().item())

            # Display current epoch number and loss on tqdm progress bar.
            train_pbar.set_description(f'Epoch [{epoch + 1}/{n_epochs}]')
            train_pbar.set_postfix({'loss': loss.detach().item()})

        mean_train_loss = sum(loss_record) / len(loss_record)
        writer.add_scalar('Loss/train', mean_train_loss, step)

        model.eval()  # Set your model to evaluation mode.
        loss_record = []
        for x, y in valid_loader:
            x, y = x.to(device), y.to(device)
            with torch.no_grad():
                pred = model(x)
                loss = criterion(pred, y)

            loss_record.append(loss.item())

        mean_valid_loss = sum(loss_record) / len(loss_record)
        print(f'Epoch [{epoch + 1}/{n_epochs}]: Train loss: {mean_train_loss:.4f}, Valid loss: {mean_valid_loss:.4f}')
        writer.add_scalar('Loss/valid', mean_valid_loss, step)

        if mean_valid_loss < best_loss:
            best_loss = mean_valid_loss
            torch.save(model.state_dict(), config['save_path'])  # Save your best model
            print('Saving model with loss {:.3f}...'.format(best_loss))
            early_stop_count = 0
        else:
            early_stop_count += 1

        if early_stop_count >= config['early_stop']:
            print('\nModel is not improving, so we halt the training session.')
            return
```
> [!Note]
>
> 这段代码是一个用于训练深度学习模型的典型训练循环，使用了PyTorch框架。下面是代码的详细解释：
>
> 1. **函数定义**:
>    - `trainer(train_loader, valid_loader, model, config, device)`: 定义了一个名为`trainer`的函数，它接受五个参数：训练数据加载器(`train_loader`)，验证数据加载器(`valid_loader`)，模型(`model`)，配置字典(`config`)，和设备(`device`)。
>
> 2. **损失函数**:
>    - `criterion = nn.MSELoss(reduction='mean')`: 使用均方误差损失函数(`MSELoss`)，并将`reduction`参数设置为`'mean'`，意味着在计算损失时会对所有样本的损失取平均值。
>
> 3. **优化器**:
>    - `optimizer = torch.optim.SGD(model.parameters(), lr=config['learning_rate'], momentum=0.9)`: 使用随机梯度下降(`SGD`)优化器，其中学习率(`lr`)和动量(`momentum`)的值从配置字典`config`中获取。
>
> 4. **TensorBoard写入器**:
>    - `writer = SummaryWriter()`: 创建一个TensorBoard写入器，用于记录训练过程中的各种指标。
>
> 5. **模型保存目录**:
>    - 检查并创建名为`./models`的目录，用于保存训练好的模型。
>
> 6. **遍历数据加载器**
>    `train_loader` 是一个数据加载器（通常是一个 `torch.utils.data.DataLoader` 实例），它负责在训练过程中批量地加载数据。这个数据加载器通常是从一个数据集（`torch.utils.data.Dataset`）中创建的，该数据集包含了特征和标签（或称为目标）。
>
>    当遍历 `train_loader` 时，每次迭代都会返回一个数据批次（batch）。在这个上下文中，`x` 和 `y` 分别代表这个批次中的特征和标签。
>
>    - `x`：代表输入数据，即模型的输入特征。它可能是一个张量（`torch.Tensor`），其形状取决于您的数据集和模型架构。例如，对于图像数据，`x` 的形状可能是 `[batch_size, channels, height, width]`。
>
>    - `y`：代表对应的标签或目标，即模型应该预测的输出。`y` 的形状和类型取决于您的任务类型（如分类、回归等）和标签的编码方式。例如，在分类任务中，`y` 可能是一个包含类别索引的整数张量。
>
>    `tqdm` 是一个用于在 Python 长循环中添加进度条的库。`train_pbar` 是通过 `tqdm(train_loader, position=0, leave=True)` 创建的，它将 `train_loader` 封装成一个带有进度条的迭代器。这样，当您遍历 `train_pbar` 时，除了获得数据批次（`x, y`）外，还会在控制台显示一个实时更新的进度条，显示当前迭代的进度。
>
>    `position=0` 参数设置进度条在控制台中的位置，而 `leave=True` 参数确保在循环结束后进度条不会被立即清除，从而允许查看最终的进度。
>
> 7. **训练循环**:
>
>    - 通过`for epoch in range(n_epochs):`循环遍历指定的训练周期数(`n_epochs`)。
>    - 在每个周期开始时，将模型设置为训练模式(`model.train()`)。
>    - 使用`tqdm`库创建一个进度条(`train_pbar`)，用于可视化训练进度。
>    - 在每个批次中，执行以下步骤：
>      - 清零梯度(`optimizer.zero_grad()`)。
>      - 将数据移动到指定的设备(`device`)。
>      - 前向传播计算预测值(`pred`)。
>      - 计算损失(`loss`)。==loss是个标量张量==
>      - 反向传播计算梯度(`loss.backward()`)。
>      - 更新模型参数(`optimizer.step()`)。
>      - 更新进度条上的信息。
>    - 计算并记录训练集的平均损失。
>
> 8. **验证循环**:
>    - 将模型设置为评估模式(`model.eval()`)。
>    - 遍历验证集，计算并记录验证集的平均损失。
>
> 9. **模型保存与早停**:
>    - 如果当前验证损失低于最佳损失(`best_loss`)，则更新最佳损失，保存模型，并重置早停计数器(`early_stop_count`)。
>    - 否则，增加早停计数器。
>    - 如果早停计数器达到配置中的早停阈值(`config['early_stop']`)，则打印消息并终止训练。
>
> 10. **TensorBoard记录**:
>    - 使用`writer.add_scalar`方法记录训练和验证损失。
>
> 11. **返回值**:
>     - 函数没有明确的返回值，但它在满足早停条件时提前终止训练。
>
> 这段代码提供了一个完整的训练框架，包括数据加载、模型训练、验证、模型保存和早停机制。通过修改配置字典`config`，可以灵活地调整训练参数，如学习率、训练周期数、早停阈值等。

# configuration

```py
# configuration
device = 'cuda' if torch.cuda.is_available() else 'cpu'
config = {
    'seed': 5201314,      # Your seed number, you can pick your lucky number. :)
    'select_all': True,   # Whether to use all features.
    'valid_ratio': 0.2,   # validation_size = train_size * valid_ratio
    'n_epochs': 3000,     # Number of epochs.
    'batch_size': 256,
    'learning_rate': 1e-5,
    'early_stop': 400,    # If model has not improved for this many consecutive epochs, stop training.
    'save_path': './models/model.ckpt'  # Your model will be saved here.
}

# dataloader

```
1

```py
# Set seed for reproducibility
same_seed(config['seed'])


# train_data size: 2699 x 118 (id + 37 states + 16 features x 5 days)
# test_data size: 1078 x 117 (without last day's positive rate)
train_data, test_data = pd.read_csv('./covid.train.csv').values, pd.read_csv('./covid.test.csv').values
train_data, valid_data = train_valid_split(train_data, config['valid_ratio'], config['seed'])

# Print out the data size.
print(f"""train_data size: {train_data.shape} 
valid_data size: {valid_data.shape} 
test_data size: {test_data.shape}""")

# Select features
x_train, x_valid, x_test, y_train, y_valid = select_feat(train_data, valid_data, test_data, config['select_all'])

# Print out the number of features.
print(f'number of features: {x_train.shape[1]}')

train_dataset, valid_dataset, test_dataset = COVID19Dataset(x_train, y_train), \
                                            COVID19Dataset(x_valid, y_valid), \
                                            COVID19Dataset(x_test)

# Pytorch data loader loads pytorch dataset into batches.
train_loader = DataLoader(train_dataset, batch_size=config['batch_size'], shuffle=True, pin_memory=True)
valid_loader = DataLoader(valid_dataset, batch_size=config['batch_size'], shuffle=True, pin_memory=True)
test_loader = DataLoader(test_dataset, batch_size=config['batch_size'], shuffle=False, pin_memory=True)

# Start training!

model = My_Model(input_dim=x_train.shape[1]).to(device) # put your model and data on the same computation device.
trainer(train_loader, valid_loader, model, config, device)



# def save_pred(preds, file):
#     ''' Save predictions to specified file '''
#     with open(file, 'w') as fp:
#         writer = csv.writer(fp)
#         writer.writerow(['id', 'tested_positive'])
#         for i, p in enumerate(preds):
#             writer.writerow([i, p])
#
# model = My_Model(input_dim=x_train.shape[1]).to(device)
# model.load_state_dict(torch.load(config['save_path']))
# preds = predict(test_loader, model, device)
# save_pred(preds, 'pred.csv')
```

