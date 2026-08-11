# Python_fullstack
html --hyper text markup language--structure of web page
css-cascading style sheets--styling of web page
js-java script--responsive ui
http-hyper text transfer protocol

DNS-Domain Name Server
API-Application Programing Interface>Stands between frontend and backend
middleware-stands as security check for request and response
Authorization vs Authentication
Authentication tells who are you eg:normal login
Authorization tels what you can able to do eg:staf and students
react-web framework for frontend development in javascript
flask,fastapi,django-web framework for backend development in python
orm-object relational mapping, it is a technique that allows you to query and manipulate data from a database
venv-virtual environment it helps to run application virtually in particular space after creating we need to accurate it
. env/bin/activate  --github codespace
env\Scripts\activate --windows direct vs code
*.pyc-all python catch files

pip install flask
pip freeze > requirements.txt
pip install -r requirements.txt
go to source control click on changes button and type started backend flask and click sync changes and then click commit


check your env activate
no such file or directory
python -m venv env
python3 app.py --- no module flask
. env/bin/activate
pip install flask
python3 app.py
<<<<<<< HEAD
SQL Basics
dbms-->database management system rdbms-relational database management system

constraints
--> Primary key eg:Student_ID -->Foreign key eg:Department_ID -->Unique Key eg:Email_ID -->Not null eg:Name -->Default value eg:status default 'Pending' -->Check constraint eg:Age > 18 -->Auto increment eg:ID auto increment

DDL
create truncate drop

DML
insert update delete

DCL
grant revoke

TCL
commit rollback savepoint

DQL
SELECT

CRUD
create-->insert retrieve-->select update-->update delete-->delete

SQL Commands
select * from table_name; select one_column from table_name; select one,two_column from table_name;

filtering
select column_name from table_name where condition; eg:select * from customers where country='USA';

logical operators
and or not

comparison operators
== !=

<

= <=

in,not in,between
select column_name from table_name where column_name in (value1,value2,value3);

like
select column_name from table_name where column_name like '%a_'

distinct
display unique values select distinct column_name from table_name;

order by
select column_name from table_name order by column_name asc/desc;

aggregate functions
avg()-->average sum()-->sum of values count()-->count of values min()-->minimum value max()-->maximum value

filtering after aggregrate function
having select min(column_name) from table_name group by column_name having min(column_name) > 10;

joins
left join right join inner join full outer join cross join-cartesian product of two tables

select d.department_name,e.employee_name from employees e inner join departments d on e.department_id = d.department_id;

SELECT
Display all customers. Display only first_name and last_name from Customers. Display first_name, age, and country.

WHERE
Find customers who are from the USA. Find customers whose age is 22. Find customers older than 25. Find orders where the amount is greater than 500.

AND / OR
Find customers from the UK whose age is greater than 20. Find customers who are from USA or UAE. Find customers whose age is 22 or 28.

BETWEEN / IN
Find customers whose age is between 22 and 30. Find customers whose country is USA or UK using IN. Find orders whose amount is between 300 and 1000.

LIKE
Find customers whose first name starts with J. Find customers whose last name contains o. Find customers whose first name ends with t.

DISTINCT
Display all unique countries. Display all unique order items.

ORDER BY
Display customers sorted by age from youngest to oldest. Display orders sorted by amount from highest to lowest.

Aggregate Functions
Find the total number of customers. Find the average age of customers. Find the highest order amount. Find the total amount of all orders.

GROUP BY
Count the number of customers in each country. Count how many orders exist for each item. Find the total order amount for each item.

JOIN
Display the customer's first name along with the item they ordered. Display the customer's first name and shipping status. Display customer name, item, order amount, and shipping status together using JOINs.

g
=======


https://github.com/SriramMurugesan/Python_fullstack12
>>>>>>> 1002078aebd4ca316ce3d67cf29a0900067a6da6
