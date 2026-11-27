### **Pandas 的 `read_csv()` 函数详解**

`pandas.read_csv()` 是 **Pandas** 库中最常用的函数之一，用于从 **CSV（Comma-Separated Values，逗号分隔值）文件** 读取数据，并将其转换为 **DataFrame**（Pandas 的核心数据结构）。

它支持多种参数，可以灵活处理不同格式的 CSV 文件，如：

- 不同的分隔符（如 `;`, `\t` 等）
- 缺失值标记（如 `NA`, `NaN`, `空字符串`）
- 不同的编码方式（如 `UTF-8`, `GBK`）
- 选择特定的列或行
- 处理日期时间数据
- 等等

------

## **1. 基本语法**

```
import pandas as pd

df = pd.read_csv(
    filepath_or_buffer,  # CSV 文件路径（字符串或 URL）
    sep=',',             # 分隔符，默认 ','
    delimiter=None,      # 同 sep（旧版参数，建议用 sep）
    header='infer',      # 指定表头行（默认 'infer' 自动检测）
    names=None,          # 自定义列名（列表）
    index_col=None,      # 指定索引列（列名或列号）
    usecols=None,        # 选择要读取的列（列名、列号或列表）
    dtype=None,          # 指定列的数据类型（字典）
    na_values=None,      # 指定哪些值视为缺失值（如 `['NA', 'NaN', '']`）
    encoding=None,       # 文件编码（如 'utf-8', 'gbk'）
    skiprows=None,       # 跳过前 N 行（整数或列表）
    nrows=None,          # 只读取前 N 行（整数）
    parse_dates=False,   # 是否解析日期（True/False 或列名列表）
    thousands=None,      # 千位分隔符（如 ',' 或 '.'）
    decimal='.',         # 小数点符号（如 '.' 或 ','）
    comment=None,        # 注释符号（如 '#'）
    engine=None,         # 解析引擎（'c' 或 'python'）
    **kwargs             # 其他参数
)
```

------

## **2. 常用参数及示例**

### **(1) 基本读取**

```
import pandas as pd

# 读取 CSV 文件（默认分隔符是 ','）
df = pd.read_csv('data.csv')
print(df.head())  # 查看前 5 行
```

### **(2) 指定分隔符（如 `;` 或 `\t`）**

```
# 如果 CSV 使用 ';' 分隔
df = pd.read_csv('data.csv', sep=';')

# 如果 CSV 使用制表符 '\t' 分隔（TSV 文件）
df = pd.read_csv('data.tsv', sep='\t')
```

### **(3) 指定表头（header）**

- **默认 `header='infer'`**：自动检测第一行作为列名。
- **`header=None`**：没有表头，Pandas 自动分配列名（0, 1, 2, ...）。
- **`header=0`**：第一行作为列名（默认）。
- **`header=1`**：第二行作为列名（跳过第一行）。

```
# 没有表头，Pandas 自动分配列名 0, 1, 2...
df = pd.read_csv('data_no_header.csv', header=None)

# 第二行作为列名（跳过第一行）
df = pd.read_csv('data.csv', header=1)
```

### **(4) 自定义列名（names）**

```
# 手动指定列名
df = pd.read_csv('data_no_header.csv', names=['col1', 'col2', 'col3'])
```

### **(5) 指定索引列（index_col）**

```
# 把第 0 列（第一列）作为索引
df = pd.read_csv('data.csv', index_col=0)

# 把 'id' 列作为索引
df = pd.read_csv('data.csv', index_col='id')
```

### **(6) 选择特定列（usecols）**

```
# 只读取 'name' 和 'age' 列
df = pd.read_csv('data.csv', usecols=['name', 'age'])

# 只读取第 0 列和第 2 列（索引从 0 开始）
df = pd.read_csv('data.csv', usecols=[0, 2])
```

### **(7) 处理缺失值（na_values）**

```
# 指定哪些值被视为 NaN（如 'NA', 'NaN', '空字符串'）
df = pd.read_csv('data.csv', na_values=['NA', 'NaN', ''])
```

### **(8) 指定编码（encoding）**

```
# 读取中文 CSV（如 GBK 编码）
df = pd.read_csv('data_chinese.csv', encoding='gbk')

# 读取 UTF-8 编码的 CSV
df = pd.read_csv('data_utf8.csv', encoding='utf-8')
```

### **(9) 跳过行（skiprows）**

```
# 跳过前 3 行（如标题、注释等）
df = pd.read_csv('data.csv', skiprows=3)

# 跳过第 1 行和第 3 行（0-based）
df = pd.read_csv('data.csv', skiprows=[0, 2])
```

### **(10) 只读取前 N 行（nrows）**

```
# 只读取前 100 行
df = pd.read_csv('data.csv', nrows=100)
```

### **(11) 解析日期（parse_dates）**

```
# 把 'date' 列解析为 datetime 类型
df = pd.read_csv('data.csv', parse_dates=['date'])

# 把多列组合成日期（如 'year', 'month', 'day'）
df = pd.read_csv('data.csv', parse_dates={'datetime': ['year', 'month', 'day']})
```

### **(12) 千位分隔符和小数点（thousands, decimal）**

```
# 欧洲格式：1.000,50（千位分隔符是 '.'，小数点是 ','）
df = pd.read_csv('european_data.csv', thousands='.', decimal=',')

# 美国格式：1,000.50（千位分隔符是 ','，小数点是 '.'）
df = pd.read_csv('us_data.csv', thousands=',', decimal='.')
```

### **(13) 注释行（comment）**

```
# 跳过以 '#' 开头的行（如注释）
df = pd.read_csv('data_with_comments.csv', comment='#')
```

------

## **3. 总结**

| 功能           | 参数                             | 示例                          |
| -------------- | -------------------------------- | ----------------------------- |
| **基本读取**   | `pd.read_csv('file.csv')`        | 默认读取 CSV                  |
| **分隔符**     | `sep=';'`                        | 适用于 `;` 或 `\t` 分隔的文件 |
| **表头**       | `header=None` / `header=1`       | 无表头或指定表头行            |
| **自定义列名** | `names=['col1', 'col2']`         | 手动指定列名                  |
| **索引列**     | `index_col=0` / `index_col='id'` | 指定索引列                    |
| **选择列**     | `usecols=['name', 'age']`        | 只读取特定列                  |
| **缺失值**     | `na_values=['NA', '']`           | 指定哪些值视为 NaN            |
| **编码**       | `encoding='gbk'`                 | 处理中文 CSV                  |
| **跳过行**     | `skiprows=3`                     | 跳过前 3 行                   |
| **读取行数**   | `nrows=100`                      | 只读前 100 行                 |
| **日期解析**   | `parse_dates=['date']`           | 把列解析为 datetime           |
| **千位分隔符** | `thousands='.'`                  | 适用于欧洲数字格式            |
| **小数点**     | `decimal=','`                    | 适用于欧洲小数格式            |
| **注释行**     | `comment='#'`                    | 跳过注释行                    |

------

## **4. 推荐用法**

- 一般情况：

  ```
  df = pd.read_csv('data.csv')
  ```

- 中文 CSV：

  ```
  df = pd.read_csv('data.csv', encoding='gbk')
  ```

- 只读取部分数据：

  ```
  df = pd.read_csv('data.csv', usecols=['name', 'age'], nrows=100)
  ```

- 处理日期：

  ```
  df = pd.read_csv('data.csv', parse_dates=['date'])
  ```