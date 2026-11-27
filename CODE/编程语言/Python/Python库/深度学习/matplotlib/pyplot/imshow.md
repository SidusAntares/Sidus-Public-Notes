在 Matplotlib 中，`imshow()` 是一个非常重要的函数，用于**显示图像数据**，通常用于展示：

- 普通的图片（如 JPG、PNG 等）
- 二维数组（比如灰度图）
- 三维数组（比如 RGB 或 RGBA 彩色图像）
- 任何可以被解释为“图像”的 2D 或 3D NumPy 数组

它经常用在**图像处理、计算机视觉、科学可视化、深度学习（如显示模型输入/输出图像）**等任务中。

------

## 🧠 一、`imshow()` 的基本语法

```
matplotlib.pyplot.imshow(X, cmap=None, norm=None, aspect=None, interpolation=None,
                        alpha=None, vmin=None, vmax=None, origin=None, extent=None,
                        shape=None, filternorm=1, filterrad=4.0, imlim=None,
                        resample=None, url=None, *, data=None, **kwargs)
```

别被这么多参数吓到 😅，**大多数时候你只需要掌握几个最常用的参数**即可。

------

## ✅ 二、最常用的基本用法

### 1. 显示一张图片（比如 PNG、JPG）

```
import matplotlib.pyplot as plt

# 读取一张图片
img = plt.imread('example.jpg')  # 返回的是 NumPy 数组

# 显示这张图片
plt.imshow(img)
plt.axis('off')  # 可选：不显示坐标轴
plt.show()
```

🔍 说明：

- `plt.imread()` 读取图片，返回的是一个 NumPy 数组，通常是 shape 为 `(height, width, 3)` 或 `(height, width, 4)` 的 RGB/RGBA 图像。
- `imshow()` 直接将其显示为图像。

------

### 2. 显示一个 NumPy 二维数组（灰度图）

假设你有一个二维数组，表示灰度图像（比如热力图、矩阵、深度图等）：

```
import numpy as np
import matplotlib.pyplot as plt

# 创建一个 10x10 的随机灰度图，值在 0~1 之间
data = np.random.rand(10, 10)

# 显示灰度图
plt.imshow(data, cmap='gray')  # cmap='gray' 表示使用灰度颜色映射
plt.colorbar()  # 可选：显示颜色条，表示数值与颜色的对应关系
plt.title("随机灰度图")
plt.show()
```

🔍 说明：

- 如果你的数组是 **2D** 的，`imshow` 会将其视为**灰度图像**。
- `cmap='gray'` 指定使用灰度颜色映射（也可以换成其他颜色，如 `'viridis'`, `'hot'` 等）。
- 如果数组的值不在 `[0, 1]` 范围内，`imshow` 会根据最大最小值自动拉伸映射到颜色。

------

## 🎛️ 三、常用参数详解

| 参数              | 说明                                                         | 常用值/示例                                |
| ----------------- | ------------------------------------------------------------ | ------------------------------------------ |
| **X**             | 要显示的图像数据，通常是 2D（灰度）或 3D（RGB）的 NumPy 数组 | `data`, `img`                              |
| **cmap**          | 颜色映射（colormap），用于将数值映射为颜色，仅对 2D 数据有效 | `'gray'`, `'viridis'`, `'hot'`, `'plasma'` |
| **vmin, vmax**    | 指定数据的最小值和最大值，用于颜色映射的归一化               | `vmin=0, vmax=1`                           |
| **interpolation** | 插值方式，控制图像缩放时的平滑效果                           | `'nearest'`, `'bilinear'`, `'bicubic'`     |
| **origin**        | 图像原点的位置，`'upper'` 或 `'lower'`，决定 (0,0) 在左上角还是左下角 | `'upper'`（MATLAB风格），`'lower'`（常用） |
| **aspect**        | 控制图像的宽高比，`'auto'`, `'equal'`                        | `'auto'`（自适应），`'equal'`（保持比例）  |
| **alpha**         | 透明度                                                       | `0.5`（半透明）                            |
| **extent**        | 指定图像在坐标轴上的范围，格式为 `[xmin, xmax, ymin, ymax]`  | `extent=[0, 10, 0, 20]`                    |

------

## 🖼️ 四、实用示例

### 示例 1：显示随机灰度图（2D 数组）

```
import numpy as np
import matplotlib.pyplot as plt

data = np.random.rand(15, 15)  # 15x15 的随机数，模拟灰度图
plt.imshow(data, cmap='gray', interpolation='nearest')
plt.colorbar(label='像素值')
plt.title("随机灰度图像")
plt.show()
```

------

### 示例 2：显示 RGB 图像（3D 数组）

```
import matplotlib.pyplot as plt

# 假设 img 是一个 (height, width, 3) 的 NumPy 数组，值在 0~1 或 0~255
# 你可以用 plt.imread() 读取一张图片
img = plt.imread('example.jpg')  # shape: (H, W, 3) 或 (H, W, 4)

plt.imshow(img)  # 直接显示彩色图
plt.axis('off')
plt.title("RGB 彩色图像")
plt.show()
```

🔒 注意：

- 如果你的 RGB 数据是 `uint8` 类型（0~255），`imshow` 会自动识别并正确显示。
- 如果是 `float` 类型，通常应该是 `0.0 ~ 1.0`，否则颜色可能不正确。

------

### 示例 3：显示二维矩阵并自定义颜色条

```
import numpy as np
import matplotlib.pyplot as plt

# 模拟一个 2D 矩阵，比如热度图
matrix = np.random.rand(8, 8)

plt.imshow(matrix, cmap='hot', interpolation='nearest')
plt.colorbar(label='数值')
plt.title("热度图示例 (Hot colormap)")
plt.show()
```

🎨 常用 `cmap` 颜色映射有：

- `'gray'`：灰度
- `'viridis'`：蓝-绿-黄（推荐科学绘图）
- `'plasma'`, `'inferno'`, `'magma'`
- `'hot'`：黑-红-黄-白
- `'cool'`, `'jet'`（谨慎使用，jet 不均匀且误导性强）

------

### 示例 4：控制坐标轴原点（origin）

默认情况下，`imshow` 的原点 `(0,0)` 在**左上角**，类似于图像坐标。但如果你希望原点在左下角（类似数学坐标系），可以设置：

```
plt.imshow(data, origin='lower')  # 原点在左下角
```

------

### 示例 5：设置显示范围（extent）和坐标轴

```
import numpy as np
import matplotlib.pyplot as plt

data = np.random.rand(10, 10)

plt.imshow(data, extent=[0, 100, 0, 200], origin='lower', cmap='viridis')
plt.colorbar()
plt.xlabel("X 轴 (单位：米)")
plt.ylabel("Y 轴 (单位：米)")
plt.title("带坐标轴范围的图像")
plt.show()
```

🔍 说明：

- `extent=[xmin, xmax, ymin, ymax]`：定义图像对应的实际坐标范围。
- 配合 `xlabel` / `ylabel` 可以给图像赋予物理意义。

------

## 🧠 五、总结：imshow 常用功能速查

| 功能                       | 用法/参数                                                    |
| -------------------------- | ------------------------------------------------------------ |
| **显示图片文件**           | `plt.imshow(plt.imread('img.jpg'))`                          |
| **显示 2D 数组（灰度图）** | `plt.imshow(data, cmap='gray')`                              |
| **显示 3D 数组（RGB）**    | `plt.imshow(rgb_array)`，形状为 (H, W, 3)                    |
| **设置颜色映射**           | `cmap='viridis'`, `'gray'`, `'hot'` 等                       |
| **显示颜色条**             | `plt.colorbar()`                                             |
| **控制插值方式**           | `interpolation='nearest'`, `'bilinear'`                      |
| **控制坐标原点**           | `origin='upper'`（默认，左上角），`origin='lower'`（左下角） |
| **设置显示范围**           | `extent=[xmin, xmax, ymin, ymax]`                            |
| **控制透明度**             | `alpha=0.5`                                                  |
| **限制颜色范围**           | `vmin=0, vmax=1`                                             |

------

## 🛠️ 六、推荐实践

- **显示模型输出/特征图**：通常为 2D 或 3D 数组，用 `imshow(..., cmap='gray')` 很常见。
- **显示原始图片**：用 `plt.imread()` + `imshow()`，简单直接。
- **科学可视化（如热力图、矩阵）**：结合 `cmap` 和 `colorbar`，用 `imshow` 展示矩阵数据非常直观。
- **高分辨率保存图像**：配合 `plt.savefig(..., dpi=300)` 使用。

------

## ❓ 常见问题

### ❓ 为什么我的数组显示颜色不对？

- 检查数据类型：

  - 如果是 `uint8`（如 0~255），无需处理。
  - 如果是 `float`，通常应该是 `0.0 ~ 1.0`，否则颜色可能全白/全黑或异常。

- 如果你的 float 数据范围不是 [0, 1]，可以手动归一化：

  ```
  data_normalized = (data - data.min()) / (data.max() - data.min())
  plt.imshow(data_normalized, cmap='viridis')
  ```

------

### ❓ 如何显示多张图？

可以使用 `plt.subplot()` 或 `plt.subplots()` 来在一个画布上显示多张 `imshow` 图。

