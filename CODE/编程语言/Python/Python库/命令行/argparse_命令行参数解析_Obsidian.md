# Python `argparse` 命令行参数解析笔记

## 1. 基本定位

`argparse` 是 Python 标准库中的命令行参数解析模块。

```python
import argparse
```

主要作用：

- 定义命令行参数
- 解析终端输入
- 检查参数格式
- 自动生成 `--help`
- 支持位置参数、可选参数、子命令

基本流程：

```text
ArgumentParser()
    ↓
add_argument()
    ↓
parse_args()
    ↓
Namespace
    ↓
args.xxx
```

---

## 2. 最小示例

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("path")
args = parser.parse_args()

print(args.path)
```

运行：

```bash
python cli.py C:\Notes
```

解析结果：

```python
args.path
# "C:\\Notes"
```

---

## 3. `ArgumentParser`

创建命令行解析器：

```python
parser = argparse.ArgumentParser()
```

常用参数：

```python
parser = argparse.ArgumentParser(
    prog="knotrack",
    description="Local knowledge base manager",
)
```

| 参数 | 作用 |
|---|---|
| `prog` | 帮助信息中显示的程序名 |
| `description` | 程序说明 |
| `epilog` | 帮助信息末尾补充说明 |

示例：

```python
parser = argparse.ArgumentParser(
    prog="knotrack",
    description="Local knowledge base manager",
    epilog="Use 'knotrack <command> --help' for command details.",
)
```

运行：

```bash
knotrack --help
```

---

## 4. `add_argument()`

基本形式：

```python
parser.add_argument(...)
```

用于定义命令行参数。

### 4.1 位置参数

```python
parser.add_argument("path")
```

运行：

```bash
knotrack C:\Notes
```

得到：

```python
args.path
# "C:\\Notes"
```

多个位置参数按定义顺序匹配：

```python
parser.add_argument("command")
parser.add_argument("path")
```

对应：

```bash
knotrack index C:\Notes
```

解析：

```python
args.command
# "index"

args.path
# "C:\\Notes"
```

### 4.2 可选参数

带 `--` 或 `-` 的参数属于可选参数。

```python
parser.add_argument("--db")
```

运行：

```bash
knotrack --db data.db
```

得到：

```python
args.db
# "data.db"
```

短选项：

```python
parser.add_argument("-v")
```

---

## 5. `type`

指定参数解析后的 Python 类型。

默认：

```python
parser.add_argument("path")
```

结果类型为 `str`。

指定整数：

```python
parser.add_argument(
    "--limit",
    type=int,
)
```

运行：

```bash
knotrack search sqlite --limit 20
```

得到：

```python
args.limit
# 20
```

配合 `Path`：

```python
from pathlib import Path

parser.add_argument(
    "path",
    type=Path,
)
```

此时 `args.path` 直接是 `Path` 对象。

---

## 6. `default`

设置默认值：

```python
parser.add_argument(
    "--db",
    default="knotrack.db",
)
```

未提供 `--db` 时：

```python
args.db
# "knotrack.db"
```

---

## 7. `required`

可选参数默认不是必填项。

```python
parser.add_argument(
    "--db",
    required=True,
)
```

位置参数本身默认必填。

---

## 8. `help`

```python
parser.add_argument(
    "path",
    help="Directory to index",
)
```

帮助信息中会显示该说明。

---

## 9. `metavar`

修改帮助信息中的参数显示名：

```python
parser.add_argument(
    "path",
    metavar="PATH",
)
```

帮助信息：

```text
usage: knotrack PATH
```

不影响属性名：

```python
args.path
```

---

## 10. `choices`

限制参数取值：

```python
parser.add_argument(
    "--format",
    choices=["text", "json"],
)
```

合法输入：

```bash
knotrack --format text
knotrack --format json
```

---

## 11. `action`

布尔开关常用：

```python
parser.add_argument(
    "--verbose",
    action="store_true",
)
```

未提供：

```python
args.verbose
# False
```

提供：

```bash
knotrack --verbose
```

得到：

```python
args.verbose
# True
```

常见 `action`：

| action | 作用 |
|---|---|
| `store` | 保存参数值，默认行为 |
| `store_true` | 出现选项时设为 `True` |
| `store_false` | 出现选项时设为 `False` |
| `append` | 多次出现时追加到列表 |
| `count` | 统计选项出现次数 |

---

## 12. `nargs`

控制一个参数接收多少个值。

```python
parser.add_argument(
    "files",
    nargs="+",
)
```

运行：

```bash
knotrack file1.md file2.md file3.md
```

得到：

```python
args.files
# ["file1.md", "file2.md", "file3.md"]
```

| 写法 | 含义 |
|---|---|
| `nargs=1` | 必须 1 个值，结果为列表 |
| `nargs=2` | 必须 2 个值 |
| `nargs="?"` | 0 或 1 个 |
| `nargs="*"` | 0 个或多个 |
| `nargs="+"` | 1 个或多个 |

---

## 13. `parse_args()`

```python
args = parser.parse_args()
```

作用：

- 读取命令行参数
- 按已定义规则解析
- 检查参数合法性
- 返回 `Namespace`

例如：

```bash
knotrack index C:\Notes
```

可能解析为：

```python
Namespace(
    command="index",
    path="C:\\Notes",
)
```

---

## 14. `Namespace`

`parse_args()` 返回 `argparse.Namespace`。

```python
print(args)
```

可能输出：

```text
Namespace(path='C:\\Notes', limit=20)
```

访问方式：

```python
args.path
args.limit
```

定义：

```python
parser.add_argument("path")
```

产生：

```python
args.path
```

定义：

```python
parser.add_argument("--limit")
```

产生：

```python
args.limit
```

---

## 15. 子命令 Subcommand

适合：

```text
knotrack index ...
knotrack search ...
knotrack status
```

结构：

```text
knotrack
├── index
├── search
└── status
```

### 15.1 `add_subparsers()`

```python
subparsers = parser.add_subparsers(
    dest="command",
    required=True,
)
```

作用：

- 创建子命令集合
- `dest="command"` 保存子命令名称
- `required=True` 要求必须指定一个子命令

例如：

```bash
knotrack index C:\Notes
```

得到：

```python
args.command
# "index"
```

### 15.2 `add_parser()`

创建具体子命令：

```python
index_parser = subparsers.add_parser(
    "index",
    help="Index documents",
)
```

再为该子命令添加参数：

```python
index_parser.add_argument(
    "path",
    type=Path,
)
```

对应：

```bash
knotrack index C:\Notes
```

---

## 16. 多个子命令

```python
index_parser = subparsers.add_parser("index")
index_parser.add_argument("path")

search_parser = subparsers.add_parser("search")
search_parser.add_argument("query")
```

支持：

```bash
knotrack index C:\Notes
knotrack search sqlite
```

---

## 17. `set_defaults()`

为子命令绑定处理函数。

```python
def run_index(args):
    print(args.path)
```

绑定：

```python
index_parser.set_defaults(
    func=run_index,
)
```

解析后：

```python
args.func
```

就是 `run_index`。

统一执行：

```python
args.func(args)
```

等价于：

```python
run_index(args)
```

---

## 18. 推荐的子命令分发模式

```python
def run_index(args):
    ...


def run_search(args):
    ...
```

绑定：

```python
index_parser.set_defaults(func=run_index)
search_parser.set_defaults(func=run_search)
```

统一解析与调用：

```python
args = parser.parse_args()
args.func(args)
```

比持续增加 `if/elif` 更适合扩展多个子命令。

---

## 19. `main()` 入口函数

CLI 通常封装为：

```python
def main():
    parser = argparse.ArgumentParser(...)
    ...
    args = parser.parse_args()
    args.func(args)
```

直接运行文件时：

```python
if __name__ == "__main__":
    main()
```

这部分属于 Python 程序入口语法，不属于 `argparse` 本身。

---

## 20. KnoTrack CLI 示例

```python
import argparse
from pathlib import Path

from .scanner import scan_doc


def run_index(args):
    root = args.path

    for doc in scan_doc(root):
        print(doc.path)


def run_search(args):
    print("search:", args.query)


def main():
    parser = argparse.ArgumentParser(
        prog="knotrack",
        description="Local knowledge base manager",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    index_parser = subparsers.add_parser(
        "index",
        help="Index documents",
    )

    index_parser.add_argument(
        "path",
        type=Path,
        help="Directory to index",
    )

    index_parser.set_defaults(
        func=run_index,
    )

    search_parser = subparsers.add_parser(
        "search",
        help="Search indexed documents",
    )

    search_parser.add_argument(
        "query",
        help="Search query",
    )

    search_parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Maximum number of results",
    )

    search_parser.set_defaults(
        func=run_search,
    )

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

支持：

```bash
knotrack index C:\Notes
knotrack search sqlite
knotrack search sqlite --limit 50
```

---

## 21. 数据流

```text
终端输入
knotrack index C:\Notes
        ↓
ArgumentParser
        ↓
subparsers
        ↓
index_parser
        ↓
path → Path("C:\\Notes")
        ↓
set_defaults(func=run_index)
        ↓
Namespace
        ↓
args.func(args)
        ↓
run_index(args)
```

---

## 22. `[project.scripts]`

这部分属于 Python 包配置，不属于 `argparse`，但用于把 CLI 暴露为终端命令。

`pyproject.toml`：

```toml
[project.scripts]
knotrack = "knotrack.cli:main"
```

含义：

```text
终端命令：knotrack
        ↓
模块：knotrack.cli
        ↓
函数：main()
```

修改后：

```bash
uv sync
```

运行：

```bash
uv run knotrack --help
```

激活虚拟环境后：

```bash
knotrack --help
```

---

## 23. 常用参数速查

| 参数 | 作用 |
|---|---|
| `prog` | 指定程序显示名称 |
| `description` | 程序说明 |
| `epilog` | 帮助信息尾部说明 |
| `type` | 参数类型转换 |
| `default` | 默认值 |
| `required` | 是否必填 |
| `help` | 参数帮助文本 |
| `metavar` | 帮助信息中的显示名称 |
| `choices` | 限定可选值 |
| `action` | 参数处理方式 |
| `nargs` | 参数值数量 |
| `dest` | 保存到 `Namespace` 中的属性名 |

---

## 24. 常用组合

### 路径参数

```python
parser.add_argument(
    "path",
    type=Path,
)
```

### 整数参数

```python
parser.add_argument(
    "--limit",
    type=int,
    default=20,
)
```

### 布尔开关

```python
parser.add_argument(
    "--verbose",
    action="store_true",
)
```

### 限定值

```python
parser.add_argument(
    "--format",
    choices=["text", "json"],
    default="text",
)
```

### 多个输入

```python
parser.add_argument(
    "files",
    nargs="+",
)
```

---

## 25. 推荐 CLI 模块结构

```text
cli.py
│
├── run_index(args)
├── run_search(args)
├── run_status(args)
│
└── main()
    │
    ├── ArgumentParser
    ├── add_subparsers
    ├── add_parser
    ├── add_argument
    ├── set_defaults
    ├── parse_args
    └── args.func(args)
```

业务逻辑放在独立模块：

```text
scanner.py
database.py
searcher.py
```

`cli.py` 主要负责：

```text
解析输入
→ 转换参数
→ 调用业务函数
→ 输出结果
```

---

## 26. 核心语法速记

```python
parser = argparse.ArgumentParser(...)
```

创建解析器。

```python
parser.add_argument(...)
```

定义参数。

```python
subparsers = parser.add_subparsers(...)
```

定义子命令集合。

```python
cmd_parser = subparsers.add_parser("index")
```

定义具体子命令。

```python
cmd_parser.add_argument("path")
```

定义子命令参数。

```python
cmd_parser.set_defaults(func=run_index)
```

绑定处理函数。

```python
args = parser.parse_args()
```

解析终端参数。

```python
args.path
```

读取参数值。

```python
args.func(args)
```

执行当前子命令对应函数。
