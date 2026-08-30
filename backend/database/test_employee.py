from backend.database.employee import get_employees_above_salary


employees = get_employees_above_salary(60000)

print("Employees with salary above 60000:")

for employee in employees:
    print(employee)