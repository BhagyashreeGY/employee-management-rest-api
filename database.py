
import sqlite3

# Establish database connection
def create_connection():
    connection = sqlite3.connect("employees.db")
    return connection


# Create employees table
def create_table():
    connection = create_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Insert employee into database
def insert_employee(employee):
    connection = create_connection()

    connection.execute(
        """
        INSERT INTO employees (id, name, department, salary)
        VALUES (?, ?, ?, ?)
        """,
        (
            employee.id,
            employee.name,
            employee.department,
            employee.salary
        )
    )

    connection.commit()
    connection.close()

def get_employee(employee_id):
    connection = create_connection()

    cursor = connection.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    )

    employee = cursor.fetchone()

    connection.close()

    return employee


def get_all_employees():
    connection = create_connection()

    cursor = connection.execute(
        "SELECT * FROM employees"
    )

    employees = cursor.fetchall()

    connection.close()

    return employees

# Update employee details
def update_employee(employee_id, employee):
    connection = create_connection()

    cursor = connection.execute(
        """
        UPDATE employees
        SET name = ?, department = ?, salary = ?
        WHERE id = ?
        """,
        (
            employee.name,
            employee.department,
            employee.salary,
            employee_id
        )
    )

    connection.commit()

    rows_updated = cursor.rowcount

    connection.close()

    return rows_updated

# Partially update employee details
def partial_update_employee(employee_id, updated_fields):

    connection = create_connection()

    allowed_fields = ["name", "department", "salary"]

    fields = [
        field for field in updated_fields
        if field in allowed_fields
    ]

    if not fields:
        connection.close()
        return 0

    query = "UPDATE employees SET "
    query += ", ".join(f"{field} = ?" for field in fields)
    query += " WHERE id = ?"

    values = [updated_fields[field] for field in fields]
    values.append(employee_id)

    cursor = connection.execute(query, values)

    connection.commit()

    rows_updated = cursor.rowcount

    connection.close()

    return rows_updated

# Delete employee from database
def delete_employee(employee_id):

    connection = create_connection()

    cursor = connection.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()

    rows_deleted = cursor.rowcount

    connection.close()

    return rows_deleted

# Get employees by department
def get_employees_by_department(department):

    connection = create_connection()

    cursor = connection.execute(
        "SELECT * FROM employees WHERE department = ?",
        (department,)
    )

    employees = cursor.fetchall()

    connection.close()

    return employees
