/*what is sql?
A sql is nothing but the structural query language is used to communicate with relation data bases to store,reterive,delete the data.it uses sql,postgresql,sql server.
it arrange the data in tabular format made of rows and coloumns.
*/
create table student
(
roll_no int,
name varchar(50),
age int,

);
insert into student values(1,"sridhar",23)

/*2) what is comments?
in sql there is two comments like -- single line comments and /* */ multiline comments it used for readable purpose.for example new developer ,unknown person want to understand my code we can use comments in that we can explain the line of codes.

3)what is relational db?
A relational db is nothing but the store data in table(row and column) and it use relationships between table to organize data(structure data,easy to access) effectivelte.

4)types of sql commands
i)DDL(data definition language):create,drop,alter(define and manage the db structure)
ii)DML(data manipulation lanugage):insert,update,delete(modify data inside the tables)
iii)DCL(data control Language):grant revoke (it used to control access to data)
iv)TCL(transaction control language):commit,rollback(manage transaction)
v)DQL(data query language):(select):query datat from db

1) create:it create a table named as student with columns(roll_no,name,age)
create table student(
roll_no int,
name varchar(50),
age int
);

2) alter :it used to add new columns in student table using alter commands
alter table student add email varchar(50);

3) drop:it used to delete the table or db

drop table student;

it delete the paramantelly from the student table

4)truncate is used to permanently delete the all rows data and keep its structure(like it delete the row and not column data)
truncate table student;

5)insert:it used to insert the add the columns data in student table
insert into student (id,name,age) values (1,"sridhar",23)

6)select:reterive the data

get all rows and columns from the structure table
select * from students;

7)update:modify the existing data
update student set age=23 where id =1;

8) delete:remove the data
delete from students where id=1;

normally delete permently removes rows from the table but it we using rollback then it won't delete permanetly.truncate not for specific rows it delete the row ,but if u using delete it delete the specific row elements

9)grant:it used to give permissions to a user to perform specific actions on the data base table

grant select,insert on employees to user;
it give permission to user for insert and view \

10) revoke is used to take away permission to user

revoke insert on employees from user;

11)begin is used to group multiple sql into single transaction.if all statement successed we use commit to make changes in permantely .it any statement fails ,we use rollback to undo all the changes since begin

begin;
--step 1
--step 2
--step 3

if all steps succeed:
commit; //save everything

if any step fails:
rollback; //undo everything

12)commit is used to save all the changes
commit;

13)rollback:is used to undo the changes
rollback;

14)savepoint:it sets a temporary point inside a transaction that u can rollback to without affexting earlier successfull operation.
examples:shopping cart

savepoint sp1;

15)select:read the data
select name,age from students

16)what is clause in sql?
A clause is a part of an sql statment to performs a specific function like filter,grouping,sorting

where: it used to filer row by condtional
select * from student where age >23

group by :it group row with same value
select * from student where age >23 group by name;

having filter groups (after group by )
having count(*)>2 it only show name with more than 2 people

order by is used to order by in descending order
order by age desc

limit it shows top 3 descending order

offset skip rows from the begining

as:it rename a coloumn table

17) what is a join in sql?

A join is used to combine rows from two or more tables based on a related column (usually a foreign key it need relation)

types of join
1)inner join shows only matching data 
2)left join :it returns all rows from the left table and matching with right rows.if no match it returns null
3) right join:ot return all rows from the right table and matching with left rows
4)outer join returns all rows from matching and unmatching data

select employees.name,department.dept_name from employees inner join departments on employees.dept_id=departments.dept_id;


18)what is union
A union combines the result of two select queries into one result that means it combines two table (no relation needed).union remove duplicates
select name from employees
union
select name from department

19) union all:same like union it allows duplicates

20 )what is intersect
it display only common rows
select name from employees
intersect
select name from department

21) what is primary key:it used for unique identifiers each row in a table.cannot be null .only one primary key per table

create table students(
id int primary key,
name varchar(50),
age int
);

22) what is foriegn key is a column in one table that refers to the primary key in another table

create table marks(
mark_id int primary key,
student_id int,
marks int,
foreign key (student_id) reference student (id)
);
