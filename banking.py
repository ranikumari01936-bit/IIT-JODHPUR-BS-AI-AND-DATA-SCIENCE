import mysql.connector
from getpass import getpass

connection = None
cursor = None


try:
    # Step 1: Connect to MySQL
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=getpass("Enter MySQL password: ")
    )





    import pandas as pd

    # Step 1: Read CSV file
    df = pd.read_csv("datasets/Customer-Churn-Records.csv")

    # Step 2: Display first 5 records
    print("First 5 Customer Records:")
    print(df.head())

    # Step 3: Display column names
    print("\nColumn Names:")
    print(df.columns.tolist())




    if connection.is_connected():
        print("MySQL Connected Successfully!")

        cursor = connection.cursor()

        # Step 2: Select database
        cursor.execute("USE banking_db")

        print("Banking Database Selected Successfully!")

    # Step 2: Create MySQL table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS banking_customers
        (
            RowNumber INT,
            CustomerId BIGINT PRIMARY KEY,
            Surname VARCHAR(100),
            CreditScore INT,
            Geography VARCHAR(50),
            Gender VARCHAR(20),
            Age INT,
            Tenure INT,
            Balance DECIMAL(15,2),
            NumOfProducts INT,
            HasCrCard INT,
            IsActiveMember INT,
            EstimatedSalary DECIMAL(15,2),
            Exited INT,
            Complain INT,
            `Satisfaction Score` INT,
            `Card Type` VARCHAR(30),
            `Point Earned` INT
            )
                   """
    )

    print("Banking table created successfully!")




    # STEP 6: Prepare CSV Data
    df = df.astype(object).where(pd.notna(df), None)

    rows = [
        tuple(
            value.item() if hasattr(value, "item") else value
                for value in row
        )
        for row in df.itertuples(index=False, name=None)
    ]

    print("Total CSV Records:", len(rows))
    print("Columns:", len(df.columns))
    print("Values in first row:", len(rows[0]))

    # STEP 7: Create INSERT Query
    columns = [
        "RowNumber", "CustomerId", "Surname", "CreditScore",
        "Geography", "Gender", "Age", "Tenure", "Balance",
        "NumOfProducts", "HasCrCard", "IsActiveMember",
        "EstimatedSalary", "Exited", "Complain",
        "Satisfaction Score", "Card Type", "Point Earned"
    ]

    column_names = ", ".join(f"`{col}`" for col in columns)

    placeholders = ", ".join(["%s"] * len(columns))

    query = f"""INSERT IGNORE INTO banking_customers ({column_names})VALUES ({placeholders})
    """

    # STEP 8: Insert CSV Records
    cursor.executemany(query, rows)

    print("Records Inserted:", cursor.rowcount)

    # STEP 9: Save Changes
    connection.commit()

    print("CSV Data Inserted Successfully!")









    # STEP 9: Verify Total Records
    cursor.execute("SELECT COUNT(*) FROM banking_customers")

    total_records = cursor.fetchone()[0]

    print("Total Records in MySQL:", total_records)

    # STEP 10: Display First 5 Records
    cursor.execute("SELECT * FROM banking_customers LIMIT 5")

    records = cursor.fetchall()

    print("\nFirst 5 Customer Records from MySQL:")

    for record in records:
        print(record)








except mysql.connector.Error as error:
    print("MySQL Error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection Closed Successfully!")