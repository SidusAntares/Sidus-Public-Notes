`glob` 是 Python 标准库中的一个模块，用于查找符合特定规则的文件路径名。它使用 **Unix shell 风格的规则**（如通配符）来匹配文件和目录，而不需要你手动编写复杂的文件遍历代码。

------

## 一、`glob.glob()` 函数

`glob` 模块中最常用的函数就是 `glob.glob(pathname, *, recursive=False)`。

### 功能：

返回一个包含所有匹配指定模式的文件路径的 **列表（list）**。

### 参数：

- **pathname**：要匹配的路径模式字符串，可以包含通配符，例如：
  - `*` 匹配任意数量的字符（除了路径分隔符 `/`）
  - `?` 匹配单个任意字符
  - `[]` 匹配指定范围内的字符，如 `[0-9]` 匹配数字
  - `**` 当与 `recursive=True` 一起使用时，匹配任意层级的子目录
- **recursive**（可选，默认为 `False`）：
  - 如果为 `True`，则 `**` 将匹配任意数量的目录（包括子目录），实现递归查找。

------

## 二、常见用法示例

### 示例 1：基本通配符匹配

```
import glob

# 列出当前目录下所有 .txt 文件
txt_files = glob.glob("*.txt")
print(txt_files)
```

这会返回当前目录中所有以 `.txt` 结尾的文件，比如：`['a.txt', 'b.txt']`

------

### 示例 2：使用 `?` 匹配单个字符

```
# 匹配 file0.txt, file1.txt, ..., file9.txt
files = glob.glob("file?.txt")
print(files)
```

------

### 示例 3：使用字符范围 `[]`

```
# 匹配 file0.txt 到 file9.txt
files = glob.glob("file[0-9].txt")
print(files)
```

------

### 示例 4：递归查找（使用 `**` 和 `recursive=True`）

如果你想递归地查找某个目录及其所有子目录下的所有 `.py` 文件，可以这样写：

```
# 递归查找当前目录及所有子目录中的 .py 文件
py_files = glob.glob("**/*.py", recursive=True)
print(py_files)
```

这会返回如：

```
['main.py', 'utils/helper.py', 'tests/test_main.py']
```

> 注意：`**` 表示“任意多层的目录”，但只有在 `recursive=True` 时才生效。

------

## 三、`glob.iglob()` —— 返回迭代器版本

如果你处理的文件数量可能非常大，不想一次性将所有结果加载到内存中，可以使用 `glob.iglob()`，它返回一个 **迭代器（iterator）**，而不是列表。

```
for file_path in glob.iglob("*.txt"):
    print(file_path)
```

这样可以节省内存，特别适合处理大量文件时。

------

## 四、路径处理建议

- `glob.glob()` 返回的是 **匹配到的完整路径字符串**，其格式取决于你传入的 `pathname` 是相对路径还是绝对路径。
- 为了更灵活地处理路径，推荐结合 `os.path` 模块或 Python 3.4+ 的 `pathlib` 模块一起使用。

------

## 五、总结

| 功能                       | 方法/函数                              | 说明                   |
| -------------------------- | -------------------------------------- | ---------------------- |
| 匹配文件路径（返回列表）   | `glob.glob(pattern, recursive=False)`  | 支持通配符，可递归查找 |
| 匹配文件路径（返回迭代器） | `glob.iglob(pattern, recursive=False)` | 节省内存，适合大量文件 |
| 递归匹配（重要）           | 使用 `**` 并设置 `recursive=True`      | 查找子目录中的文件     |

------

## 六、简单对比：glob vs pathlib（附加信息）

虽然 `glob` 很方便，但在 Python 3.4+ 中，`pathlib` 模块也提供了类似的文件匹配功能，且面向对象，更加现代：

```
from pathlib import Path

# 查找当前目录下所有 .txt 文件
txt_files = list(Path(".").glob("*.txt"))

# 递归查找所有 .py 文件
py_files = list(Path(".").rglob("*.py"))  # rglob = recursive glob
```

------

如你想要更复杂或自定义的文件搜索逻辑，可能需要结合 `os.walk()` 或第三方库（如 `fnmatch` 等），但对于大多数“按通配符查找文件”的需求，`glob` 已经非常高效和易用。

------

