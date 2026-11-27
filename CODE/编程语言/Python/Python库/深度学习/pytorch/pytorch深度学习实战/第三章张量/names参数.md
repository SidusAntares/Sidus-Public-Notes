## 一、命名张量

==目前仍是实验性特性==

张量的工厂函数（如tensor()和rand()函数）有一个names参数

```py
import torch
img = torch.tensor([1, 1], names=['channels']) 
img_t = torch.tensor([1, 1], names=('channels',)) 
print(img.names) 
# 输出('channels',)
```

## 二、refine_names()方法

已有一个张量并想要为其添加名称但不改变现有的名称，可调用refine_names()方法

###  `refine_names()`

- **功能**：为张量的**未命名维度**添加名称，或**细化已命名维度的名称**（不能修改已命名的维度）。

- 行为：

  - 若维度未命名（`None`），可赋予新名称。
  - 若维度已命名，**必须保持原名**，否则会报错（确保名称一致性）。
  - 支持使用 `...` 匹配任意数量的未命名维度（类似通配符）。

- **适用场景**：为张量的前导或中间未命名维度添加语义化名称，使代码更易读。

- 示例：

  ```py
  import torch
  x = torch.randn(2, 3, 4)  # 未命名张量
  x = x.refine_names('batch', 'channels', 'height')  # 为所有维度命名
  print(x.names)  # 输出：('batch', 'channels', 'height')
  ```

==省略号(...)可以省略任意数量的维度==

## 三、rename()方法

### . `rename()`

- **功能**：**重命名已命名的维度**，或**删除维度名称**（通过传入 `None`）。

- 行为：

  - 可以通过**位置参数**或**关键字参数**指定新名称。
  - 允许修改已命名维度的名称（与 `refine_names()` 不同）。
  - 传入 `None` 可删除对应维度的名称。

- **适用场景**：修改现有维度的名称（如调整命名风格），或删除不需要的名称。

- 示例：

  ```py
  x = torch.randn(2, 3, 4, names=('B', 'C', 'H'))
  x = x.rename(B='batch', C='channels')  # 重命名部分维度
  print(x.names)  # 输出：('batch', 'channels', 'H')
  
  x = x.rename(None)  # 删除所有名称
  print(x.names)  # 输出：(None, None, None)
  ```

==删除操作==

```py
import torch
img_t = torch.randn(3, 5, 5) # shape [channels, rows, columns]
img_named =  img_t.refine_names(..., 'channels', 'rows', 'columns')
img=img_named.rename(None)
print(img.names)
# out:(None, None, None)
img=img_named.rename(...,None)
print(img.names)
# out:('channels', 'rows', None)
```

### **核心区别总结**

| **特性**         | `refine_names()`             | `rename()`                     |
| ---------------- | ---------------------------- | ------------------------------ |
| **修改对象**     | 仅**未命名维度**（添加名称） | **已命名维度**（重命名或删除） |
| **名称修改规则** | 不能修改已命名维度的名称     | 可以修改已命名维度的名称       |
| **是否支持删除** | 不支持（仅添加名称）         | 支持（通过 `None` 删除名称）   |
| **典型场景**     | 为未命名维度补全语义化名称   | 调整现有维度的命名或删除名称   |

## 四、命名维度

接受维度参数的函数如sum（），也接受命名维度

```py
import torch
img_t = torch.randn(3, 5, 5) # shape [channels, rows, columns]
img_named =  img_t.refine_names(..., 'channels', 'rows', 'columns')
weights_named = torch.tensor([0.2126, 0.7152, 0.0722], names=['channels'])
weights_aligned = weights_named.align_as(img_named)
gray_named = (img_named * weights_aligned).sum('channels')
print(gray_named.shape, gray_named.names)
# out:(torch.Size([5, 5]), ('rows', 'columns'))
```

