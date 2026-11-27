`os` 库是 Python 中用于与操作系统交互的标准库之一。它提供了许多与操作系统功能相关的函数，包括文件和目录操作、环境变量管理、进程管理等。以下是对 `os` 库中一些常用函数的详细介绍和使用示例。

### 1. 文件和目录操作

#### `os.getcwd()`
获取当前工作目录。

```python
import os

current_directory = os.getcwd()
print(f"当前工作目录: {current_directory}")
```

#### `os.chdir(path)`
改变当前工作目录。

```python
import os

new_directory = "/path/to/new/directory"
os.chdir(new_directory)
print(f"当前工作目录已改为: {os.getcwd()}")
```

#### `os.listdir(path='.')`
列出指定目录中的文件和目录名（默认列出当前目录）。

```python
import os

files_and_dirs = os.listdir()
print(f"当前目录中的文件和目录: {files_and_dirs}")
```

#### `os.mkdir(path, mode=0o777)`
创建单个目录。

```python
import os

new_directory = "new_dir"
os.mkdir(new_directory)
print(f"目录 {new_directory} 已创建")
```

#### `os.makedirs(name, mode=0o777, exist_ok=False)`
递归创建目录。

```python
import os

new_directories = "parent_dir/child_dir"
os.makedirs(new_directories)
print(f"目录 {new_directories} 已创建")
```

#### `os.rmdir(path)`
删除单个空目录。

```python
import os

directory_to_remove = "empty_dir"
os.rmdir(directory_to_remove)
print(f"目录 {directory_to_remove} 已删除")
```

#### `os.removedirs(name)`
递归删除目录。

```python
import os

directories_to_remove = "parent_dir/child_dir"
os.removedirs(directories_to_remove)
print(f"目录 {directories_to_remove} 已递归删除")
```

#### `os.remove(path)`
删除文件。

```python
import os

file_to_remove = "file.txt"
os.remove(file_to_remove)
print(f"文件 {file_to_remove} 已删除")
```

#### `os.rename(src, dst)`
重命名文件或目录。

```python
import os

old_name = "old_file.txt"
new_name = "new_file.txt"
os.rename(old_name, new_name)
print(f"文件 {old_name} 已重命名为 {new_name}")
```

### 2. 文件路径操作

#### `os.path.abspath(path)`
返回绝对路径。

```python
import os

relative_path = "relative_file.txt"
absolute_path = os.path.abspath(relative_path)
print(f"绝对路径: {absolute_path}")
```

#### `os.path.join(*paths)`
将多个路径组件合并成一个路径。

```python
import os

path = os.path.join("parent_dir", "child_dir", "file.txt")
print(f"合并后的路径: {path}")
```

#### `os.path.basename(path)`
返回路径中的文件名。

```python
import os

full_path = "/path/to/file.txt"
file_name = os.path.basename(full_path)
print(f"文件名: {file_name}")
```

#### `os.path.dirname(path)`
返回路径中的目录名。

```python
import os

full_path = "/path/to/file.txt"
directory_name = os.path.dirname(full_path)
print(f"目录名: {directory_name}")
```

#### `os.path.exists(path)`
检查路径是否存在。

```python
import os

path = "/path/to/file_or_dir"
exists = os.path.exists(path)
print(f"路径 {path} 是否存在: {exists}")
```

#### `os.path.isabs(path)`
检查路径是否为绝对路径。

```python
import os

path = "/absolute/path"
is_absolute = os.path.isabs(path)
print(f"路径 {path} 是否为绝对路径: {is_absolute}")
```

#### `os.path.isdir(path)`
检查路径是否为目录。

```python
import os

path = "/path/to/dir"
is_directory = os.path.isdir(path)
print(f"路径 {path} 是否为目录: {is_directory}")
```

#### `os.path.isfile(path)`
检查路径是否为文件。

```python
import os

path = "/path/to/file.txt"
is_file = os.path.isfile(path)
print(f"路径 {path} 是否为文件: {is_file}")
```

### 3. 环境变量

#### `os.getenv(key, default=None)`
获取环境变量的值。

```python
import os

value = os.getenv("PATH")
print(f"环境变量 PATH 的值: {value}")
```

#### `os.environ`
获取或设置环境变量（返回一个字典）。

```python
import os

# 获取所有环境变量
env_vars = os.environ
print(f"所有环境变量: {env_vars}")

# 设置环境变量
os.environ["MY_VAR"] = "my_value"
print(f"环境变量 MY_VAR 已设置为: {os.getenv('MY_VAR')}")
```

### 4. 进程管理

#### `os.getpid()`
获取当前进程的 ID。

```python
import os

pid = os.getpid()
print(f"当前进程的 ID: {pid}")
```

#### `os.getppid()`
获取当前进程的父进程 ID。

```python
import os

ppid = os.getppid()
print(f"当前进程的父进程 ID: {ppid}")
```

#### `os.system(command)`
在子终端中执行命令（不推荐，因为安全性较低）。

```python
import os

exit_code = os.system("ls -l")
print(f"命令执行后的退出码: {exit_code}")
```

#### `os.spawn*` 系列函数
生成一个新进程（这些函数在不同平台上行为可能有所不同，不常用）。

#### `os.exec*` 系列函数
用新进程替换当前进程（这些函数在不同平台上行为可能有所不同，不常用）。

### 5. 文件和目录权限

#### `os.chmod(path, mode)`
改变文件或目录的权限。

```python
import os

# 设置文件权限为可读可写
file_path = "file.txt"
os.chmod(file_path, 0o666)
print(f"文件 {file_path} 的权限已更改")
```

### 6. 其他常用函数

#### `os.name`
返回操作系统的名称（如 'posix', 'nt', 'os2', 'ce', 'java', 'riscos'）。

```python
import os

print(f"操作系统名称: {os.name}")
```

#### `os.urandom(size)`
返回指定字节数的随机字节。

```python
import os

random_bytes = os.urandom(16)
print(f"随机字节: {random_bytes}")
```

这些是 `os` 库中一些最常用的函数及其使用示例。根据你的需求，你可能还会用到更多其他的函数。`os` 库非常强大，几乎涵盖了所有与操作系统交互的基本功能。