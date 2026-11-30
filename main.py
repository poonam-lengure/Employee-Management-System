
import mysql.connector

def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="POONAM@15",
            database="employee_db"
        )

        if conn.is_connected():
            print("Database Connected Successfully!")

        return conn

    except mysql.connector.Error as e:
        print("Database Connection Error:", e)
        return None


# ADD EMPLOYEE
def add_employee():
    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== ADD EMPLOYEE =====")

    name = input("Enter Employee Name: ")
    email = input("Enter Email: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    query = """
    INSERT INTO employees
    (employee_name, email, department, salary)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, email, department, salary)

    cursor.execute(query, values)
    conn.commit()

    print("Employee Added Successfully!")

    cursor.close()
    conn.close()


# VIEW EMPLOYEES
def view_employees():
    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== ALL EMPLOYEES =====")

    cursor.execute("SELECT * FROM employees")

    records = cursor.fetchall()

    if records:
        for employee in records:
            print("\nEmployee ID:", employee[0])
            print("Name:", employee[1])
            print("Email:", employee[2])
            print("Department:", employee[3])
            print("Salary:", employee[4])
    else:
        print("No Employees Found!")

    cursor.close()
    conn.close()



# SEARCH EMPLOYEE
def search_employee():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== SEARCH EMPLOYEE =====")

    emp_id = int(input("Enter Employee ID: "))

    query = "SELECT * FROM employees WHERE employee_id = %s"

    cursor.execute(query, (emp_id,))

    employee = cursor.fetchone()

    if employee:
        print("\nEmployee Found!")
        print("Employee ID:", employee[0])
        print("Name:", employee[1])
        print("Email:", employee[2])
        print("Department:", employee[3])
        print("Salary:", employee[4])

    else:
        print("Employee Not Found!")

    cursor.close()
    conn.close()



# UPDATE EMPLOYEE
def update_employee():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== UPDATE EMPLOYEE =====")

    emp_id = int(input("Enter Employee ID: "))

    cursor.execute(
        "SELECT * FROM employees WHERE employee_id = %s",
        (emp_id,)
    )

    employee = cursor.fetchone()

    if employee:
        print("Employee Found!")

        name = input("Enter New Name: ")
        email = input("Enter New Email: ")
        department = input("Enter New Department: ")
        salary = float(input("Enter New Salary: "))

        query = """
        UPDATE employees
        SET employee_name = %s,
            email = %s,
            department = %s,
            salary = %s
        WHERE employee_id = %s
        """

        values = (name, email, department, salary, emp_id)

        cursor.execute(query, values)
        conn.commit()

        print("Employee Updated Successfully!")

    else:
        print("Employee Not Found!")

    cursor.close()
    conn.close()



# DELETE EMPLOYEE
def delete_employee():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== DELETE EMPLOYEE =====")

    emp_id = int(input("Enter Employee ID: "))

    cursor.execute(
        "SELECT * FROM employees WHERE employee_id = %s",
        (emp_id,)
    )

    employee = cursor.fetchone()

    if employee:
        print("Employee Found!")
        print("Name:", employee[1])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":

            cursor.execute(
                "DELETE FROM employees WHERE employee_id = %s",
                (emp_id,)
            )

            conn.commit()

            print("Employee Deleted Successfully!")

        else:
            print("Delete Cancelled!")

    else:
        print("Employee Not Found!")

    cursor.close()
    conn.close()

# SEARCH BY DEPARTMENT
def search_department():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== SEARCH BY DEPARTMENT =====")

    department = input("Enter Department Name: ")

    query = "SELECT * FROM employees WHERE department = %s"

    cursor.execute(query, (department,))

    records = cursor.fetchall()

    if records:
        for employee in records:
            print("\nEmployee ID:", employee[0])
            print("Name:", employee[1])
            print("Email:", employee[2])
            print("Department:", employee[3])
            print("Salary:", employee[4])
    else:
        print("No Employees Found in This Department!")

    cursor.close()
    conn.close()

# CALCULATE AVERAGE SALARY
def average_salary():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n===== AVERAGE SALARY =====")

    query = "SELECT AVG(salary) FROM employees"

    cursor.execute(query)

    result = cursor.fetchone()

    if result[0] is not None:
        print("Average Salary:", round(float(result[0]), 2))
    else:
        print("No Employee Records Found!")

    cursor.close()
    conn.close()


# MAIN MENU
def main_menu():

    while True:

        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Search by Department")
        print("7. Calculate Average Salary")
        print("8. Exit")

        choice = input("Enter Your Choice: ")
        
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
            search_department()

        elif choice == "7":
            average_salary()

        elif choice == "8":
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Please Try Again!")


if __name__ == "__main__":
    main_menu()