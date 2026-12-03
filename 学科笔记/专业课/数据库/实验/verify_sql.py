"""Python 3 + sqlite3；仅内存数据库，不需要安装第三方库。"""
import sqlite3
c=sqlite3.connect(':memory:')
c.execute('PRAGMA foreign_keys=ON')
c.executescript('''
CREATE TABLE Student(Sno TEXT PRIMARY KEY NOT NULL,Sname TEXT NOT NULL,Sage INTEGER CHECK(Sage BETWEEN 0 AND 120),Sdept TEXT NOT NULL,Email TEXT UNIQUE);
CREATE TABLE Course(Cno TEXT PRIMARY KEY NOT NULL,Cname TEXT NOT NULL,Cpno TEXT REFERENCES Course(Cno) ON DELETE SET NULL);
CREATE TABLE SC(Sno TEXT NOT NULL REFERENCES Student(Sno) ON DELETE CASCADE ON UPDATE CASCADE,Cno TEXT NOT NULL REFERENCES Course(Cno) ON DELETE RESTRICT,Grade NUMERIC CHECK(Grade BETWEEN 0 AND 100),PRIMARY KEY(Sno,Cno));
INSERT INTO Student(Sno,Sname,Sage,Sdept) VALUES ('1','张三',20,'CS'),('2','李四',21,'CS'),('3','王五',19,'EE');
INSERT INTO Course VALUES ('C001','数据库',NULL),('C002','计算机网络','C001');
INSERT INTO SC VALUES ('1','C001',95),('1','C002',82),('2','C001',88);
CREATE INDEX idx_dept_age ON Student(Sdept,Sage,Sno);
CREATE INDEX idx_course_grade ON SC(Cno,Grade DESC);
CREATE VIEW CS_Student AS SELECT Sno,Sname,Sage,Sdept FROM Student WHERE Sdept='CS';
''')
def check(label,sql,expected):
    got=c.execute(sql).fetchall()
    assert got==expected,(label,got,expected)
    print('PASS:',label)
check('选择与排序',"SELECT Sno FROM Student WHERE Sage BETWEEN 19 AND 21 ORDER BY Sage DESC", [('2',),('1',),('3',)])
check('投影去重','SELECT DISTINCT Sdept FROM Student ORDER BY Sdept',[('CS',),('EE',)])
check('LIKE',"SELECT Sno FROM Student WHERE Sname LIKE '张%'", [('1',)])
check('分组聚合','SELECT Cno,COUNT(*),AVG(Grade) FROM SC GROUP BY Cno ORDER BY Cno',[('C001',2,91.5),('C002',1,82.0)])
check('内连接',"SELECT s.Sno FROM Student s JOIN SC e ON s.Sno=e.Sno WHERE e.Grade>90", [('1',)])
check('自连接','SELECT c.Cno,p.Cno FROM Course c LEFT JOIN Course p ON c.Cpno=p.Cno ORDER BY c.Cno',[('C001',None),('C002','C001')])
check('外连接计数','SELECT s.Sno,COUNT(e.Cno) FROM Student s LEFT JOIN SC e USING(Sno) GROUP BY s.Sno ORDER BY s.Sno',[('1',2),('2',1),('3',0)])
check('相关子查询','SELECT x.Sno,x.Cno FROM SC x WHERE Grade >= (SELECT AVG(y.Grade) FROM SC y WHERE y.Sno=x.Sno) ORDER BY x.Sno,x.Cno',[('1','C001'),('2','C001')])
check('双层 NOT EXISTS','SELECT s.Sno FROM Student s WHERE NOT EXISTS (SELECT 1 FROM Course co WHERE NOT EXISTS (SELECT 1 FROM SC e WHERE e.Sno=s.Sno AND e.Cno=co.Cno))',[('1',)])
check('INTERSECT',"SELECT Sno FROM SC WHERE Cno='C001' INTERSECT SELECT Sno FROM SC WHERE Cno='C002'", [('1',)])
check('EXCEPT',"SELECT Sno FROM SC WHERE Cno='C001' EXCEPT SELECT Sno FROM SC WHERE Cno='C002'", [('2',)])
check('NULL 与 NOT IN','SELECT 1 WHERE 1 NOT IN (2,NULL)',[])
check('CTE','WITH a AS (SELECT Sno,AVG(Grade) AS avg_grade FROM SC GROUP BY Sno) SELECT Sno FROM a WHERE avg_grade>88',[('1',)])
check('窗口函数','SELECT Sno,RANK() OVER (PARTITION BY Cno ORDER BY Grade DESC) FROM SC WHERE Cno=\'C001\' ORDER BY Sno',[('1',1),('2',2)])
check('视图','SELECT Sno FROM CS_Student ORDER BY Sno',[('1',),('2',)])
try:
    c.execute("INSERT INTO SC VALUES ('3','C003',70)")
except sqlite3.IntegrityError:
    print('PASS: 外码拒绝非法数据')
else:
    raise AssertionError('外码未生效')
c.rollback()
c.execute('BEGIN')
c.execute("UPDATE SC SET Grade=90 WHERE Sno='2'")
c.execute('SAVEPOINT sp')
c.execute("UPDATE SC SET Grade=99 WHERE Sno='2'")
c.execute('ROLLBACK TO sp')
check('保存点',"SELECT Grade FROM SC WHERE Sno='2'",[(90,)])
c.rollback()
check('事务回滚',"SELECT Grade FROM SC WHERE Sno='2'",[(88,)])
c.execute("DELETE FROM Student WHERE Sno='1'")
check('级联删除',"SELECT COUNT(*) FROM SC WHERE Sno='1'",[(0,)])
c.rollback()
print('SQLite version:',sqlite3.sqlite_version)
print('Query plan:', c.execute("EXPLAIN QUERY PLAN SELECT Sno FROM Student WHERE Sdept='CS' AND Sage>=20").fetchall())
c.close()
