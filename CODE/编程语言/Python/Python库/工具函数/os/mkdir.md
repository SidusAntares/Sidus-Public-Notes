`os.mkdir` 是 Python 中 `os` 模块的一个函数，用于创建单个目录。如果目录已经存在，或者由于某种原因（如权限问题）无法创建目录，`os.mkdir` 将抛出一个异常。因此，在使用 `os.mkdir` 之前，通常需要先检查目录是否存在，或者使用 `os.makedirs` 来确保整个路径都被创建（包括所有必要的父目录）。

### 使用方法

```python
import os

# 指定要创建的目录路径
path = '/your/directory/path'

# 创建目录
try:
    os.mkdir(path)
    print(f"Directory '{path}' created successfully.")
except OSError as error:
    print(f"Error: {error.filename} - {error.strerror}.")
```

### 参数

- `path`：要创建的目录的路径。这个路径应该是字符串类型的，并且是以目录名结尾的。如果路径中包含不存在的父目录，`os.mkdir` 将无法创建目录，并抛出一个 `FileNotFoundError`（在 Python 3.x 中）或 `OSError`（更一般的异常类型，可能包含不同的错误码和消息）。

### 返回值

`os.mkdir` 函数没有返回值。如果目录成功创建，它将不返回任何内容；如果发生错误，它将抛出一个异常。

### 注意事项

- 在尝试创建目录之前，通常应该检查该目录是否已经存在，以避免抛出异常。可以使用 `os.path.exists` 和 `os.path.isdir` 函数来进行这种检查。
- 如果需要创建多级目录（即包括父目录在内的整个路径），应该使用 `os.makedirs` 而不是 `os.mkdir`。`os.makedirs` 会递归地创建所有必要的父目录。
- 创建目录时可能会遇到权限问题。如果 Python 脚本没有足够的权限来在指定位置创建目录，`os.mkdir` 将抛出一个 `PermissionError` 异常。
- 在不同的操作系统上，目录的创建可能会有一些细微的差别，比如目录分隔符（在 Windows 上是 `\`，在 Unix/Linux/macOS 上是 `/`）和默认权限等。但是，`os.mkdir` 和 `os.makedirs` 函数会根据运行脚本的操作系统自动处理这些差异。

### 示例

以下是一个简单的示例，展示了如何使用 `os.mkdir` 来创建一个目录：

```python
import os

# 指定要创建的目录路径
dir_path = '/tmp/new_directory'

# 检查目录是否已经存在
if not os.path.exists(dir_path):
    # 创建目录
    os.mkdir(dir_path)
    print(f"Directory '{dir_path}' created successfully.")
else:
    print(f"Directory '{dir_path}' already exists.")
```

在这个示例中，我们首先检查目录是否已经存在。如果不存在，我们就使用 `os.mkdir` 来创建它。如果目录已经存在，我们就打印一条消息来说明这一点。