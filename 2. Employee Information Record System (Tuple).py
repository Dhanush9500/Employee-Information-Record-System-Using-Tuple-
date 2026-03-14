employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    dept = input("Enter Department: ")

    emp = (emp_id, name, dept)
    employees.append(emp)

print("\nEmployee Records:")
for e in employees:
    print(e)