`numpy.isnan()` 是 NumPy 中用于**检测数组中哪些元素是 NaN（Not a Number）** 的函数。它在数据清洗、缺失值处理、科学计算等场景中非常常用。

---

## 一、基本功能

- **输入**：一个标量或任意形状的 NumPy 数组；
- **输出**：一个**布尔型数组**（`bool` dtype），形状与输入相同；
  - 元素为 `True` 表示对应位置是 `NaN`；
  - 元素为 `False` 表示不是 `NaN`（包括无穷大 `inf`、有限数、零等）。

> 🔍 注意：**只有 `NaN` 返回 `True`，`inf`（无穷大）不算 `NaN`！**

---

## 二、语法

```python
numpy.isnan(x, /, out=None, *, where=True, casting='same_kind', order='K', dtype=None, subok=True)
```

最常用形式：
```python
np.isnan(x)
```

---

## 三、使用示例

### ✅ 示例 1：基本用法

```python
import numpy as np

arr = np.array([1.0, np.nan, 3.5, -np.inf, np.inf, 0.0])
mask = np.isnan(arr)

print("原数组:", arr)
print("isNaN掩码:", mask)
```

**输出**：
```
原数组: [ 1.  nan 3.5 -inf  inf  0. ]
isNaN掩码: [False  True False False False False]
```

> 可见：`inf` 和 `-inf` **不是 NaN**，返回 `False`。

---

### ✅ 示例 2：配合布尔索引提取非 NaN 值

```python
data = np.array([1, 2, np.nan, 4, np.nan, 6])

# 找出非 NaN 的值
valid_data = data[~np.isnan(data)]
print(valid_data)  # [1. 2. 4. 6.]
```

> `~` 是按位取反，在布尔数组中表示“非”。

---

### ✅ 示例 3：统计 NaN 个数

```python
nan_count = np.sum(np.isnan(data))
print("NaN 个数:", nan_count)  # 2
```

因为 `True` 在数值运算中视为 `1`，`False` 视为 `0`。

---

### ✅ 示例 4：多维数组

```python
arr2d = np.array([[1, np.nan], [np.nan, 4]])
print(np.isnan(arr2d))
```

**输出**：
```
[[False  True]
 [ True False]]
```

---

## 四、重要特性

| 特性 | 说明 |
|------|------|
| **只识别 IEEE 754 标准的 NaN** | 如 `float('nan')`、`np.nan` |
| **不把 `None` 当作 NaN** | `np.isnan(None)` 会报错！ |
| **对整数数组安全** | 整数类型没有 NaN，结果全为 `False` |
| **可与 `np.isfinite()`、`np.isinf()` 配合使用** | 完整判断数值状态 |

### ❗ 注意：`None` 不是 `NaN`

```python
arr_with_none = np.array([1, None, 3])  # dtype 会变成 object
# np.isnan(arr_with_none)  # ❌ 报错：ufunc 'isnan' not supported for object dtype

# 正确做法：先转为 float
arr_float = arr_with_none.astype(float)  # None → nan
print(np.isnan(arr_float))  # [False  True False]
```

---

## 五、典型应用场景

### 1. **遥感/气象数据清洗**
```python
ndvi = np.array([...])  # 可能包含云污染导致的 NaN
clean_ndvi = ndvi[~np.isnan(ndvi)]
```

### 2. **机器学习特征预处理**
```python
X = np.array([[1, np.nan], [2, 3], [np.nan, 4]])
# 检查是否有缺失
if np.any(np.isnan(X)):
    print("存在缺失值！")
```

### 3. **安全计算（避免 NaN 传播）**
```python
def safe_mean(arr):
    return np.mean(arr[~np.isnan(arr)])
```

---

## 六、与其他函数对比

| 函数 | 作用 |
|------|------|
| `np.isnan(x)` | 判断是否为 **NaN** |
| `np.isinf(x)` | 判断是否为 **±inf** |
| `np.isfinite(x)` | 判断是否为**有限数**（即非 NaN 且非 inf）|
| `np.isneginf(x)` / `np.isposinf(x)` | 判断是否为负/正无穷 |

```python
x = np.array([np.nan, np.inf, -np.inf, 0, 1])

print("isnan:     ", np.isnan(x))      # [ True False False False False]
print("isinf:     ", np.isinf(x))      # [False  True  True False False]
print("isfinite:  ", np.isfinite(x))   # [False False False  True  True]
```

---

## 七、总结

✅ `np.isnan()` 是**检测 NaN 的标准工具**；  
✅ 返回**同形布尔数组**，便于布尔索引和掩码操作；  
✅ **不识别 `None`**，处理含 `None` 数据需先转为浮点型；  
✅ **`inf` 不是 NaN**，需用 `np.isinf()` 单独判断。

> 💡 **记住**：在科学计算中，**NaN 表示“缺失”或“未定义”**，而 **inf 表示“无穷大”**，二者语义不同，处理方式也不同。