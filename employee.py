from database import get_connection


# 1. ADD EMPLOYEE
def add_employee():

    print("\n--- Add Employee ---")

    name = input("Enter Employee Name: ").strip()
    email = input("Enter Employee Email: ").strip()
    department = input("Enter Department: ").strip()

    if not name:
        print("Employee name is required.")
        return

    try:
        salary = float(input("Enter Salary: "))

        if salary < 0:
            print("Salary cannot be negative.")
            return

    except ValueError:
        print("Please enter a valid salary.")
        return

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:

        cur = conn.cursor()

        cur.execute("""
            INSERT INTO employees
            (name, email, department, salary)
            VALUES (%s, %s, %s, %s)
            RETURNING emp_id
        """, (name, email, department, salary))

        emp_id = cur.fetchone()[0]

        conn.commit()

        print("\nEmployee Added Successfully!")
        print("New Employee ID:", emp_id)

    except Exception as e:

        conn.rollback()
        print("Error Adding Employee:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()


# 2. VIEW ALL EMPLOYEES
def view_employees():

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT emp_id, name, email, department, salary
            FROM employees
            ORDER BY emp_id
        """)

        records = cur.fetchall()

        print("\n--- Employee Details ---")

        if not records:

            print("No employee records found.")

        else:

            for emp in records:

                print("--------------------------------")
                print("Employee ID:", emp[0])
                print("Name:", emp[1])
                print("Email:", emp[2])
                print("Department:", emp[3])
                print("Salary:", emp[4])

    except Exception as e:

        print("Error Viewing Employees:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()


# 3. SEARCH EMPLOYEE BY ID
def search_employee():

    try:

        emp_id = int(input("Enter Employee ID: "))

    except ValueError:

        print("Please enter a valid employee ID.")
        return

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT emp_id, name, email, department, salary
            FROM employees
            WHERE emp_id = %s
        """, (emp_id,))

        emp = cur.fetchone()

        if emp:

            print("\n--- Employee Found ---")

            print("Employee ID:", emp[0])
            print("Name:", emp[1])
            print("Email:", emp[2])
            print("Department:", emp[3])
            print("Salary:", emp[4])

        else:

            print("Employee Not Found!")

    except Exception as e:

        print("Error Searching Employee:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()


# 4. UPDATE EMPLOYEE
def update_employee():

    try:

        emp_id = int(input("Enter Employee ID to Update: "))

    except ValueError:

        print("Please enter a valid employee ID.")
        return

    name = input("Enter New Name: ").strip()
    email = input("Enter New Email: ").strip()
    department = input("Enter New Department: ").strip()

    if not name:

        print("Employee name is required.")
        return

    try:

        salary = float(input("Enter New Salary: "))

        if salary < 0:

            print("Salary cannot be negative.")
            return

    except ValueError:

        print("Please enter a valid salary.")
        return

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:

        cur = conn.cursor()

        cur.execute("""
            UPDATE employees
            SET name = %s,
                email = %s,
                department = %s,
                salary = %s
            WHERE emp_id = %s
        """, (name, email, department, salary, emp_id))

        conn.commit()

        if cur.rowcount > 0:

            print("Employee Updated Successfully!")

        else:

            print("Employee Not Found!")

    except Exception as e:

        conn.rollback()
        print("Error Updating Employee:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()


# 5. DELETE EMPLOYEE
def delete_employee():

    try:

        emp_id = int(input("Enter Employee ID to Delete: "))

    except ValueError:

        print("Please enter a valid employee ID.")
        return

    confirm = input("Are you sure? (y/n): ").strip().lower()

    if confirm != "y":

        print("Delete operation cancelled.")
        return

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:

        cur = conn.cursor()

        cur.execute(
            "DELETE FROM employees WHERE emp_id = %s",
            (emp_id,)
        )

        conn.commit()

        if cur.rowcount > 0:

            print("Employee Deleted Successfully!")

        else:

            print("Employee Not Found!")

    except Exception as e:

        conn.rollback()
        print("Error Deleting Employee:", e)

    finally:

        if cur is not None:
            cur.close()

        conn.close()