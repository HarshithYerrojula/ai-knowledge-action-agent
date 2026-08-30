from langchain_core.tools import tool

from backend.database.employee import (
    get_employee_by_id,
    get_employees_by_department,
    get_employees_above_salary,
)


@tool
def employee_by_id(employee_id: str):
    """
    Get an employee's information using their exact employee ID.

    The employee ID must be an identifier such as E101, E102, etc.
    Do not use a person's name with this tool.
    """
    return get_employee_by_id(employee_id)


@tool
def employees_by_department(department: str):
    """Get all employees belonging to a department."""
    return get_employees_by_department(department)


@tool
def employees_above_salary(min_salary: int):
    """Get all employees whose salary is above the given amount."""
    return get_employees_above_salary(min_salary)