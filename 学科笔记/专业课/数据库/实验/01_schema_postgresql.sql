-- PostgreSQL 18；建议在专用空数据库运行，不删除已有数据。
BEGIN;
CREATE SCHEMA db_course_lab;
SET search_path TO db_course_lab, public;
CREATE TABLE Student (
    Sno CHAR(8) PRIMARY KEY, Sname VARCHAR(40) NOT NULL,
    Sage SMALLINT CHECK(Sage BETWEEN 0 AND 120),
    Sdept VARCHAR(20) NOT NULL, Email VARCHAR(100) UNIQUE
);
CREATE TABLE Course (
    Cno CHAR(4) PRIMARY KEY, Cname VARCHAR(80) NOT NULL,
    Cpno CHAR(4) REFERENCES Course(Cno) ON DELETE SET NULL,
    Credit NUMERIC(3,1) DEFAULT 3 CHECK(Credit>0)
);
CREATE TABLE SC (
    Sno CHAR(8) REFERENCES Student(Sno) ON DELETE CASCADE ON UPDATE CASCADE,
    Cno CHAR(4) REFERENCES Course(Cno) ON DELETE RESTRICT,
    Grade NUMERIC(5,2) CHECK(Grade BETWEEN 0 AND 100), PRIMARY KEY(Sno,Cno)
);
INSERT INTO Student(Sno,Sname,Sage,Sdept) VALUES
('00000001','张三',20,'CS'),('00000002','李四',21,'CS'),('00000003','王五',19,'EE');
INSERT INTO Course(Cno,Cname) VALUES ('C001','数据库'),('C002','计算机网络');
UPDATE Course SET Cpno='C001' WHERE Cno='C002';
INSERT INTO SC VALUES ('00000001','C001',95),('00000001','C002',82),('00000002','C001',88);
CREATE INDEX idx_student_dept_age ON Student(Sdept,Sage,Sno);
CREATE INDEX idx_sc_course_grade ON SC(Cno,Grade DESC);
CREATE VIEW CS_Student AS SELECT Sno,Sname,Sage,Sdept FROM Student WHERE Sdept='CS' WITH CHECK OPTION;
COMMIT;
