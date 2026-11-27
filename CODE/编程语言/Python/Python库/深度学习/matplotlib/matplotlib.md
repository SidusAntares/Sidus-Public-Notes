# Matplotlib库核心函数与绘图功能详解

## 一、Matplotlib简介

**Matplotlib** 是Python中最流行的数据可视化库，提供类似MATLAB的绘图接口，支持生成高质量的静态、动态和交互式图表（如折线图、散点图、柱状图、等高线图等）。其核心模块是 `pyplot`（通常导入为 `plt`），封装了大多数常用绘图函数，适合快速构建图表。

> **核心特点**：
>
> - 支持多种图表类型（2D/3D）；
> - 可自定义坐标轴、标签、图例、颜色、样式等；
> - 与NumPy、Pandas无缝集成；
> - 输出格式多样（PNG、PDF、SVG等）。

------

## 二、基础绘图流程与核心函数

### 1. **导入库与基础设置**

```
import matplotlib.pyplot as plt  # 标准导入方式
import numpy as np               # 通常配合NumPy生成数据

# 设置全局样式（可选）
plt.style.use('default')         # 可选样式：'ggplot', 'seaborn', 'bmh'等
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文（解决中文乱码）
plt.rcParams['axes.unicode_minus'] = False    # 显示负号
```

------

### 2. **创建画布与子图（Figure & Axes）**

#### (1) **`plt.figure()`**：创建新画布

```
fig = plt.figure(figsize=(8, 4), dpi=100, facecolor='white')  
# 参数：figsize=(宽,高)英寸，dpi=分辨率，facecolor=背景色
# 返回Figure对象（可后续添加Axes）
plt.show()  # 显示画布
```

- **用途**：显式创建一个空白画布（Figure），后续通过 `add_subplot` 添加子图。
- **关联对象**：`Figure` 是顶层容器，包含一个或多个 `Axes`（子图）。

#### (2) **`plt.subplots()`**（推荐）：创建画布+子图（一键生成）

```
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(6, 4))  # 1行1列子图（单图）
# 参数：nrows/ncols=子图行列数，figsize=画布尺寸
# 返回：fig（Figure对象），ax（Axes对象或数组）
```

- 多子图示例（2行2列）：

  ```
  fig, axs = plt.subplots(2, 2, figsize=(10, 8))  # 返回2x2的Axes数组
  axs[0,0].plot(x, y)  # 操作第1个子图
  plt.tight_layout()   # 自动调整子图间距（避免标签重叠）
  plt.show()
  ```

------

### 3. **基础绘图函数（Axes对象方法）**

#### (1) **`plot()`**：绘制折线图/散点图（默认连接线）

```
x = np.linspace(0, 10, 100)  
y = np.sin(x)  

ax.plot(x, y, color='red', linestyle='--', linewidth=2, marker='o', markersize=3, label='sin(x)')  
# 参数：  
#   x/y：数据（必须）；  
#   color：颜色（'red'/'#FF0000'/RGB元组）；  
#   linestyle：线型（'-'实线，'--'虚线，':'点线，'-.'点划线）；  
#   linewidth：线宽；  
#   marker：标记点（'o'圆圈，'s'方块，'^'三角等）；  
#   markersize：标记大小；  
#   label：图例标签（配合legend()使用）  
```

#### (2) **`scatter()`**：绘制散点图（无连接线）

```
x = np.random.rand(50)  
y = np.random.rand(50)  
colors = np.random.rand(50)  
sizes = 1000 * np.random.rand(50)  

ax.scatter(x, y, c=colors, s=sizes, alpha=0.6, cmap='viridis')  
# 参数：  
#   c：颜色（单值/数组，配合cmap使用）；  
#   s：点的大小（标量/数组）；  
#   alpha：透明度（0~1）；  
#   cmap：颜色映射（如'viridis', 'plasma'）  
```

#### (3) **`bar()`**：绘制柱状图

```
categories = ['A', 'B', 'C', 'D']  
values = [15, 20, 12, 8]  

ax.bar(categories, values, color='skyblue', width=0.6, edgecolor='black', alpha=0.8)  
# 参数：  
#   width：柱宽（默认0.8）；  
#   edgecolor：边框颜色；  
#   bottom：堆叠柱的起始高度（用于堆叠柱状图）  
```

#### (4) **`hist()`**：绘制直方图

```
data = np.random.normal(0, 1, 1000)  

ax.hist(data, bins=30, density=True, alpha=0.7, color='green', edgecolor='black')  
# 参数：  
#   bins：分箱数（整数/数组）；  
#   density：是否归一化为概率密度（True时y轴为概率）；  
#   edgecolor：柱边缘颜色  
```

#### (5) **`pie()`**：绘制饼图

```
sizes = [30, 25, 20, 25]  
labels = ['A', 'B', 'C', 'D']  
explode = (0, 0.1, 0, 0)  # 突出第2块  

ax.pie(sizes, labels=labels, explode=explode, autopct='%1.1f%%', shadow=True, startangle=90)  
# 参数：  
#   autopct：显示百分比格式；  
#   shadow：是否显示阴影；  
#   startangle：起始角度（0为右侧）  
```

------

### 4. **图表装饰与标注函数**

#### (1) **坐标轴与标题**

```
ax.set_xlabel('X轴标签', fontsize=12, color='blue')  # X轴标签  
ax.set_ylabel('Y轴标签', fontsize=12)                # Y轴标签  
ax.set_title('图表标题', fontsize=14, fontweight='bold')  # 主标题  
ax.set_xlim(0, 10)                                   # X轴范围  
ax.set_ylim(-1, 1)                                   # Y轴范围  
ax.grid(True, linestyle=':', alpha=0.5)              # 显示网格（虚线，半透明）  
```

#### (2) **图例（Legend）**

```
ax.plot(x, y1, label='曲线1')  
ax.plot(x, y2, label='曲线2')  
ax.legend(loc='upper right', frameon=True, fontsize=10)  # loc：位置（'best'/'upper left'等）  
```

#### (3) **文本与箭头标注**

```
ax.text(2, 0.5, '关键点', fontsize=12, color='red', ha='center')  # 在坐标(2,0.5)添加文本  
ax.annotate('峰值', xy=(np.pi/2, 1), xytext=(np.pi/2+1, 0.8),  
            arrowprops=dict(arrowstyle='->', color='orange'),  
            fontsize=10)  # 箭头标注（xy：目标点，xytext：文本位置）  
```

#### (4) **颜色条（Colorbar，仅适用于colormap图表）**

```
im = ax.scatter(x, y, c=values, cmap='viridis')  # 需返回散点对象  
plt.colorbar(im, ax=ax, label='数值')             # 添加颜色条并设置标签  
```

------

### 5. **显示与保存图表**

#### (1) **显示图表**

```
plt.show()  # 显示所有已创建的图表（阻塞式，直到关闭窗口）
```

#### (2) **保存图表**

```
plt.savefig('output.png', dpi=300, bbox_inches='tight', transparent=False)  
# 参数：  
#   dpi：保存分辨率；  
#   bbox_inches='tight'：裁剪多余空白；  
#   transparent：背景是否透明；  
#   format：通过扩展名指定（如'.pdf', '.svg'）  
```

> **注意**：`savefig()` 需在 `show()` 之前调用，否则可能保存空白图！

------

## 三、高级功能与常用技巧

### 1. **多子图布局**

- **plt.subplot()**（传统方式）：

  ```
  plt.subplot(2, 1, 1)  # 2行1列，第1个子图  
  plt.plot(x, y1)  
  plt.subplot(2, 1, 2)  # 2行1列，第2个子图  
  plt.plot(x, y2)  
  plt.show()  
  ```

- **`plt.subplots()`**（推荐）：如前文所述，更灵活且支持统一管理。

### 2. **双纵轴（共享X轴）**

```
fig, ax1 = plt.subplots()  
ax1.plot(x, y1, 'b-', label='数据1')  
ax1.set_ylabel('Y1轴', color='b')  

ax2 = ax1.twinx()  # 创建共享X轴的新Y轴  
ax2.plot(x, y2, 'r--', label='数据2')  
ax2.set_ylabel('Y2轴', color='r')  
```

### 3. **动态交互（简单示例）**

```
plt.ion()  # 开启交互模式（实时更新图表）  
for i in range(10):  
    plt.clf()  # 清空当前图表  
    plt.plot(x[:i], y[:i])  
    plt.pause(0.1)  # 暂停0.1秒  
plt.ioff()  # 关闭交互模式  
plt.show()  
```

------

## 四、总结：核心函数速查表

| 功能类别       | 关键函数/方法                                       | 说明                       |
| -------------- | --------------------------------------------------- | -------------------------- |
| **画布创建**   | `plt.figure()`, `plt.subplots()`                    | 创建空白画布或带子图的画布 |
| **基础绘图**   | `plot()`, `scatter()`, `bar()`, `hist()`, `pie()`   | 绘制各类图表               |
| **图表装饰**   | `set_xlabel()`, `set_title()`, `grid()`, `legend()` | 添加标签、标题、网格等     |
| **标注与文本** | `text()`, `annotate()`, `colorbar()`                | 文本标注与颜色条           |
| **显示保存**   | `plt.show()`, `plt.savefig()`                       | 显示图表与保存为文件       |

------

通过掌握这些核心函数，你可以快速构建从简单到复杂的可视化图表！ 📊✨
 （更多高级功能如3D绘图、动画、自定义样式等，可进一步探索Matplotlib官方文档。）