# Python `sqlite3` 库笔记

## 1. 基本定位

`sqlite3` 是 Python 标准库，用于操作 SQLite 数据库。

```python
import sqlite3
```

SQLite 特点：

- 数据库通常保存为单个文件，如 `knotrack.db`
- 无需独立数据库服务器
- 支持 SQL、事务、索引、约束
- 适合本地应用、小型系统、测试、缓存和嵌入式数据库

---

## 2. 基本工作流程

```text
sqlite3.connect()
        ↓
Connection
        ↓
execute SQL
        ↓
Cursor
        ↓
fetchone() / fetchall()
        ↓
commit() / rollback()
        ↓
close()
```

最小示例：

```python
import sqlite3

conn = sqlite3.connect("knotrack.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    path TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL
)
""")

conn.execute(
    "INSERT INTO documents (path, title) VALUES (?, ?)",
    ("notes/test.md", "test"),
)

conn.commit()

rows = conn.execute(
    "SELECT id, path, title FROM documents"
).fetchall()

conn.close()
```

---

## 3. `sqlite3.connect()`

### 3.1 打开或创建数据库

```python
conn = sqlite3.connect("knotrack.db")
```

```text
文件存在 → 打开数据库
文件不存在 → 创建数据库文件
```

指定相对路径：

```python
conn = sqlite3.connect("data/knotrack.db")
```

指定绝对路径：

```python
conn = sqlite3.connect(r"D:\data\knotrack.db")
```

配合 `Path`：

```python
from pathlib import Path
import sqlite3

db_path = Path("data") / "knotrack.db"

db_path.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(db_path)
```

> SQLite 可以创建数据库文件，但不会自动创建不存在的父目录。

### 3.2 内存数据库

```python
conn = sqlite3.connect(":memory:")
```

特点：

- 数据库只存在于内存
- `Connection` 关闭后数据消失
- 常用于测试

---

## 4. `Connection`

`sqlite3.connect()` 返回 `Connection` 对象。

| 方法 / 属性 | 作用 |
|---|---|
| `conn.execute()` | 执行一条 SQL |
| `conn.executemany()` | 对多组参数执行同一 SQL |
| `conn.executescript()` | 执行多条 SQL |
| `conn.commit()` | 提交事务 |
| `conn.rollback()` | 回滚事务 |
| `conn.close()` | 关闭连接 |
| `conn.cursor()` | 创建 Cursor |
| `conn.row_factory` | 控制查询行的返回形式 |

---

## 5. `execute()`

基本形式：

```python
cursor = conn.execute(sql, parameters)
```

例如：

```python
cursor = conn.execute(
    "SELECT id, title FROM documents WHERE id = ?",
    (1,),
)
```

`execute()` 返回 `Cursor` 对象。

---

## 6. 参数绑定 `?`

推荐：

```python
conn.execute(
    "SELECT * FROM documents WHERE path = ?",
    (path,),
)
```

不推荐：

```python
conn.execute(
    f"SELECT * FROM documents WHERE path = '{path}'"
)
```

原因：

- 自动处理特殊字符
- 避免 SQL 注入
- SQL 结构与数据分离

多个参数：

```python
conn.execute(
    """
    INSERT INTO documents (
        path,
        title,
        content
    )
    VALUES (?, ?, ?)
    """,
    (
        path,
        title,
        content,
    ),
)
```

单个参数必须写成单元素元组：

```python
("hello",)
```

而不是：

```python
("hello")
```

---

## 7. Cursor

查询 SQL 通常返回 `Cursor`：

```python
cursor = conn.execute(
    "SELECT id, path, title FROM documents"
)
```

| 方法 | 作用 |
|---|---|
| `fetchone()` | 获取下一行 |
| `fetchmany(n)` | 获取接下来 `n` 行 |
| `fetchall()` | 获取所有剩余行 |
| `execute()` | 执行 SQL |
| `executemany()` | 批量执行 |

### 7.1 `fetchone()`

```python
row = cursor.fetchone()
```

可能得到：

```python
(1, "notes/a.md", "A")
```

没有结果时返回：

```python
None
```

### 7.2 `fetchall()`

```python
rows = cursor.fetchall()
```

返回所有剩余结果：

```python
[
    (1, "notes/a.md", "A"),
    (2, "notes/b.md", "B"),
    (3, "notes/c.md", "C"),
]
```

---

## 8. `sqlite3.Row`

默认查询结果是 tuple：

```python
row[0]
row[1]
row[2]
```

设置：

```python
conn.row_factory = sqlite3.Row
```

之后：

```python
row = conn.execute(
    "SELECT id, path, title FROM documents"
).fetchone()

print(row["id"])
print(row["path"])
print(row["title"])
```

---

## 9. 创建表

```python
conn.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    path TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    size INTEGER NOT NULL
)
""")
```

| 约束 | 作用 |
|---|---|
| `PRIMARY KEY` | 主键 |
| `NOT NULL` | 不允许为空 |
| `UNIQUE` | 值不能重复 |
| `DEFAULT` | 默认值 |
| `CHECK` | 条件约束 |
| `FOREIGN KEY` | 外键约束 |

---

## 10. 插入、查询、更新、删除

### INSERT

```python
conn.execute(
    """
    INSERT INTO documents (
        path,
        title,
        content
    )
    VALUES (?, ?, ?)
    """,
    (
        path,
        title,
        content,
    ),
)

conn.commit()
```

### SELECT

```python
rows = conn.execute(
    "SELECT id, path, title FROM documents"
).fetchall()
```

条件查询：

```python
row = conn.execute(
    "SELECT * FROM documents WHERE path = ?",
    (path,),
).fetchone()
```

判断是否存在：

```python
row = conn.execute(
    "SELECT 1 FROM documents WHERE path = ?",
    (path,),
).fetchone()

exists = row is not None
```

### UPDATE

```python
conn.execute(
    """
    UPDATE documents
    SET title = ?, content = ?
    WHERE path = ?
    """,
    (
        title,
        content,
        path,
    ),
)

conn.commit()
```

### DELETE

```python
conn.execute(
    "DELETE FROM documents WHERE path = ?",
    (path,),
)

conn.commit()
```

---

## 11. UPSERT

用于：

```text
记录不存在 → INSERT
记录已存在 → UPDATE
```

```python
conn.execute(
    """
    INSERT INTO documents (
        path,
        title,
        content
    )
    VALUES (?, ?, ?)

    ON CONFLICT(path)
    DO UPDATE SET
        title = excluded.title,
        content = excluded.content
    """,
    (
        path,
        title,
        content,
    ),
)
```

`excluded.title` 表示本次原本准备插入的 `title`。

前提：

```sql
path TEXT UNIQUE
```

或 `path` 为主键。

---

## 12. `executemany()`

批量执行同一 SQL：

```python
docs = [
    ("a.md", "A"),
    ("b.md", "B"),
    ("c.md", "C"),
]

conn.executemany(
    """
    INSERT INTO documents (path, title)
    VALUES (?, ?)
    """,
    docs,
)

conn.commit()
```

---

## 13. 事务

基本形式：

```python
try:
    conn.execute(...)
    conn.execute(...)
    conn.commit()

except sqlite3.Error:
    conn.rollback()
    raise
```

```text
所有操作成功 → commit()
发生异常 → rollback()
```

### `commit()`

```python
conn.commit()
```

提交当前事务中的数据库修改。

### `rollback()`

```python
conn.rollback()
```

撤销当前尚未提交的事务修改。

---

## 14. `close()`

```python
conn.close()
```

作用：

- 关闭数据库连接
- 释放文件句柄
- 释放 SQLite 连接相关资源
- 释放数据库锁和内部状态

`close()` 不等价于 `commit()`。

修改数据后应显式：

```python
conn.commit()
conn.close()
```

---

## 15. `with` 与 Connection

```python
with sqlite3.connect("knotrack.db") as conn:
    conn.execute(...)
```

`Connection` 上下文管理器主要管理事务：

```text
正常退出 → commit
异常退出 → rollback
```

不是单纯用于自动 `close()`。

---

## 16. `sqlite_master`

### 16.1 作用

`sqlite_master` 是 SQLite 的系统 schema 表，用于记录数据库中的 schema 对象。

常见对象：

```text
table
index
view
trigger
```

常见字段：

| 字段 | 含义 |
|---|---|
| `type` | 对象类型 |
| `name` | 对象名称 |
| `tbl_name` | 所属表 |
| `rootpage` | 根 B-Tree 页号 |
| `sql` | 创建该对象的 SQL |

查询：

```python
rows = conn.execute(
    "SELECT type, name, tbl_name, sql FROM sqlite_master"
).fetchall()
```
>[!Important]
>如果使用双引号还想换行，则使用多个字符串，括号内“a” “b”会被自动拼接为“ab”，因此需要注意空格，而使用三引号，换行在sql中相当于空格。\为python显示换行
### 16.2 判断表是否存在

```python
row = conn.execute(
    """
    SELECT 1
    FROM sqlite_master
    WHERE type = 'table'
      AND name = ?
    """,
    ("documents",),
).fetchone()

exists = row is not None
```

封装：

```python
def table_exists(conn, table_name: str) -> bool:
    row = conn.execute(
        """
        SELECT 1
        FROM sqlite_master
        WHERE type = 'table'
          AND name = ?
        """,
        (table_name,),
    ).fetchone()

    return row is not None
```

### 16.3 查看所有表

```python
rows = conn.execute(
    """
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
    """
).fetchall()
```

### 16.4 查看建表 SQL

```python
row = conn.execute(
    """
    SELECT sql
    FROM sqlite_master
    WHERE type = 'table'
      AND name = ?
    """,
    ("documents",),
).fetchone()
```

### 16.5 `sqlite_schema`

现代 SQLite 中：

```text
sqlite_schema
```

是 schema 表的正式名称。

```text
sqlite_master
```

仍保留作为历史兼容名称。

通常可等价使用：

```sql
SELECT * FROM sqlite_master;
SELECT * FROM sqlite_schema;
```

---

## 17. `CREATE TABLE IF NOT EXISTS`

如果需求只是：

```text
表不存在 → 创建
表已存在 → 保持原样
```

无需先查 `sqlite_master`：

```python
conn.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    path TEXT UNIQUE
)
""")
```

`sqlite_master` 更适合：

- 检查 schema
- 判断对象是否存在
- 查看数据库结构
- 做迁移或诊断

---

## 18. `PRAGMA table_info`

查看表字段信息：

```python
rows = conn.execute(
    "PRAGMA table_info(documents)"
).fetchall()
```

返回信息包含：

```text
cid
name
type
notnull
dflt_value
pk
```

用途：

- 检查字段名称
- 检查字段类型
- 检查 `NOT NULL`
- 检查默认值
- 检查主键

### `sqlite_master` 与 `PRAGMA table_info`

```text
sqlite_master
    ↓
数据库有哪些表、索引、视图、触发器
    ↓
schema 对象级信息

PRAGMA table_info(table)
    ↓
某一张表有哪些字段
    ↓
列级信息
```

---

## 19. 常用 SQLite 数据类型

| SQLite 类型 | 常见 Python 类型 |
|---|---|
| `INTEGER` | `int` |
| `REAL` | `float` |
| `TEXT` | `str` |
| `BLOB` | `bytes` |
| `NULL` | `None` |

`Path` 通常转换为字符串后保存：

```python
str(path)
```

数据库：

```sql
TEXT
```

读取后：

```python
Path(row["path"])
```

---

## 20. 异常

| 异常 | 含义 |
|---|---|
| `sqlite3.Error` | SQLite 异常基类 |
| `sqlite3.DatabaseError` | 数据库相关错误 |
| `sqlite3.OperationalError` | SQL、锁、文件等操作错误 |
| `sqlite3.IntegrityError` | UNIQUE、FOREIGN KEY 等约束错误 |
| `sqlite3.ProgrammingError` | API 使用方式错误 |

统一处理：

```python
try:
    conn.execute(...)
    conn.commit()

except sqlite3.Error:
    conn.rollback()
    raise
```

唯一约束错误：

```python
try:
    conn.execute(...)

except sqlite3.IntegrityError:
    ...
```

---

## 21. 数据库文件存在 ≠ 表存在

```python
db_path.exists()
```

只判断数据库文件是否存在。

查询 `sqlite_master` 才能判断数据库内部是否存在某张表。

```text
Path.exists()
    ↓
数据库文件是否存在

sqlite_master
    ↓
数据库内部是否存在某张表
```

数据库初始化通常直接使用：

```sql
CREATE TABLE IF NOT EXISTS
```

---

## 22. 索引

```python
conn.execute("""
CREATE INDEX IF NOT EXISTS idx_documents_title
ON documents(title)
""")
```

索引用于提高查询速度，但会增加：

- 写入成本
- 数据库空间

常用于经常出现在：

```sql
WHERE
ORDER BY
JOIN
```

中的字段。

---

## 23. `lastrowid`

插入后获取新记录的 rowid：

```python
cursor = conn.execute(
    "INSERT INTO documents (path, title) VALUES (?, ?)",
    ("a.md", "A"),
)

print(cursor.lastrowid)
```

---

## 24. `rowcount`

```python
cursor = conn.execute(
    "DELETE FROM documents WHERE path = ?",
    (path,),
)

print(cursor.rowcount)
```

用于查看本次修改影响的行数。

---

## 25. 常用速查

| 需求 | 写法 |
|---|---|
| 打开数据库 | `sqlite3.connect(path)` |
| 内存数据库 | `sqlite3.connect(":memory:")` |
| 执行 SQL | `conn.execute(sql, params)` |
| 批量执行 | `conn.executemany(sql, data)` |
| 获取一行 | `cursor.fetchone()` |
| 获取全部 | `cursor.fetchall()` |
| 提交 | `conn.commit()` |
| 回滚 | `conn.rollback()` |
| 关闭 | `conn.close()` |
| 按字段名访问 | `conn.row_factory = sqlite3.Row` |
| 判断表存在 | 查询 `sqlite_master` |
| 查看所有表 | 查询 `sqlite_master` |
| 查看字段 | `PRAGMA table_info(table)` |
| 创建表 | `CREATE TABLE IF NOT EXISTS` |
| 批量插入 | `executemany()` |
| 插入或更新 | `ON CONFLICT ... DO UPDATE` |

---

## 26. 推荐基础模板

```python
from pathlib import Path
import sqlite3


def connect_db(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY,
        path TEXT NOT NULL UNIQUE,
        title TEXT NOT NULL,
        content TEXT NOT NULL,
        size INTEGER NOT NULL
    )
    """)

    conn.commit()
```

使用：

```python
db_path = Path("data") / "knotrack.db"

conn = connect_db(db_path)

try:
    init_db(conn)

    rows = conn.execute(
        "SELECT * FROM documents"
    ).fetchall()

finally:
    conn.close()
```

---

## 27. KnoTrack 中的类型边界

推荐保持：

```text
Python 模型
ScanDoc.path
    ↓
Path

写入 SQLite
    ↓
str(path)

SQLite
documents.path
    ↓
TEXT

读取 SQLite
    ↓
Path(row["path"])
```

避免在程序内部混用 `Path` 和 `str`。
