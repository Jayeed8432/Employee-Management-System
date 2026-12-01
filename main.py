from database import create_table

from employee import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee
)


# MAIN FUNCTION
def main():

    create_table()

    while True:

        print("\n====================================")
        print("       EMPLOYEE MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":

            add_employee()

        elif choice == "2":

            view_employees()

        elif choice == "3":

            search_employee()

        elif choice == "4":

            update_employee()

        elif choice == "5":

            delete_employee()

        elif choice == "6":

            print("\nThank You for Using Employee Management System!")
            break

        else:

            print("Invalid Choice! Please Select 1 to 6.")


# PROGRAM EXECUTION
if __name__ == "__main__":

    main()