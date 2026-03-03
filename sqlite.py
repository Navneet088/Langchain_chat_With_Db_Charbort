import sqlite3

## connection to sqlLite
connect = sqlite3.connect("student.db")

## Create a cursor object to insert records and create table
cursor = connect.cursor()

# create table
table_info = """
CREATE TABLE IF NOT EXISTS student (
    Name VARCHAR(25),
    class VARCHAR(25),
    section VARCHAR(25),
    marks INT
)
"""
cursor.execute(table_info)

## insert some more records
cursor.execute("INSERT INTO student VALUES('KRISH','DATASCIENCE','A',90)")
cursor.execute("INSERT INTO student VALUES('JOHN','DATASCIENCE','B',100)")
cursor.execute("INSERT INTO student VALUES('MUKESH','DATASCIENCE','A',86)")
cursor.execute("INSERT INTO student VALUES('JACOB','DEVOPS','A',50)")
cursor.execute("INSERT INTO student VALUES('DIPESH','DEVOPS','A',35)")

# display all the records
print("The inserted records:")
data = cursor.execute("SELECT * FROM student")
for row in data:
    print(row)

# commit and close
connect.commit()
connect.close()