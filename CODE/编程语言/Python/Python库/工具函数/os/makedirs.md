`os.makedirs()`是 Python 标准库 `os`模块中的一个函数，用于 **递归地创建目录（文件夹）**，也就是说，它可以一次性创建多级目录（包括中间不存在的父目录），非常方便。

---

## 🧩 函数原型

```
os.makedirs(name, mode=0o777, exist_ok=False)
```

### 参数说明：

|参数|说明|
|---|---|
|`name`|**要创建的目录路径**，可以是相对路径或绝对路径。可以包含多级目录，比如 `"a/b/c"`。|
|`mode`|**目录的权限模式（类似 Unix 的 chmod）**，默认是 `0o777`（即 rwxrwxrwx）。在 Windows 上这个参数影响较小。|
|`exist_ok`|**如果为 False（默认值），当目标目录已经存在时，会抛出 FileExistsError 异常；如果为 True，则不会报错。**​|

---

## ✅ 基本用法示例

### 示例 1：创建单层目录（如果不存在的话）

```
import os

# 创建一个名为 "my_folder" 的目录
os.makedirs("my_folder")
```

如果 `my_folder`不存在，则会被创建；如果已经存在，默认会报错（除非设置 `exist_ok=True`）。

---

### 示例 2：创建多级（嵌套）目录

这是 `os.makedirs()`最常用的功能之一，它可以一次性创建多级目录，哪怕中间的某些目录还不存在。

```
import os

# 创建一个嵌套目录结构：a/b/c
os.makedirs("a/b/c")
```

即使当前目录下没有 `a`文件夹，也没有 `a/b`文件夹，这一行代码也会 **自动创建 a、a/b、a/b/c**​ 这三级目录。

对比之下，`os.mkdir()`**只能创建单级目录**，如果父目录不存在就会报错，因此 `os.makedirs()`更强大、更常用。

---

### 示例 3：避免目录已存在时报错（exist_ok=True）

默认情况下，如果目录已经存在，`os.makedirs()`会抛出一个异常：

```
import os

os.makedirs("my_folder")  # 第一次运行，正常创建
os.makedirs("my_folder")  # 第二次运行，会报错：FileExistsError
```

为了避免这种情况，可以设置 `exist_ok=True`：

```
import os

# 如果 my_folder 不存在则创建，如果已经存在也不会报错
os.makedirs("my_folder", exist_ok=True)
```

这在不确定目录是否已经存在时非常有用，可以避免额外的判断逻辑。

---

## 🆚 `os.makedirs()`vs `os.mkdir()`

|函数|能否创建多级目录？|是否自动创建父目录？|目录已存在时是否报错（默认）|
|---|---|---|---|
|`os.mkdir(path)`|❌ 只能创建单级目录|❌ 父目录必须已存在|✅ 会报错（FileExistsError）|
|`os.makedirs(path)`|✅ 可创建多级目录（递归）|✅ 自动创建所有需要的父目录|❌（默认会报错，可用 `exist_ok=True`避免）|

---

## 🛠️ 实际应用场景举例

### 场景：保存文件前确保目录存在

在保存图片、模型、日志等文件时，通常需要先确保保存的目录是存在的，这时就可以用 `os.makedirs()`：

```
import os

# 假设我们要将图片保存到：output/images/exp1/
save_dir = "output/images/exp1"

# 如果该目录不存在，则创建它
os.makedirs(save_dir, exist_ok=True)

# 现在可以安全地保存文件到 save_dir 中
file_path = os.path.join(save_dir, "example.jpg")
# ... 保存文件的代码 ...
```

这样可以避免因为目录不存在而导致文件保存失败的问题。

---

## 🔒 注意事项

1. **权限问题**：如果当前用户对目标路径没有写入权限，会抛出 PermissionError。
    
2. **路径格式**：
    
    - 在 Windows 上路径可以是 `"C:\\data\\folder"`或使用原始字符串 `r"C:\data\folder"`或正斜杠 `"C:/data/folder"`。
        
    - 在 Linux/macOS 上通常是 `"/home/user/data/folder"`。
        
    
3. **跨平台兼容性**：推荐使用 `os.path.join()`来拼接路径，这样代码更具可移植性。
    

---

## ✅ 总结

🔹 **`os.makedirs(name, mode=0o777, exist_ok=False)`用于递归创建目录，哪怕中间目录不存在也能一并创建。**

🔹 **最常用于确保某个文件夹路径存在，尤其在保存文件、模型输出、日志等场景中非常实用。**

🔹 **推荐总是加上 `exist_ok=True`，以避免目录已存在时报错。**

---

📌 **简单记忆：`os.makedirs()`= “mkdir -p”（Linux下的递归创建目录命令）的 Python 实现！**