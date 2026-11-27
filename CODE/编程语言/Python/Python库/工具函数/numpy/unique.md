### **NumPy `unique()` 函数详解**

`numpy.unique()` 是 **NumPy** 提供的一个非常实用的函数，用于**找出数组中的唯一值（去重）**，并可以**统计每个唯一值的出现次数**、**返回排序后的唯一值**、**返回唯一值的索引**等。

它常用于：

- **数据去重**（类似 Python 的 `set`，但返回 NumPy 数组）
- **统计元素出现频率**
- **查找数组中的唯一类别**（如分类数据）
- **数据预处理**（如机器学习中的特征工程）

------

## **1. 基本语法**

```
import numpy as np

# 基本用法
unique_values = np.unique(ar, return_index=False, return_inverse=False, return_counts=False, axis=None)
```

### **主要参数**

| 参数                 | 说明                                                | 默认值               | 示例                     |
| -------------------- | --------------------------------------------------- | -------------------- | ------------------------ |
| **`ar`**             | 输入数组（可以是任意维度的 NumPy 数组）             | **必需**             | `np.array([1, 2, 2, 3])` |
| **`return_index`**   | 是否返回 **唯一值第一次出现的索引**                 | `False`              | `return_index=True`      |
| **`return_inverse`** | 是否返回 **原始数组中每个元素在唯一值数组中的索引** | `False`              | `return_inverse=True`    |
| **`return_counts`**  | 是否返回 **每个唯一值的出现次数**                   | `False`              | `return_counts=True`     |
| **`axis`**           | 沿哪个轴去重（适用于多维数组）                      | `None`（展平后去重） | `axis=0`（按行去重）     |

### **返回值**

- **默认（不加任何参数）**：返回 **去重后的唯一值数组（排序后）**。
- **如果 `return_index=True`**：返回 `(unique_values, indices)`，其中 `indices` 是唯一值第一次出现的索引。
- **如果 `return_inverse=True`**：返回 `(unique_values, inverse_indices)`，其中 `inverse_indices` 是原始数组中每个元素在 `unique_values` 中的索引。
- **如果 `return_counts=True`**：返回 `(unique_values, counts)`，其中 `counts` 是每个唯一值的出现次数。
- **如果多个参数为 `True`**：返回多个数组，如 `(unique_values, indices, inverse_indices, counts)`。

------

## **2. 常用用法示例**

### **(1) 基本用法：去重（返回唯一值）**

```
import numpy as np

arr = np.array([1, 2, 2, 3, 3, 3])
unique_values = np.unique(arr)

print(unique_values)  # 输出：[1 2 3]（自动排序）
```

**说明**：

- 默认情况下，`np.unique()` 会 **去重并排序**，返回一个 **新的 NumPy 数组**。

------

### **(2) 统计每个唯一值的出现次数（`return_counts=True`）**

```
import numpy as np

arr = np.array([1, 2, 2, 3, 3, 3])
unique_values, counts = np.unique(arr, return_counts=True)

print("唯一值:", unique_values)  # [1 2 3]
print("出现次数:", counts)      # [1 2 3]
```

**输出**：

```
唯一值: [1 2 3]
出现次数: [1 2 3]
```

**说明**：

- ```
  return_counts=True
  ```

   会返回一个 

  元组 `(unique_values, counts)`

  ，其中：

  - `unique_values` 是去重后的唯一值（排序后）。
  - `counts` 是每个唯一值在原数组中的出现次数。

🔥 **这常用于统计频率，类似于 `collections.Counter` 或 `pandas.value_counts()`。**

------

### **(3) 获取唯一值第一次出现的索引（`return_index=True`）**

```
import numpy as np

arr = np.array([1, 2, 2, 3, 3, 3])
unique_values, indices = np.unique(arr, return_index=True)

print("唯一值:", unique_values)  # [1 2 3]
print("首次出现索引:", indices)  # [0 1 3]
```

**输出**：

```
唯一值: [1 2 3]
首次出现索引: [0 1 3]
```

**说明**：

- ```
  return_index=True
  ```

   返回 

  ```
  (unique_values, indices)
  ```

  ，其中：

  - `indices` 是 **每个唯一值在原数组中第一次出现的索引**。
  - 例如：
    - `1` 第一次出现在索引 `0`。
    - `2` 第一次出现在索引 `1`。
    - `3` 第一次出现在索引 `3`。

------

### **(4) 获取原始数组中每个元素在唯一值数组中的索引（`return_inverse=True`）**

```
import numpy as np

arr = np.array([1, 2, 2, 3, 3, 3])
unique_values, inverse_indices = np.unique(arr, return_inverse=True)

print("唯一值:", unique_values)          # [1 2 3]
print("逆索引:", inverse_indices)        # [0 1 1 2 2 2]
```

**输出**：

```
唯一值: [1 2 3]
逆索引: [0 1 1 2 2 2]
```

**说明**：

- ```
  return_inverse=True
  ```

   返回 

  ```
  (unique_values, inverse_indices)
  ```

  ，其中：

  - `inverse_indices` 是 **原数组中每个元素在 `unique_values` 中的索引**。
  - 例如：
    - `arr[0] = 1` → `unique_values[0] = 1` → `inverse_indices[0] = 0`
    - `arr[1] = 2` → `unique_values[1] = 2` → `inverse_indices[1] = 1`
    - `arr[2] = 2` → `unique_values[1] = 2` → `inverse_indices[2] = 1`
    - `arr[3] = 3` → `unique_values[2] = 3` → `inverse_indices[3] = 2`
    - 以此类推。

🔥 **这个功能可以用来 **还原原始数组**：

```
reconstructed_arr = unique_values[inverse_indices]
print(reconstructed_arr)  # [1 2 2 3 3 3]（和原数组一样）
```

------

### **(5) 多维数组去重（`axis` 参数）**

`np.unique()` 也可以用于 **多维数组**，通过 `axis` 参数指定沿哪个轴去重。

#### **示例：二维数组按行去重**

```
import numpy as np

arr = np.array([[1, 2], [1, 2], [3, 4]])
unique_rows = np.unique(arr, axis=0)  # 按行去重

print(unique_rows)
```

**输出**：

```
[[1 2]
 [3 4]]
```

**说明**：

- `axis=0` 表示 **按行去重**，即 **相同的行只保留一个**。
- 如果 `axis=1`，则是 **按列去重**（较少用）。

------

## **3. 总结**

| 功能                        | 方法                                  | 示例                               |
| --------------------------- | ------------------------------------- | ---------------------------------- |
| **基本去重（排序后）**      | `np.unique(arr)`                      | `[1, 2, 3]`（输入 `[1, 2, 2, 3]`） |
| **统计出现次数**            | `np.unique(arr, return_counts=True)`  | `(unique_values, counts)`          |
| **获取首次出现索引**        | `np.unique(arr, return_index=True)`   | `(unique_values, indices)`         |
| **获取逆索引（还原数组）**  | `np.unique(arr, return_inverse=True)` | `(unique_values, inverse_indices)` |
| **多维数组去重（按行/列）** | `np.unique(arr, axis=0)`              | 按行去重                           |

### **推荐用法**

✅ **统计频率（类似 `value_counts`）**：

```
unique_values, counts = np.unique(arr, return_counts=True)
count_dict = dict(zip(unique_values, counts))  # 转成字典
```

✅ **数据去重（类似 `set` 但返回 NumPy 数组）**：

```
unique_values = np.unique(arr)  # 自动排序
```

✅ **还原原始数组（`return_inverse`）**：

```
reconstructed_arr = unique_values[inverse_indices]
```

------

### **对比 Python 内置方法**

| 方法                               | 特点                                                    |
| ---------------------------------- | ------------------------------------------------------- |
| **`np.unique()`**                  | **NumPy 原生方法，适用于数组，支持多维、统计、索引等**  |
| **`list(set(arr))`**               | Python 内置方法，但 **不保证顺序，不适用于 NumPy 数组** |
| **`pandas.Series.value_counts()`** | 适用于 Pandas，功能类似 `return_counts=True`            |

------

### **结论**

`numpy.unique()` 是 **NumPy 中最强大的去重和统计工具之一**，适用于：

- **数据清洗**
- **统计分析**
- **机器学习特征工程**
- **多维数组处理**

🔥 **推荐优先使用 `return_counts=True` 来统计频率，比手动遍历或 `collections.Counter` 更快！** 🚀