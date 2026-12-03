---
tags: [数据库, 课程笔记, SQL]
source: "手写笔记 7–12、15"
---

# SQL 查询

## 查询块、过滤、排序与聚合

SELECT 查询块由投影列表、输入关系、过滤条件、分组与结果排序组成。其逻辑语义可概括为 `FROM / JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → OFFSET / LIMIT 或 FETCH`。该顺序用于理解名称可见性和结果含义，不代表数据库必须逐步物化执行；优化器可以选择等价物理计划。SELECT 列表可包含列名、表达式、函数和别名，`SELECT *` 展开列，默认 ALL 保留重复行，DISTINCT 对完整结果行去重而不是单独对某个属性去重。未指定 ORDER BY 时结果无可靠顺序。

```sql
SELECT Sno, Sname AS Name, 2026-Sage AS ApproxBirthYear
FROM Student WHERE Sdept='CS' ORDER BY Sage DESC, Sno ASC;
SELECT DISTINCT Sdept FROM Student;
SELECT * FROM Student WHERE Sage BETWEEN 18 AND 22;
SELECT * FROM Student WHERE Sdept IN ('CS','EE');
SELECT * FROM Student WHERE Sname LIKE '张%';
SELECT * FROM Student WHERE Sname LIKE '_三';
SELECT * FROM Student WHERE Email LIKE '%!_%' ESCAPE '!';
SELECT * FROM Student WHERE Email IS NULL;
SELECT * FROM Student WHERE (Sdept='CS' OR Sdept='EE') AND Sage>=20;
SELECT * FROM SC ORDER BY Grade DESC NULLS LAST, Sno, Cno
FETCH FIRST 5 ROWS ONLY;
```

BETWEEN 包含两端，NOT BETWEEN 表达区间外的情况；IN 对离散值集合或子查询结果做成员判断。LIKE 的 `%` 表示零个或多个字符，`_` 表示任意单字符，ESCAPE 可指定转义字符以匹配字面通配符。字符串大小写与排序受数据库及 collation 影响。AND 优先于 OR，NOT 优先于 AND，复杂条件应显式使用括号。NULL 表示缺失或未知，不等价于 0 或空字符串。普通比较涉及 NULL 时通常返回 UNKNOWN，WHERE 和 HAVING 仅保留 TRUE。`= NULL` 与 `<> NULL` 不用于空值判断。

| p | NOT p | p AND TRUE | p OR FALSE |
| --- | --- | --- | --- |
| TRUE | FALSE | TRUE | TRUE |
| FALSE | TRUE | FALSE | FALSE |
| UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

另外 `FALSE AND UNKNOWN=FALSE`，`TRUE OR UNKNOWN=TRUE`。可用 COALESCE 返回第一个非 NULL 值、NULLIF 在两值相等时返回 NULL，CASE 构造条件表达式。

```sql
SELECT Sno, Cno, COALESCE(Grade,0) AS ShownGrade,
       CASE WHEN Grade IS NULL THEN '未录入'
            WHEN Grade>=60 THEN '通过' ELSE '未通过' END AS Status
FROM SC;
SELECT COUNT(*) AS Rows, COUNT(Grade) AS Graded,
       COUNT(DISTINCT Sno) AS Students, AVG(Grade), SUM(Grade),
       MIN(Grade), MAX(Grade) FROM SC;
SELECT Sno, COUNT(*) AS CourseCount, AVG(Grade) AS AvgGrade
FROM SC WHERE Grade IS NOT NULL
GROUP BY Sno HAVING COUNT(*)>=2 ORDER BY AvgGrade DESC;
```

COUNT(*) 计算所有输入行，COUNT(expr) 计算非 NULL 值数，COUNT(DISTINCT expr) 对非空值去重后计数。SUM、AVG、MIN、MAX 通常忽略 NULL，空输入的 COUNT 返回 0，其他上述聚合返回 NULL。GROUP BY 按指定列的值形成分组（NULL 也可构成一组）；无 GROUP BY 的聚合将整体视为一组。标准可移植写法要求非聚合输出表达式来自分组列；某些系统在能证明函数依赖时允许例外。WHERE 过滤聚合之前的行，HAVING 过滤聚合后的组。列别名可用于 ORDER BY，但同层 WHERE 不应依赖 SELECT 中定义的别名，GROUP BY/HAVING 的别名规则因方言而异。

## 连接、子查询与集合运算

连接将不同关系的行按谓词组合。INNER JOIN 仅保留匹配对，LEFT JOIN 保留左侧所有行，RIGHT JOIN 保留右侧，FULL OUTER JOIN 保留两侧未匹配行。CROSS JOIN 产生笛卡尔积；旧式 `FROM R,S WHERE ...` 可表达内连接，但显式 JOIN 更容易分辨连接条件与过滤条件。`USING (Sno)` 在双方同名列上等值连接，并合并该公共列；`NATURAL JOIN` 对所有同名列自动匹配，模式变动时语义可能改变。

```sql
SELECT s.Sno,s.Sname,e.Cno,e.Grade
FROM Student AS s JOIN SC AS e ON s.Sno=e.Sno
WHERE e.Cno='C001' AND e.Grade>90;
SELECT c.Cno,c.Cname,p.Cname AS Prerequisite
FROM Course AS c LEFT JOIN Course AS p ON c.Cpno=p.Cno;
SELECT s.Sno,s.Sname,e.Cno
FROM Student AS s LEFT JOIN SC AS e
ON s.Sno=e.Sno AND e.Cno='C001';
SELECT s.Sno,COUNT(e.Cno) AS Courses
FROM Student AS s LEFT JOIN SC AS e ON s.Sno=e.Sno
GROUP BY s.Sno;
```

外连接先按 ON 确定匹配，再为未匹配行补 NULL。若将右侧课程条件从 ON 移至 WHERE，则未匹配行中的 NULL 不能使谓词为 TRUE，左外连接可能退化为内连接的效果。统计未选课学生时 COUNT(e.Cno) 为 0，而 COUNT(*) 至少为 1。自连接使用不同别名区分同一个关系的两个角色，不能把表的原名与已经定义的别名混用。

子查询可以出现在 WHERE、HAVING、FROM 或 SELECT 中。非相关子查询不引用外层变量，相关子查询引用外层当前行；逻辑上可以按每个外层行理解，优化器可能通过去相关、半连接或反连接避免重复执行。标量子查询要求最多一行一列，零行得到 NULL，多行通常报错（SQLite 的行为有差异）。IN、ANY/SOME、ALL 和 EXISTS 分别表达成员关系、存在量化、全称量化和存在性。

```sql
SELECT Sno,Sname FROM Student
WHERE Sdept IN (SELECT Sdept FROM Student WHERE Sname='张三');
SELECT x.Sno,x.Cno,x.Grade FROM SC AS x
WHERE x.Grade >= (SELECT AVG(y.Grade) FROM SC AS y WHERE y.Sno=x.Sno);
SELECT Sno,Sage FROM Student WHERE Sage < ANY
    (SELECT Sage FROM Student WHERE Sdept='EE');
SELECT Sno,Sage FROM Student WHERE Sage < ALL
    (SELECT Sage FROM Student WHERE Sdept='EE');
SELECT s.Sno,s.Sname FROM Student AS s
WHERE EXISTS (SELECT 1 FROM SC AS e WHERE e.Sno=s.Sno AND e.Cno='C001');
SELECT s.Sno,s.Sname FROM Student AS s
WHERE NOT EXISTS (SELECT 1 FROM SC AS e WHERE e.Sno=s.Sno);
-- 选修全部课程的学生（关系除法）
SELECT s.Sno,s.Sname FROM Student AS s
WHERE NOT EXISTS (
  SELECT 1 FROM Course AS c WHERE NOT EXISTS (
    SELECT 1 FROM SC AS e WHERE e.Sno=s.Sno AND e.Cno=c.Cno
  )
);
```

`= ANY` 与 IN 等价，`<> ALL` 与 NOT IN 等价；空集合上的 ANY 为 FALSE、ALL 为 TRUE。ANY/ALL 受 NULL 影响，不能无条件改成 MAX/MIN 比较，因为空集和 NULL 的语义可能不同。NOT IN 若右部含 NULL，可能使原本期望保留的行结果变为 UNKNOWN；对于反连接优先明确使用 NOT EXISTS。EXISTS 只判断是否存在行，SELECT 列表一般不影响存在性。双层 NOT EXISTS 表达不存在尚未选修的课程；课程表为空时保留全部学生，与从 Student 取候选者的全称语义一致。

```sql
SELECT Sno FROM SC WHERE Cno='C001'
UNION SELECT Sno FROM SC WHERE Cno='C002';
SELECT Sno FROM SC WHERE Cno='C001'
INTERSECT SELECT Sno FROM SC WHERE Cno='C002';
SELECT Sno FROM SC WHERE Cno='C001'
EXCEPT SELECT Sno FROM SC WHERE Cno='C002';
SELECT d.Sno,d.AvgGrade FROM (
  SELECT Sno,AVG(Grade) AS AvgGrade FROM SC GROUP BY Sno
) AS d WHERE d.AvgGrade>=85;
```

集合运算要求对应列数量相同、类型可兼容，默认去重，ALL 版本保留多重集语义。最终 ORDER BY 通常作用于整个复合查询，局部排序与限行需要按照方言使用括号或派生表。

## 扩展查询：公共表表达式与窗口函数

> [!note] 联网补充范围
> CTE、窗口函数和条件聚合属于纸质笔记之外的实用扩展，不预设为课堂考试内容。

```sql
WITH avg_by_student AS (
  SELECT Sno, AVG(Grade) AS avg_grade FROM SC GROUP BY Sno
)
SELECT s.Sname,a.avg_grade FROM Student s
JOIN avg_by_student a ON s.Sno=a.Sno;
SELECT Sno,Cno,Grade,
       ROW_NUMBER() OVER (PARTITION BY Cno ORDER BY Grade DESC NULLS LAST,Sno) AS rn,
       RANK() OVER (PARTITION BY Cno ORDER BY Grade DESC NULLS LAST) AS rnk,
       AVG(Grade) OVER (PARTITION BY Cno) AS course_avg
FROM SC;
SELECT Cno, SUM(CASE WHEN Grade>=60 THEN 1 ELSE 0 END) AS passed
FROM SC GROUP BY Cno;
```

CTE 为查询内部的关系表达式提供名称，能够组织复杂查询和递归查询，不保证一定物化。窗口函数对分区内多行计算，但仍保留输入行的粒度；ROW_NUMBER 生成连续序号，RANK 对并列值赋相同名次并留下间隔，DENSE_RANK 不留间隔。若需筛选窗口计算结果，通常在外层查询中添加 WHERE。索引能否支持查询取决于谓词、排序、数据分布与优化器代价，而不是 SQL 语句的书写形式本身。

参考补充：[PostgreSQL SQL 语言](https://www.postgresql.org/docs/18/sql.html)，[SQL 命令索引](https://www.postgresql.org/docs/18/sql-commands.html)。
