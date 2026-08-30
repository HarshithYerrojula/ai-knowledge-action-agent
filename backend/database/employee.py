from backend.database.connection import get_connection


def get_employee_by_id(employee_id: str):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, department, salary
                FROM employees
                WHERE id = %s;
                """,
                (employee_id,),
            )

            row = cursor.fetchone()

            return row

    finally:
        connection.close()

def get_employees_by_department(department: str):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, department, salary
                FROM employees
                WHERE department = %s;
                """,
                (department,),
            )

            rows = cursor.fetchall()

            return rows

    finally:
        connection.close()

def get_employees_above_salary(min_salary: int):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, department, salary
                FROM employees
                WHERE salary > %s
                ORDER BY salary DESC;
                """,
                (min_salary,),
            )

            rows = cursor.fetchall()

            return rows

    finally:
        connection.close()