---
tags: [数据库, 课程笔记, SQL]
source: "手写笔记 5–7、13、19"
---

# SQL 数据定义与数据更新

## SQL 对象、数据类型与约束

SQL 是声明式语言，描述所需数据及其约束而不是具体访问步骤。DDL（数据定义语言）建立、修改和删除模式对象；DML（数据操纵语言）包含查询与更新，教学中也常把 SELECT 单列为 DQL；DCL 管理授权，TCL 管理事务。模式（schema）是数据库中的命名空间，不应与关系模式或物理存储混淆。以下例子采用 PostgreSQL 18 语法和 Student–Course–SC 结构；通用部分可移植到多数关系数据库，差异在 [[10 SQL 方言与命令参考]] 单列。

```sql
CREATE SCHEMA teaching AUTHORIZATION CURRENT_USER;
SET search_path TO teaching, public;
CREATE TABLE Student (
    Sno CHAR(8) PRIMARY KEY,
    Sname VARCHAR(40) NOT NULL,
    Sage SMALLINT CHECK (Sage BETWEEN 0 AND 120),
    Sdept VARCHAR(20) NOT NULL,
    Email VARCHAR(100) UNIQUE
);
CREATE TABLE Course (
    Cno CHAR(4) PRIMARY KEY,
    Cname VARCHAR(80) NOT NULL,
    Cpno CHAR(4) REFERENCES Course(Cno) ON DELETE SET NULL,
    Credit NUMERIC(3,1) DEFAULT 3.0 CHECK (Credit > 0)
);
CREATE TABLE SC (
    Sno CHAR(8), Cno CHAR(4),
    Grade NUMERIC(5,2),
    CONSTRAINT pk_sc PRIMARY KEY (Sno,Cno),
    CONSTRAINT ck_grade CHECK (Grade BETWEEN 0 AND 100),
    CONSTRAINT fk_sc_s FOREIGN KEY (Sno) REFERENCES Student(Sno)
      ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_sc_c FOREIGN KEY (Cno) REFERENCES Course(Cno)
      ON DELETE RESTRICT
);
```

CHAR 为定长字符类型，VARCHAR 为变长字符类型；INTEGER、SMALLINT、BIGINT 用于整数，NUMERIC(p,s) 表示精确十进制数（p 为总精度，s 为小数位数），REAL/DOUBLE PRECISION 为近似浮点数，DATE/TIME/TIMESTAMP 表示日期与时间，BOOLEAN 表示逻辑值。金额和精确成绩宜使用 NUMERIC。PRIMARY KEY 将唯一性与非空性结合，一张表只能定义一个主码约束，但可由多列构成。UNIQUE 约束允许按 DBMS 的 NULL 规则出现空值，NOT NULL 单独禁止空值。CHECK 对值域或行内条件进行约束，其表达式为 UNKNOWN 时通常不拒绝记录，因此成绩列若必须存在还需 NOT NULL。DEFAULT 在省略列或显式 DEFAULT 时提供默认值，不自动替换显式 NULL。

表级约束适合表达复合主码、复合外码或跨列条件。外码引用的目标列必须具有适当的唯一性约束；`ON DELETE` 与 `ON UPDATE` 决定被引用行删除或键修改时的行为。CASCADE 传播修改，SET NULL 置空，SET DEFAULT 置默认值（仍须满足约束），RESTRICT 拒绝操作，NO ACTION 按约束检查时机处理。被引用目标与引用端的操作方向不可颠倒；删除 SC 行不会因为 SC 的外码自动删除 Student。

```sql
ALTER TABLE Student ADD COLUMN Phone VARCHAR(30);
ALTER TABLE Student ALTER COLUMN Phone TYPE VARCHAR(50);
ALTER TABLE Student ADD CONSTRAINT ck_phone CHECK (length(Phone) >= 6);
ALTER TABLE Student DROP CONSTRAINT ck_phone;
ALTER TABLE Student ALTER COLUMN Sdept SET DEFAULT 'CS';
ALTER TABLE Student ALTER COLUMN Sdept DROP DEFAULT;
ALTER TABLE Student DROP COLUMN Phone;
-- 对依赖对象明确选择策略（危险操作，勿直接执行）
-- DROP TABLE Student RESTRICT;
-- DROP SCHEMA teaching CASCADE;
```

RESTRICT 仅在存在阻碍删除的依赖对象时拒绝，CASCADE 按依赖规则删除相关对象；它不等同于外码的 ON DELETE CASCADE。删除表会删除定义与数据，`DELETE FROM` 保留表结构。`TRUNCATE` 快速清空表且具体锁、事务及外码行为因系统而异。索引与视图也通过 CREATE/DROP 管理，详见 [[05 视图、安全与完整性]] 和 [[07 索引结构与访问代价]]。

## 插入、修改、删除与事务边界

```sql
INSERT INTO Student(Sno,Sname,Sage,Sdept) VALUES
    ('00000001','张三',20,'CS'),
    ('00000002','李四',21,'CS'),
    ('00000003','王五',19,'EE');
INSERT INTO Course(Cno,Cname,Credit) VALUES
    ('C001','数据库',3),('C002','计算机网络',3);
INSERT INTO SC(Sno,Cno,Grade) VALUES
    ('00000001','C001',95),('00000001','C002',82),
    ('00000002','C001',88);
CREATE TABLE Excellent(Sno CHAR(8),Cno CHAR(4));
INSERT INTO Excellent(Sno,Cno)
SELECT Sno,Cno FROM SC WHERE Grade >= 90;
UPDATE SC SET Grade = Grade + 2 WHERE Cno='C002' AND Grade <= 98;
DELETE FROM Excellent WHERE Cno='C001';
```

INSERT 的目标列数、顺序与类型必须和 VALUES 或 SELECT 结果对应。显式写出列名可避免模式变化导致插入错误；被省略的列由默认值或 NULL 填充，并检查完整性约束。UPDATE 对所有满足 WHERE 的行执行赋值，右部表达式基于更新规则计算，不写 WHERE 意味着全表修改。DELETE 对符合谓词的行执行删除，未指定 WHERE 时删除全部行。更新过程中触发的外码动作、唯一性检查和触发器均可能导致语句失败。

```sql
BEGIN;
UPDATE SC SET Grade=90 WHERE Sno='00000002' AND Cno='C001';
SAVEPOINT changed_grade;
UPDATE SC SET Grade=91 WHERE Sno='00000002' AND Cno='C001';
ROLLBACK TO SAVEPOINT changed_grade;
COMMIT;
-- ROLLBACK 可撤销未提交的事务
```

> [!tip] 安全更新习惯
> 先使用相同的 WHERE 条件执行 SELECT，确认影响的行，再在事务内执行更新或删除。保存点只撤销保存点后的操作，不等价于提交。事务原理参见 [[09 事务、并发控制与恢复]]。

参考补充：[PostgreSQL 18 SQL 命令](https://www.postgresql.org/docs/18/sql-commands.html)，[SQL 语言](https://www.postgresql.org/docs/18/sql.html)。
