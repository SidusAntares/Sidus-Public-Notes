# Matplotlib 的 `pyplot` 模块详解：快速绘图的“瑞士军刀”

## 一、`pyplot` 是什么？

`pyplot` 是 Matplotlib 库中**最常用的子模块**（通常通过 `import matplotlib.pyplot as plt` 导入），它提供了一套**类似 MATLAB 的简洁函数接口**，专门用于快速创建和操作图表（如折线图、散点图、柱状图等）。

> **核心定位**：
>
> - **“高层封装”**：隐藏底层细节（如 Figure、Axes 对象的显式创建），用一行代码完成绘图、添加标签、显示图例等操作。
> - **“交互式”**：适合快速探索数据、绘制草图或生成简单图表。
> - **“非面向对象”**：与 Matplotlib 的面向对象 API（直接操作 `Figure` 和 `Axes` 对象）互补，初学者通常从 `pyplot` 入门。

------

## 二、`pyplot` 的核心功能与常用函数

### 1. **基础绘图函数（绘制图表）**

这些函数直接在当前活动的 `Axes`（子图）上绘制图形，若当前无 `Axes` 会自动创建。

| 函数                     | 用途                            | 示例                                               | 关键参数                                         |
| ------------------------ | ------------------------------- | -------------------------------------------------- | ------------------------------------------------ |
| **`plot(x, y)`**         | 绘制折线图/散点图（默认连接线） | `plt.plot(x, y, 'r--')`                            | `x`, `y`（数据），`color`, `linestyle`, `marker` |
| **`scatter(x, y)`**      | 绘制散点图（无连接线）          | `plt.scatter(x, y, c=colors, s=sizes)`             | `c`（颜色），`s`（大小），`alpha`（透明度）      |
| **`bar(x, height)`**     | 绘制柱状图                      | `plt.bar(categories, values)`                      | `width`（柱宽），`edgecolor`（边框）             |
| **`hist(data, bins)`**   | 绘制直方图                      | `plt.hist(data, bins=30, density=True)`            | `bins`（分箱数），`alpha`（透明度）              |
| **`pie(sizes, labels)`** | 绘制饼图                        | `plt.pie(sizes, labels=labels, autopct='%1.1f%%')` | `explode`（突出部分），`shadow`（阴影）          |
| **`imshow(X)`**          | 显示图像/矩阵                   | `plt.imshow(image_data, cmap='gray')`              | `cmap`, `vmin/vmax`, `origin`                    |

------

### 2. **图表装饰函数（美化图表）**

用于添加标签、标题、图例、网格等元素，提升图表可读性。

| 函数                        | 用途          | 示例                                      | 关键参数                                                     |
| --------------------------- | ------------- | ----------------------------------------- | ------------------------------------------------------------ |
| **`xlabel(text)`**          | 设置 X 轴标签 | `plt.xlabel('Time (s)')`                  | `fontsize`, `color`                                          |
| **`ylabel(text)`**          | 设置 Y 轴标签 | `plt.ylabel('Amplitude')`                 |                                                              |
| **`title(text)`**           | 设置图表标题  | `plt.title('Signal Plot')`                | `fontweight`, `pad`（标题与图的间距）                        |
| **`legend()`**              | 显示图例      | `plt.legend(['Line 1', 'Line 2'])`        | `loc`（位置，如 `'upper right'`），`frameon`（是否显示边框） |
| **`grid(b)`**               | 显示/隐藏网格 | `plt.grid(True, linestyle=':')`           | `alpha`（透明度），`axis`（'x'/'y'/'both'）                  |
| **`xlim(min, max)`**        | 设置 X 轴范围 | `plt.xlim(0, 10)`                         |                                                              |
| **`ylim(min, max)`**        | 设置 Y 轴范围 | `plt.ylim(-1, 1)`                         |                                                              |
| **`xticks(ticks, labels)`** | 设置 X 轴刻度 | `plt.xticks([0, 5, 10], ['A', 'B', 'C'])` |                                                              |
| **`yticks(ticks, labels)`** | 设置 Y 轴刻度 | 同上                                      |                                                              |

------

### 3. **画布与子图管理（Figure & Axes）**

虽然 `pyplot` 隐式管理 `Figure` 和 `Axes`，但仍可通过函数显式控制。

| 函数                               | 用途                    | 示例                            | 关键参数                                      |
| ---------------------------------- | ----------------------- | ------------------------------- | --------------------------------------------- |
| **`figure(figsize, dpi)`**         | 创建新画布              | `plt.figure(figsize=(8, 4))`    | `figsize`（宽高英寸），`dpi`（分辨率）        |
| **`subplots(nrows, ncols)`**       | 创建画布+多子图（推荐） | `fig, axs = plt.subplots(2, 1)` | 返回 `Figure` 和 `Axes` 数组                  |
| **`subplot(nrows, ncols, index)`** | 在画布中添加单个子图    | `plt.subplot(2, 1, 1)`          | 按行优先顺序编号（如 2 行 1 列的第 1 个子图） |

> **注意**：`plt.subplots()` 是更灵活的子图创建方式（推荐），而 `plt.subplot()` 是传统方法。

------

### 4. **显示与保存（输出图表）**

| 函数                              | 用途           | 示例                               | 关键参数                                                     |
| --------------------------------- | -------------- | ---------------------------------- | ------------------------------------------------------------ |
| **`show()`**                      | 显示所有图表   | `plt.show()`                       | 阻塞程序，直到关闭图表窗口                                   |
| **`savefig(filename, dpi, ...)`** | 保存图表为文件 | `plt.savefig('plot.png', dpi=300)` | `dpi`（分辨率），`bbox_inches='tight'`（裁剪空白），`format`（通过扩展名指定） |

------

## 三、`pyplot` 的典型使用流程

### 1. **基础示例：绘制折线图**

```
import matplotlib.pyplot as plt
import numpy as np

# 生成数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 绘制折线图（隐式创建 Figure 和 Axes）
plt.plot(x, y, color='blue', linestyle='-', linewidth=2, label='sin(x)')
plt.xlabel('X (radians)')          # X 轴标签
plt.ylabel('Y (amplitude)')         # Y 轴标签
plt.title('Sine Wave Plot')         # 图表标题
plt.legend()                        # 显示图例
plt.grid(True, linestyle=':')       # 显示网格（虚线）
plt.show()                          # 显示图表
```

### 2. **多子图示例：对比不同函数**

```
# 创建 1 行 2 列的子图布局
plt.figure(figsize=(10, 4))

# 第一个子图：sin(x)
plt.subplot(1, 2, 1)  # 1 行 2 列，第 1 个子图
plt.plot(x, np.sin(x), 'r-')
plt.title('sin(x)')
plt.grid(True)

# 第二个子图：cos(x)
plt.subplot(1, 2, 2)  # 1 行 2 列，第 2 个子图
plt.plot(x, np.cos(x), 'g--')
plt.title('cos(x)')
plt.grid(True)

plt.tight_layout()  # 自动调整子图间距（避免标签重叠）
plt.show()
```

### 3. **隐式与显式管理 Figure/Axes**

- 隐式（`pyplot` 默认方式）：函数直接操作当前活动的 Axes（通过 plt.gca() 获取）。

  ```
  plt.plot(x, y)       # 在当前 Axes 上画图
  plt.title('Title')   # 在当前 Axes 上加标题
  ```

- 显式（推荐复杂场景）：通过 plt.subplots() 获取 Figure 和 Axes 对象，精准控制。

  ```
  fig, ax = plt.subplots()  # 创建 1 个 Axes
  ax.plot(x, y)             # 通过 ax 对象操作
  ax.set_title('Title')     # 更清晰的 API
  ```

------

## 四、`pyplot` 的优缺点

### 优点

✅ **简单易用**：一行代码完成绘图（如 `plt.plot(x, y)`），适合快速验证数据。
 ✅ ​**交互式调试**​：在 Jupyter Notebook 中直接显示图表，无需额外配置。
 ✅ ​**兼容 MATLAB 语法**​：熟悉 MATLAB 的用户可无缝迁移。

### 缺点

❌ **隐式管理对象**：函数内部自动创建/切换 `Figure` 和 `Axes`，复杂图表时逻辑不清晰（如多子图场景）。
 ❌ ​**灵活性受限**​：高级定制（如共享坐标轴、复杂布局）推荐使用面向对象 API（直接操作 `Figure`/`Axes`）。

------

## 五、`pyplot` 与面向对象 API 的对比

| 特性         | `pyplot`（函数式）              | 面向对象 API（`Figure`/`Axes`）                       |
| ------------ | ------------------------------- | ----------------------------------------------------- |
| **代码风格** | 函数调用（如 `plt.plot(x, y)`） | 对象方法（如 `ax.plot(x, y)`）                        |
| **对象管理** | 隐式（自动创建/切换）           | 显式（手动创建 `Figure` 和 `Axes`）                   |
| **适用场景** | 快速绘图、简单图表              | 复杂图表、多子图、精准控制                            |
| **示例**     | `plt.plot(x, y); plt.show()`    | `fig, ax = plt.subplots(); ax.plot(x, y); plt.show()` |

> **建议**：初学者从 `pyplot` 入门，熟悉后逐步过渡到面向对象 API（尤其是处理复杂可视化时）。

------

## 六、总结：`pyplot` 的核心价值

- **一句话定位**：`pyplot` 是 Matplotlib 的“快速绘图工具包”，通过简洁函数实现从数据到图表的快速转换。
- **核心优势**：低学习成本、高开发效率，适合数据探索、草图绘制和简单可视化需求。
- **扩展能力**：与面向对象 API 互补，复杂场景可结合两者使用（如用 `pyplot` 快速创建画布，再用 `Axes` 方法精细调整）。

通过掌握 `pyplot`，你可以用最少的代码生成专业级的图表！ 📊✨