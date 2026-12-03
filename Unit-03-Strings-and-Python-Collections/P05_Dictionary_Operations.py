employee = {
    101: {
        "name": "Rahul",
        "department": "IT",
        "salary": 30000
    },
    102: {
        "name": "Amit",
        "department": "HR",
        "salary": 25000
    },
    103: {
        "name": "Priya",
        "department": "Finance",
        "salary": 40000
    }
}

print("Employee Details:", employee)

employee[104] = {
    "name": "Neha",
    "department": "IT",
    "salary": 35000
}

print("After Adding:", employee)

employee[101]["salary"] = 45000

print("After Updating:", employee)

del employee[102]

print("After Deleting:", employee)

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())

emp_id = int(input("Enter Employee ID to search: "))

if emp_id in employee:
    print("Employee Found:", employee[emp_id])
else:
    print("Employee Not Found")

salary_limit = int(input("Enter salary limit: "))

high_salary = {
    emp_id: details
    for emp_id, details in employee.items()
    if details["salary"] > salary_limit
}

print("Employees Above Salary Limit:", high_salary)