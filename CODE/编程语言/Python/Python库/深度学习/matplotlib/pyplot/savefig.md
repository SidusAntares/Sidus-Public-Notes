在 Matplotlib 中，`savefig` 是一个非常重要的函数，用于将当前的图形（Figure）**保存为图片文件**，比如 PNG、PDF、SVG 等格式。

------

## 🧠 一、`savefig` 的基本用法

### 📍 函数原型：

```
matplotlib.pyplot.savefig(fname, dpi=None, facecolor='w', edgecolor='w',
                          orientation='portrait', papertype=None, format=None,
                          transparent=False, bbox_inches=None, pad_inches=0.1,
                          frameon=None, metadata=None)
```

不过你通常只需要记住最常用的几个参数即可，完整参数可以参考官方文档。

------

## ✅ 二、最常用、最简单的用法

### 1. 保存当前 Figure 为图片

```
import matplotlib.pyplot as plt

# 画一个简单的图
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("示例图像")

# 保存为图片文件
plt.savefig("my_plot.png")  # 保存为 PNG 格式
```

🔒 **说明：**

- `my_plot.png` 是保存的文件名，你可以改为任意你想要的路径和文件名，比如 `"output/figure1.pdf"`。
- 默认情况下，`savefig` 会保存当前的 `Figure`（即你最近一次用 `plt.figure()` 或直接绘图产生的图）。

------

## 🎛️ 三、常用参数详解

| 参数                      | 说明                                                         | 示例/推荐值                                 |
| ------------------------- | ------------------------------------------------------------ | ------------------------------------------- |
| **fname**                 | 文件名或路径，决定保存的位置和格式（根据扩展名自动推断格式） | `"plot.png"`, `"output/figure.pdf"`         |
| **dpi**                   | 图像分辨率（每英寸点数），影响清晰度，尤其对位图（如 PNG）重要 | `dpi=300`（高质量打印或发表）               |
| **format**                | 指定保存的格式，如 `'png'`, `'pdf'`, `'svg'`, `'jpg'` 等     | `format='pdf'`（也可通过 fname 扩展名推断） |
| **bbox_inches**           | 控制保存的图像区域，常用 `'tight'` 去掉多余空白              | `bbox_inches='tight'`                       |
| **pad_inches**            | 当使用 `bbox_inches='tight'` 时，控制图像与边缘的留白        | `pad_inches=0.1`（默认）                    |
| **transparent**           | 是否保存为透明背景（适用于 PNG）                             | `transparent=True`                          |
| **facecolor / edgecolor** | 图像背景颜色                                                 | 默认 `'w'`（白色）                          |

------

## 🖼️ 四、实用示例

### 示例 1：保存为高分辨率 PNG（适合论文、报告）

```
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [2, 5, 10], label="y = x^2")
plt.xlabel("X 轴")
plt.ylabel("Y 轴")
plt.title("示例图表")
plt.legend()

# 保存为高分辨率 PNG，去除多余空白
plt.savefig("high_res_plot.png", dpi=300, bbox_inches='tight')
```

🔍 说明：

- `dpi=300`：适合打印或高质量插图。
- `bbox_inches='tight'`：自动裁剪掉图像周围的空白区域，使保存的图片更紧凑。

------

### 示例 2：保存为 PDF（矢量图，适合出版）

```
plt.plot([1, 2, 3], [1, 4, 9])
plt.title("矢量图示例")

# 保存为 PDF（矢量格式，无限缩放不失真）
plt.savefig("vector_plot.pdf", format='pdf', bbox_inches='tight')
```

🔍 说明：

- PDF 是矢量图格式，适合插入 LaTeX 论文、PPT，放大不会模糊。
- 你也可以保存为 `.svg`（Scalable Vector Graphics）格式。

------

### 示例 3：保存为 JPG（不推荐用于学术用途，有损压缩）

```
plt.bar(['A', 'B', 'C'], [3, 7, 2])
plt.title("柱状图")

# 保存为 JPG（有损格式，适合网页展示等）
plt.savefig("bar_chart.jpg", dpi=150)
```

🔒 注意：JPG 是有损压缩格式，通常不建议用于科学绘图或出版，优先选择 PNG / PDF / SVG。

------

## 📁 五、保存到指定文件夹

你可以在文件名中包含路径，将图片保存到你想要的文件夹中：

```
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("保存到子文件夹")

# 确保该目录存在，否则会报错
plt.savefig("images/my_plot.png", dpi=300, bbox_inches='tight')
```

🔒 **注意：**

- 如果 `images/` 文件夹不存在，会报错 `FileNotFoundError`。
- 你需要提前创建好目录，或者使用 Python 的 `os.makedirs` 自动创建：

```
import os

os.makedirs("images", exist_ok=True)  # 如果目录不存在则创建
plt.savefig("images/my_plot.png", dpi=300)
```

------

## 🧹 六、保存后是否需要关闭图窗？

- **`savefig` 不会自动调用 `plt.show()`，也不会影响当前图窗的显示。**
- 你可以在保存后继续显示图像，或者保存后关闭它。

```
plt.plot([1, 2, 3], [4, 5, 6])
plt.savefig("plot.png", dpi=150)
plt.show()  # 仍然可以显示图像
```

- 如果你不想显示，只保存，那可以不用调用 `plt.show()`。

------

## 🛠️ 七、完整示例代码

```
import matplotlib.pyplot as plt
import os

# 创建一个目录（可选）
os.makedirs("output", exist_ok=True)

# 绘制图像
plt.figure(figsize=(6, 4))
plt.plot([1, 2, 3, 4], [10, 20, 25, 30], marker='o', label='数据')
plt.title("示例折线图")
plt.xlabel("X 轴")
plt.ylabel("Y 轴")
plt.legend()

# 保存为多种格式
plt.savefig("output/line_plot.png", dpi=300, bbox_inches='tight')  # 高清 PNG
plt.savefig("output/line_plot.pdf", bbox_inches='tight')            # 矢量 PDF
plt.savefig("output/line_plot.jpg", dpi=150)                         # JPG（有损）

# 显示图像（可选）
plt.show()

# 关闭图窗（可选）
plt.close()
```

------

## ✅ 总结：`savefig` 常用知识点

| 功能             | 说明                                                         |
| ---------------- | ------------------------------------------------------------ |
| **基本用法**     | `plt.savefig("filename.png")` 保存当前图                     |
| **保存高清图**   | 使用 `dpi=300`，适合打印和出版                               |
| **去掉白边**     | 使用 `bbox_inches='tight'`，自动裁剪空白                     |
| **保存为矢量图** | 推荐格式：`PDF` 或 `SVG`，适合 LaTeX 和高质量排版            |
| **保存到文件夹** | 文件名中包含路径，如 `"images/fig.png"`，注意目录是否存在    |
| **格式选择**     | PNG（位图）、PDF（矢量）、SVG（矢量）、JPG（有损，不推荐科研） |
| **是否需要显示** | `savefig` 不会自动调用 `show()`，可单独使用                  |

------

## 📌 提示

- **在 Jupyter Notebook 中**，`savefig` 也可以直接使用，保存的图片在当前工作目录（或你指定的路径）下，不会受 Notebook 内嵌图像显示的影响。
- **推荐保存为 PDF 或高 DPI PNG**，特别是在撰写论文、报告时，能保证图像清晰、可缩放、专业。

