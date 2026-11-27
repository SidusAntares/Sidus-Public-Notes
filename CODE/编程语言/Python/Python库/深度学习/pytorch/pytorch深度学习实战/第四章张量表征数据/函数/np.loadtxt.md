`np.loadtxt` 是 NumPy 中用于从文本文件加载数据的函数，语法如下：

```
numpy.loadtxt(fname, dtype=float, comments='#', delimiter=None, converters=None, skiprows=0, usecols=None, unpack=False, ndmin=0, encoding='bytes')  
```

1. **`fname`**：文件路径（字符串）、文件对象或生成器，支持 `.txt`、`.csv` 等格式。
2. **`dtype`**：数据类型，默认 `float`，可指定为 `int`、`str` 或结构化类型（如 `dtype=[('col1', 'i4'), ('col2', 'f4')]`）。
3. **`comments`**：注释行标识符，默认 `#`，遇到以该字符开头的行会跳过。
4. **`delimiter`**：列分隔符，默认为空白字符（空格/制表符），CSV 文件常用 `','`。
5. **`skiprows`**：跳过开头的行数（从 0 开始计数），默认 `0`。
6. **`usecols`**：要读取的列索引（从 0 开始），可单个整数或元组（如 `usecols=(0, 2)` 读取第 1、3 列）。
7. **`unpack`**：若为 `True`，将列数据解包为单独数组（适用于多列数据分别处理）。
8. **`ndmin`**：返回数组的最小维度，默认 `0`（自动压缩维度），可设为 `1` 或 `2` 强制保持维度。
9. **`encoding`**：文件编码，默认 `bytes`，可指定为 `'utf-8'` 等。
10. `converters` 是 `numpy.loadtxt()` 中的一个可选参数，用于对特定列的数据进行预处理。它是一个**字典**，键是列的索引（从 0 开始），值是对应的转换函数（可以是内置函数、lambda 表达式或自定义函数），用于将列中的字符串数据转换为所需的数据类型或格式。

**核心作用**

1. 数据类型转换：将列中的字符串转换为数值（如 int、float）或其他类型。

   - 例：`converters={0: int}` 将第 0 列的字符串转换为整数。

2. 自定义处理逻辑

   ：对列数据进行清洗、格式化或填充默认值。

   - 例：`converters={2: lambda x: float(x.strip() or 0)}` 将第 2 列的字符串去除空格，若为空则默认为 `0`。

3. **处理特殊格式**：如将日期字符串转换为数值（需配合自定义函数）。

**使用示例**

1. 基本转换（数值类型）

   ```
   data = np.loadtxt('data.txt', converters={0: int, 1: float})  # 第0列转int，第1列转float  
   ```

2. 处理缺失值

   ```
   data = np.loadtxt('data.txt', converters={3: lambda x: float(x.strip() or 0)})  # 空值默认为0  
   ```

3. 自定义格式转换

   ```
   # 假设第0列是带单位的数值（如"10kg"），提取数字部分  
   def extract_number(s):  
       return float(s.replace('kg', ''))  
   data = np.loadtxt('data.txt', converters={0: extract_number})  
   ```

- 基础用法

  ：读取空格分隔的数值文件

  ```
  data = np.loadtxt('data.txt')  # 默认 float 类型，读取所有列  
  ```

- 指定分隔符和跳过行

  ：读取 CSV 文件（跳过表头）

  ```
  data = np.loadtxt('data.csv', delimiter=',', skiprows=1)  
  ```

- 选择列并解包

  ：提取第 1、3 列并分别赋值

  ```
  col1, col3 = np.loadtxt('data.txt', usecols=(0, 2), unpack=True)  
  ```

- 自定义数据类型

  ：指定列的数据类型（如字符串+数值混合）

  ```
  data = np.loadtxt('data.txt', dtype=[('name', 'U10'), ('age', 'i4')], delimiter=',')  
  ```

**注意事项**

- 文件中每行数据必须具有相同数量的列，否则会报错。
- 若需处理缺失值，可结合 `converters` 参数自定义填充逻辑。
- 大文件建议使用生成器或分块读取，避免内存不足。