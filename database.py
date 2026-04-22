import psycopg2

# Database connection
mydb = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="Ayush1234",
    database="bank",
    port="5432"
)

cursor = mydb.cursor()

#     QUERY FUNCTION
def db_query(query):
    try:
        cursor.execute(query)

        # SELECT query
        if query.strip().lower().startswith("select"):
            return cursor.fetchall()

        # INSERT / UPDATE / DELETE
        mydb.commit()
        return None

    except Exception as e:
        print("Database Error:", e)

        #  MOST IMPORTANT FIX
        mydb.rollback()

        return None


#  CREATE TABLE
def create_customer_table():
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                username VARCHAR(20) UNIQUE NOT NULL,
                password VARCHAR(20) NOT NULL,
                name VARCHAR(50) NOT NULL,
                age INTEGER NOT NULL,
                city VARCHAR(50) NOT NULL,
                balance INTEGER DEFAULT 0,
                account_number INTEGER PRIMARY KEY,
                status BOOLEAN DEFAULT TRUE
            );
        ''')

        mydb.commit()
        print("Table created successfully!")

    except Exception as e:
        print("Error:", e)
        mydb.rollback()


#  MAIN
if __name__ == "__main__":
    create_customer_table()