NumPy 的 `numpy.random` 模块提供了多种随机数生成函数，用于生成不同分布的随机数。以下是 `numpy.random` 的主要函数分类及说明（基于 NumPy ≥1.17 的推荐 API，使用 `Generator` 类）：

------

### **1. 基础随机数生成**

| 函数                       | 说明                                                   |
| -------------------------- | ------------------------------------------------------ |
| `random()`                 | 生成 [0.0, 1.0) 之间的均匀分布浮点数                   |
| `rand(d0, d1, ..., dn)`    | 生成形状为 `(d0, d1, ..., dn)` 的均匀分布数组（[0,1)） |
| `randn(d0, d1, ..., dn)`   | 生成标准正态分布（均值为0，方差为1）的数组             |
| `randint(low, high, size)` | 生成 `[low, high)` 范围内的随机整数                    |
| `choice(a, size, p)`       | 从数组 `a` 中按概率 `p` 随机选择元素                   |
| `bytes(length)`            | 生成随机字节                                           |

------

### **2. 概率分布函数**

#### **(1) 连续分布**

| 函数                           | 说明                                          |
| ------------------------------ | --------------------------------------------- |
| `uniform(low, high, size)`     | 从均匀分布（`[low, high)`）随机采样一个浮点数 |
| `normal(loc, scale, size)`     | 正态分布（均值 `loc`，标准差 `scale`）        |
| `beta(a, b, size)`             | Beta 分布                                     |
| `gamma(shape, scale, size)`    | Gamma 分布                                    |
| `exponential(scale, size)`     | 指数分布                                      |
| `chisquare(df, size)`          | 卡方分布                                      |
| `lognormal(mean, sigma, size)` | 对数正态分布                                  |

#### **(2) 离散分布**

| 函数                                         | 说明       |
| -------------------------------------------- | ---------- |
| `binomial(n, p, size)`                       | 二项分布   |
| `poisson(lam, size)`                         | 泊松分布   |
| `geometric(p, size)`                         | 几何分布   |
| `hypergeometric(ngood, nbad, nsample, size)` | 超几何分布 |

------

### **3. 随机序列操作**

| 函数             | 说明                             |
| ---------------- | -------------------------------- |
| `shuffle(x)`     | 原地打乱序列顺序                 |
| `permutation(x)` | 返回打乱后的副本（不修改原数组） |
| `seed(seed)`     | 设置随机种子（确保结果可复现）   |

------

### **4. 高级随机数生成（推荐使用 `Generator` 类）**

NumPy ≥1.17 推荐通过 `Generator` 类生成随机数（更高效、更清晰）：

```python
from numpy.random import Generator, PCG64

rng = Generator(PCG64())  # 使用PCG64算法初始化生成器
rng.random()              # 替代旧版 random()
rng.normal(0, 1)          # 替代旧版 normal()
```

#### **`Generator` 支持的所有分布**：

- `uniform`, `normal`, `beta`, `gamma`, `exponential`, `poisson`, `binomial` 等（与旧版类似，但接口更统一）。

------

### **5. 旧版 vs 新版（NumPy ≥1.17）**

| 旧版（已弃用）       | 新版（推荐）                   |
| -------------------- | ------------------------------ |
| `np.random.rand()`   | `rng.random()`                 |
| `np.random.normal()` | `rng.normal()`                 |
| `np.random.seed()`   | `rng = Generator(PCG64(seed))` |

------

### **示例代码**

```python
import numpy as np
from numpy.random import Generator, PCG64

# 新版（推荐）
rng = Generator(PCG64(123))  # 设置随机种子
print(rng.random(size=3))    # 均匀分布
print(rng.normal(0, 1, 3))   # 正态分布

# 旧版（仍可用但不推荐）
print(np.random.rand(3))     # 均匀分布
print(np.random.normal(0, 1, 3))
```

------

### **注意事项**

1. **随机种子**：使用 `seed` 或 `Generator(PCG64(seed))` 确保结果可复现。
2. **性能**：新版 `Generator` 比旧版更快且更可靠（如 PCG64 替代 Mersenne Twister）。
3. **并行安全**：新版 `Generator` 支持多线程安全。

如果需要具体分布的参数细节，可参考 NumPy 官方文档。