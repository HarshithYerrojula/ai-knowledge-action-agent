from backend.tools.employee_tools import (
    employee_by_id,
    employees_by_department,
    employees_above_salary,
)


tools = [
    employee_by_id,
    employees_by_department,
    employees_above_salary,
]


for tool in tools:
    print("=" * 60)
    print("Tool name:", tool.name)
    print("Description:", tool.description)
    print("Arguments:", tool.args)