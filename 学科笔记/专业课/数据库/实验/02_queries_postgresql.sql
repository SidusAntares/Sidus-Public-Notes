SET search_path TO db_course_lab, public;
-- 预期 2 行
SELECT Sno,Sname FROM Student WHERE Sdept='CS' ORDER BY Sno;
-- 预期 C001:2/91.5, C002:1/82
SELECT Cno,COUNT(*) AS n,AVG(Grade) AS avg_grade FROM SC GROUP BY Cno ORDER BY Cno;
-- 预期 3 人，其中王五计数为 0
SELECT s.Sno,s.Sname,COUNT(e.Cno) AS n FROM Student s LEFT JOIN SC e USING(Sno)
GROUP BY s.Sno,s.Sname ORDER BY s.Sno;
-- 自连接：C002 的先修为数据库
SELECT c.Cno,p.Cname FROM Course c LEFT JOIN Course p ON c.Cpno=p.Cno ORDER BY c.Cno;
-- 相关子查询：张三 C001、李四 C001
SELECT x.Sno,x.Cno FROM SC x WHERE Grade >= (SELECT AVG(y.Grade) FROM SC y WHERE y.Sno=x.Sno) ORDER BY x.Sno,x.Cno;
-- ANY / ALL：本数据只有一名 EE 学生，结果相同
SELECT Sno FROM Student WHERE Sage > ANY (SELECT Sage FROM Student WHERE Sdept='EE') ORDER BY Sno;
SELECT Sno FROM Student WHERE Sage > ALL (SELECT Sage FROM Student WHERE Sdept='EE') ORDER BY Sno;
-- 预期仅张三
SELECT s.Sno,s.Sname FROM Student s WHERE NOT EXISTS (
SELECT 1 FROM Course c WHERE NOT EXISTS (SELECT 1 FROM SC e WHERE e.Sno=s.Sno AND e.Cno=c.Cno));
-- 预期仅张三
SELECT Sno FROM SC WHERE Cno='C001' INTERSECT SELECT Sno FROM SC WHERE Cno='C002';
-- 每门课排序
SELECT Sno,Cno,Grade, RANK() OVER(PARTITION BY Cno ORDER BY Grade DESC NULLS LAST) AS rnk FROM SC ORDER BY Cno,rnk;
EXPLAIN (ANALYZE, BUFFERS) SELECT Sno,Grade FROM SC WHERE Cno='C001' ORDER BY Grade DESC;
BEGIN;
UPDATE SC SET Grade=90 WHERE Sno='00000002' AND Cno='C001';
SAVEPOINT sp;
UPDATE SC SET Grade=99 WHERE Sno='00000002' AND Cno='C001';
ROLLBACK TO SAVEPOINT sp;
SELECT Grade FROM SC WHERE Sno='00000002' AND Cno='C001'; -- 90
ROLLBACK; -- 恢复初始 88
