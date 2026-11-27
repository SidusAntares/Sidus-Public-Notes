`os.path.join` 是 Python 标准库 `os.path` 模块中的函数，用于智能拼接路径组件，语法为：

**`os.path.join(path, *paths)`**

- 参数：
  - `path`：第一个路径组件（字符串）。
  - `*paths`：后续一个或多个路径组件（字符串），可动态传入任意数量参数。
- **返回值**：返回拼接后的路径字符串，自动根据操作系统选择分隔符（Windows 用 `\`，Unix/Linux 用 `/`）

`os.listdir(data_dir)`

- **功能**：获取`data_dir`目录下的所有文件和子目录的名称列表（不包括路径）。

- 返回值：一个字符串列表，例如

  ```
  ['file1.png', 'file2.jpg', 'subdir', 'file3.png']
  ```

`os.path.splitext(name)`

- 功能：将文件名name拆分为主文件名和扩展名两部分，返回一个元组(filename, extension)

  - 例如：`os.path.splitext('image.png')` 返回 `('image', '.png')`。

  - 注意：若文件名没有扩展名（如README），则返回

    ```
    ('README', '')
    ```

 `os.path.splitext(name)[-1]`

- 作用：从返回的元组中，提取最后一个元素（即文件扩展名，包含）。

  ```
  os.path.splitext(name)
  ```

  - 例如：`os.path.splitext('image.png')[-1]` 返回 `'.png'`