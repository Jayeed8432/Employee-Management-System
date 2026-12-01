import psycopg2


# Function to connect with PostgreSQL
def get_connection():

    try:
        conn = psycopg2.connect(
            host="localhost",
            database="employee_db",
            user="postgres",
            password="jayeed",
            port=5432
        )

        return conn

    except psycopg2.Error as e:
        print("Database Connection Error:", e)
        return None


# Function to create employee table
def create_table():

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                emp_id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100),
                department VARCHAR(50),
                salary NUMERIC(10,2)
            )
        """)

        conn.commit()

        print("Employee table is ready.")

    except psycopg2.Error as e:

        conn.rollback()
        print("Table Creation Error:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()