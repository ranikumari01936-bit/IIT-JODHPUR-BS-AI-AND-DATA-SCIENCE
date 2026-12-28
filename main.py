import mysql.connector
from getpass import getpass

connection = None
cursor = None

try:
    # Step 1: Connect to MySQL Server
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=getpass("Enter MySQL password: ")
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")

        # Step 2: Create Cursor
        cursor = connection.cursor()

        # Step 3: Check MySQL Version
        cursor.execute("SELECT VERSION()")
        print("MySQL Version:", cursor.fetchone()[0])

        # Step 4: Create Database
        cursor.execute("CREATE DATABASE IF NOT EXISTS dbms_learning")
        print("Database created successfully!")

        # Step 5: Select Database
        cursor.execute("USE dbms_learning")
        print("Database selected successfully!")

        # Step 6: Create Student Table
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS student(
                student_id INT,
                name VARCHAR(100),
                age INT,
                course VARCHAR(100)
                )
            """
        )
        print("Table created successfully!")


        #step 7:
        # here we have altered primary key (student_id)



        #step 7:  inserting values


       # cursor.execute("""
        # INSERT INTO student (student_id, name, age, course)
        #  VALUES (2, 'seetal', 18, 'machine learning')
       #""")

       # connection.commit()

        #print("Inserted successfully!")



        # Step 8: Display Student Records


        #cursor.execute("SELECT * FROM student")

        #records = cursor.fetchall()

        #for record in records:
           # print(record)


    #step 9: fetchone

        cursor.execute("SELECT * FROM student WHERE name = 'Rahul'")
        records = cursor.fetchall()
        print("student records:")

        for row in records:
             print(row)

        print("fecthed successfull")



except mysql.connector.Error as error:
    print("MySQL Error:", error)

finally:
    # Step 6: Close Cursor
    if cursor is not None:
        cursor.close()

    # Step 7: Close Connection
    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection Closed Successfully!")

        import pandas as pd

        # Read Banking Dataset
        df = pd.read_csv("datasets/Customer-Churn-Records.csv")

        # Display first 5 records
        print(df.head())

        # Display column names
        print(df.columns.tolist())

        # Display dataset information
        print(df.info())