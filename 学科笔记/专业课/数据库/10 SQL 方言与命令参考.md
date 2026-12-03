---
tags: [数据库, 课程笔记, SQL]
source: "手写笔记 5–15、18–19、35"
---

# SQL 方言与命令参考

## 命令体系与语法索引

本章用于在写 SQL 时快速定位命令。正文 [[03 SQL 数据定义与数据更新]]、[[04 SQL 查询]] 和 [[05 视图、安全与完整性]] 给出完整示例与语义，本章聚焦语法骨架与跨数据库边界。以下以 PostgreSQL 18 为参考方言，并非对所有标准 SQL 或 DBMS 的逐字等价承诺。尖括号表示待替换内容，方括号表示可选语法，不应作为 SQL 字面字符输入。

| 类别 | 命令 | 作用 |
| --- | --- | --- |
| DDL | `CREATE SCHEMA` / `DROP SCHEMA` | 管理命名空间 |
| DDL | `CREATE TABLE` / `ALTER TABLE` / `DROP TABLE` | 定义、修改和删除基本表 |
| DDL | `CREATE VIEW` / `CREATE OR REPLACE VIEW` / `DROP VIEW` | 管理普通视图 |
| DDL | `CREATE INDEX` / `DROP INDEX` / `ALTER INDEX` | 管理索引 |
| DDL | `CREATE DOMAIN` / `ALTER DOMAIN` | 管理域约束 |
| DML | `INSERT INTO ... VALUES` / `INSERT INTO ... SELECT` | 插入数据 |
| DML | `UPDATE ... SET ... WHERE` | 修改行 |
| DML | `DELETE FROM ... WHERE` / `TRUNCATE` | 删除数据或清空表 |
| DQL | `SELECT ... FROM ... WHERE ...` | 查询数据 |
| DCL | `GRANT` / `REVOKE` / `CREATE ROLE` | 管理权限和角色 |
| TCL | `BEGIN` / `COMMIT` / `ROLLBACK` / `SAVEPOINT` | 管理事务 |
| 诊断 | `EXPLAIN` / `EXPLAIN ANALYZE` / `ANALYZE` | 计划检查与统计信息 |

```sql
CREATE TABLE t (
    id INTEGER PRIMARY KEY,
    code VARCHAR(20) NOT NULL UNIQUE,
    n NUMERIC(10,2) DEFAULT 0 CHECK(n>=0),
    parent_id INTEGER REFERENCES t(id) ON DELETE SET NULL
);
ALTER TABLE t ADD COLUMN note TEXT;
ALTER TABLE t RENAME COLUMN note TO description;
ALTER TABLE t ALTER COLUMN description SET NOT NULL;
ALTER TABLE t ALTER COLUMN description DROP NOT NULL;
ALTER TABLE t ADD CONSTRAINT ck_n CHECK (n<=1000);
ALTER TABLE t DROP CONSTRAINT ck_n;
ALTER TABLE t RENAME TO new_t;
CREATE INDEX idx_t_n ON new_t(n DESC);
ALTER INDEX idx_t_n RENAME TO idx_new_t_n;
DROP INDEX idx_new_t_n;
```

数据定义命令会检查依赖关系，部分命令还会重写表、锁表或改变索引。对已有大规模数据表执行类型修改、NOT NULL 增加、索引建立等操作前，应评估现存数据、锁等待与迁移策略。各系统对 DDL 事务支持不一致，不能依赖所有 DDL 都可以 ROLLBACK。

## 常用查询函数与高级命令补充

| 功能 | 示例 | 说明 |
| --- | --- | --- |
| 字符长度 | `CHAR_LENGTH(Sname)` | 字符个数，非必然字节数 |
| 大小写 | `LOWER(Sname)` / `UPPER(Sname)` | 受字符集与规则影响 |
| 子串 | `SUBSTRING(Sname FROM 1 FOR 2)` | 标准式写法，方言有差异 |
| 数值 | `ABS(x)` / `ROUND(x,2)` | 绝对值及舍入，类型有影响 |
| 类型转换 | `CAST(Grade AS INTEGER)` | 转换规则依赖类型 |
| 时间 | `CURRENT_DATE` / `CURRENT_TIMESTAMP` | 当前日期与时间 |
| 空值 | `COALESCE(Grade,0)` / `NULLIF(a,b)` | 缺省值与相等置空 |
| 条件 | `CASE WHEN Grade>=60 THEN 1 ELSE 0 END` | 条件表达式 |
| 聚合 | `COUNT` / `SUM` / `AVG` / `MIN` / `MAX` | 对输入集合或分组计算 |
| 窗口 | `ROW_NUMBER() OVER (...)` | 保留行粒度的计算 |

数据库可使用参数化语句而非字符串拼接传递输入。不同驱动采用不同占位符，例如 Python `sqlite3` 使用 `?`，psycopg 使用 `%s`，PostgreSQL 服务端预备语句使用 `$1`。值参数不能直接作为表名或列名，动态标识符应经过白名单和驱动提供的安全转义机制。下面为 PostgreSQL 语法示例：

```sql
PREPARE by_dept(VARCHAR) AS SELECT Sno,Sname FROM Student WHERE Sdept=$1;
EXECUTE by_dept('CS');
DEALLOCATE by_dept;
-- UPSERT：键冲突时更新指定列
INSERT INTO SC(Sno,Cno,Grade) VALUES ('00000001','C001',96)
ON CONFLICT (Sno,Cno) DO UPDATE SET Grade=EXCLUDED.Grade;
-- 取回插入/修改的行（PostgreSQL 扩展）
UPDATE SC SET Grade=90 WHERE Sno='00000002' AND Cno='C001'
RETURNING Sno,Cno,Grade;
```

## PostgreSQL、MySQL 与 SQLite 的常见差异

| 主题 | PostgreSQL 18 | MySQL 8.4 | SQLite |
| --- | --- | --- | --- |
| 命名空间 | `CREATE SCHEMA`，可设置 search_path | SCHEMA 与 DATABASE 同义 | 无独立 CREATE SCHEMA；可 ATTACH 数据库 |
| 自增键 | `GENERATED ... AS IDENTITY` | `AUTO_INCREMENT` | `INTEGER PRIMARY KEY`（普通 rowid 表）；AUTOINCREMENT 另有语义 |
| 限行 | `LIMIT` 或 `FETCH FIRST` | `LIMIT` | `LIMIT` |
| 列类型修改 | `ALTER COLUMN ... TYPE` | `MODIFY COLUMN` | 通常需重建表，无通用 ALTER TYPE |
| 删除索引 | `DROP INDEX idx` | `DROP INDEX idx ON t` | `DROP INDEX idx` |
| 全外连接 | `FULL OUTER JOIN` | 无直接 FULL OUTER JOIN | 3.39.0 起支持 |
| ANY / ALL 子查询比较 | 支持 | 支持 | 无直接量化比较语法 |
| 域类型 | `CREATE DOMAIN` | 无直接对应 | 无直接对应 |
| 用户与授权 | GRANT/REVOKE、角色 | GRANT/REVOKE、角色 | 无 SQL 用户/角色授权体系，依赖应用与文件权限 |
| 外码 | 默认检查 | InnoDB 支持，需检查配置与引擎 | 每个连接应显式 `PRAGMA foreign_keys=ON` |
| UPSERT | `ON CONFLICT` | `ON DUPLICATE KEY UPDATE` | `ON CONFLICT`（现代版本） |
| 索引组织 | 堆与索引分离为主 | InnoDB 主键聚簇 | rowid 表 B-tree 与二级索引 |
| 执行计划 | `EXPLAIN (ANALYZE, BUFFERS)` | `EXPLAIN ANALYZE` | `EXPLAIN QUERY PLAN` |

纸质笔记的 `CREATE [UNIQUE] [CLUSTER] INDEX` 属于教材式或特定产品语法。SQL Server 使用 `CREATE CLUSTERED INDEX`；PostgreSQL 使用 `CREATE INDEX` 后通过 `CLUSTER 表 USING 索引` 重排；InnoDB 依据主键等规则选择聚簇索引；SQLite 不提供通用 CLUSTERED INDEX 命令。视图替换在 PostgreSQL 中使用 `CREATE OR REPLACE VIEW`（存在列形状限制），SQLite 通常需要删除并重新创建视图。`ALTER VIEW` 不是跨数据库通用的修改 SELECT 定义方式。

> [!tip] 实验入口
> `实验/verify_sql.py` 使用 Python 标准库 sqlite3 执行可移植核心查询并验证预期结果；`实验/01_schema_postgresql.sql` 与 `实验/02_queries_postgresql.sql` 提供 PostgreSQL 独立运行脚本。不同方言专有命令不混入 SQLite 测试。

参考：[PostgreSQL 18 SQL Commands](https://www.postgresql.org/docs/18/sql-commands.html)，[MySQL 8.4 CREATE INDEX](https://dev.mysql.com/doc/refman/8.4/en/create-index.html)，[MySQL InnoDB Index Types](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html)，[SQLite SQL Language](https://www.sqlite.org/lang.html)。
