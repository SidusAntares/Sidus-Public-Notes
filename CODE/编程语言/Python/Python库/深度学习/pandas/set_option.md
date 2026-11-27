`pandas.set_option()`是 **Pandas** 提供的一个全局配置函数，用于 **调整 Pandas 的显示和行为选项**，比如控制 **DataFrame 的显示行数、列数、列宽、浮点数精度、小数位数** 等。

它属于 **`pandas.options`模块**，但通常直接通过 `pd.set_option()`调用。

------

## **🔧 基本语法**

```
import pandas as pd

pd.set_option(option_name, value)
```

- **`option_name`**：要设置的选项名称（字符串）。
- **`value`**：要设置的值（可以是整数、布尔值、字符串等）。

------

## **📌 常用选项及示例**

Pandas 提供了许多可配置的选项，主要分为以下几类：

### **1. 控制 DataFrame 的显示行数和列数**

| 选项                      | 说明                                                         | 默认值       | 示例                                                         |
| ------------------------- | ------------------------------------------------------------ | ------------ | ------------------------------------------------------------ |
| **`display.max_rows`**    | 控制 **显示的最大行数**                                      | `60`         | `pd.set_option('display.max_rows', 10)`（只显示 10 行） `pd.set_option('display.max_rows', None)`（显示所有行） |
| **`display.min_rows`**    | 当行数超过 `max_rows`时，**显示的中间行数**                  | `10`         | `pd.set_option('display.min_rows', 5)`                       |
| **`display.max_columns`** | 控制 **显示的最大列数**                                      | `20`         | `pd.set_option('display.max_columns', None)`（显示所有列）   |
| **`display.large_repr`**  | 当行数或列数超过限制时，显示方式： `'truncate'`（截断显示） `'info'`（显示摘要信息） | `'truncate'` | `pd.set_option('display.large_repr', 'info')`                |

**示例：**

```
import pandas as pd

# 设置显示所有行和列
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

# 查看 DataFrame（不会截断）
print(df)
```

------

### **2. 控制列内容的显示宽度（避免截断）**

| 选项                       | 说明                              | 默认值 | 示例                                                         |
| -------------------------- | --------------------------------- | ------ | ------------------------------------------------------------ |
| **`display.max_colwidth`** | 控制 **每列内容的最大显示字符数** | `50`   | `pd.set_option('display.max_colwidth', None)`（显示完整内容，不截断） `pd.set_option('display.max_colwidth', 10)`（最多显示 10 个字符） |

**示例：**

```
import pandas as pd

# 创建一个包含长文本的 DataFrame
data = {'Path': ['2016/pkl_timeseries/W799943_N6568107_E827372_S...', 
                 '2016/pkl_timeseries/W799943_N6568107_E827372_S...']}
df = pd.DataFrame(data)

# 默认情况下，长路径会被截断
print(df)  # 可能显示 ... 截断

# 设置不截断列内容
pd.set_option('display.max_colwidth', None)
print(df)  # 显示完整路径
```

------

### **3. 控制浮点数和小数的显示精度**

| 选项                       | 说明                              | 默认值 | 示例                                                         |
| -------------------------- | --------------------------------- | ------ | ------------------------------------------------------------ |
| **`display.precision`**    | 控制 **浮点数的小数位数**         | `6`    | `pd.set_option('display.precision', 2)`（保留 2 位小数）     |
| **`display.float_format`** | 自定义浮点数格式（如 `'{:.2f}'`） | `None` | `pd.set_option('display.float_format', '{:.3f}'.format)`（保留 3 位小数） |

**示例：**

```
import pandas as pd

# 创建一个包含浮点数的 DataFrame
data = {'Value': [3.1415926535, 2.7182818284]}
df = pd.DataFrame(data)

# 默认显示 6 位小数
print(df)

# 设置保留 2 位小数
pd.set_option('display.precision', 2)
print(df)  # 显示 3.14 和 2.72

# 自定义浮点数格式（保留 3 位小数）
pd.set_option('display.float_format', '{:.3f}'.format)
print(df)  # 显示 3.142 和 2.718
```

------

### **4. 控制 DataFrame 的显示宽度（避免换行）**

| 选项                | 说明                            | 默认值 | 示例                                                         |
| ------------------- | ------------------------------- | ------ | ------------------------------------------------------------ |
| **`display.width`** | 控制 **终端显示宽度（字符数）** | `80`   | `pd.set_option('display.width', 120)`（放宽显示宽度，避免换行） |

**示例：**

```
import pandas as pd

# 设置更宽的显示宽度（避免列换行）
pd.set_option('display.width', 120)
print(df)
```

------

### **5. 其他常用选项**

| 选项                          | 说明                                                      | 默认值   | 示例                                                         |
| ----------------------------- | --------------------------------------------------------- | -------- | ------------------------------------------------------------ |
| **`display.show_dimensions`** | 是否在 DataFrame 末尾显示 `(行数, 列数)`                  | `True`   | `pd.set_option('display.show_dimensions', False)`（不显示维度） |
| **`mode.chained_assignment`** | 控制 **链式赋值警告**（如 `df[df.A > 2]['B'] = 1`会警告） | `'warn'` | `pd.set_option('mode.chained_assignment', None)`（关闭警告） |

------

## **🔄 如何查看当前选项的值？**

```
# 查看某个选项的当前值
print(pd.get_option('display.max_rows'))  # 查看当前最大行数限制

# 查看所有选项
print(pd.options)
```

------

## **🔁 如何恢复默认值？**

```
# 恢复单个选项的默认值
pd.reset_option('display.max_rows')  # 恢复 max_rows 默认值
pd.reset_option('display.max_colwidth')  # 恢复列宽默认值

# 恢复所有选项的默认值
pd.reset_option('^display.')  # 恢复所有 display 相关选项
```

------

## **📌 总结**

| 功能               | 选项                             | 示例                                                         |
| ------------------ | -------------------------------- | ------------------------------------------------------------ |
| **控制显示行数**   | `display.max_rows`               | `pd.set_option('display.max_rows', None)`（显示所有行）      |
| **控制显示列数**   | `display.max_columns`            | `pd.set_option('display.max_columns', None)`（显示所有列）   |
| **控制列内容截断** | `display.max_colwidth`           | `pd.set_option('display.max_colwidth', None)`（显示完整路径） |
| **控制浮点数精度** | `display.precision`              | `pd.set_option('display.precision', 2)`（保留 2 位小数）     |
| **控制显示宽度**   | `display.width`                  | `pd.set_option('display.width', 120)`（放宽显示宽度）        |
| **查看选项值**     | `pd.get_option('option_name')`   | `pd.get_option('display.max_rows')`                          |
| **恢复默认值**     | `pd.reset_option('option_name')` | `pd.reset_option('display.max_rows')`                        |

------

### **✅ 推荐用法**

- **查看 DataFrame 时被截断？** → 用 `pd.set_option('display.max_colwidth', None)`或 `pd.set_option('display.max_rows', None)`。
- **浮点数显示太多小数？** → 用 `pd.set_option('display.precision', 2)`。
- **不想影响后续代码？** → 用 `pd.reset_option()`恢复默认值。

这样你就可以 **灵活控制 Pandas 的显示方式**，让数据更清晰易读！ 🚀