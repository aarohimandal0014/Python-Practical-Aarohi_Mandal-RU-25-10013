# Question 2 (University Employee & Payroll System - Inheritance, Method Overriding & Polymorphism)
# Create a base class `Employee` with attributes (`emp_id`, `name`, `department`, `base_salary`) and methods `calculate_salary()` and `display_info()`. Derive three subclasses: `FullTimeEmployee` (adds HRA, DA, bonus), `PartTimeEmployee` (hourly rate × hours worked), and `Intern` (fixed stipend with attendance factor). Override methods appropriately, store mixed objects in a list, and generate a polymorphic monthly payroll report with total expenditure.

# 
# University Employee & Payroll System

# Base Class
class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    # Salary Method
    def calculate_salary(self):
        return self.base_salary

    # Display Method
    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Method Overriding
    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full Time")
        print("Salary: Rs.", self.calculate_salary())


# Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super().__init__(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Method Overriding
    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print("Employee Type: Part Time")
        print("Salary: Rs.", self.calculate_salary())


# Intern Class
class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Method Overriding
    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")
        print("Salary: Rs.", self.calculate_salary())


# Main Program
employees = []

while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid Choice!")
        continue

    choice = int(choice)

    if choice == 1:

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        department = input("Enter Department: ")

        salary = float(input("Enter Base Salary: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(
            emp_id, name, department,
            salary, hra, da, bonus
        )

        employees.append(emp)
        print("Full Time Employee Added!")

    elif choice == 2:

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        department = input("Enter Department: ")

        rate = float(input("Enter Hourly Rate: "))
        hours = float(input("Enter Hours Worked: "))

        emp = PartTimeEmployee(
            emp_id, name, department, rate, hours
        )

        employees.append(emp)
        print("Part Time Employee Added!")

    elif choice == 3:

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        department = input("Enter Department: ")

        stipend = float(input("Enter Fixed Stipend: "))
        attendance = float(input("Enter Attendance Factor (0-1): "))

        if attendance < 0 or attendance > 1:
            print("Invalid Attendance Factor!")
            continue

        emp = Intern(
            emp_id, name, department,
            stipend, attendance
        )

        employees.append(emp)
        print("Intern Added!")

    elif choice == 4:

        if len(employees) == 0:
            print("No Employee Records Found!")
            continue

        total = 0

        print("\n========== MONTHLY PAYROLL REPORT ==========")

        # Polymorphism
        for emp in employees:
            emp.display_info()
            total += emp.calculate_salary()
            print("--------------------------------")

        print("Total Employees:", len(employees))
        print("Total Monthly Expenditure: Rs.", total)

    elif choice == 5:
        print("Exiting Payroll System!")
        break

    else:
        print("Invalid Choice!")

# OUTPUT

# ===== UNIVERSITY PAYROLL SYSTEM =====
# 1. Add Full Time Employee
# 2. Add Part Time Employee
# 3. Add Intern
# 4. Display Payroll Report
# 5. Exit
# Enter your choice: 4

# ========== MONTHLY PAYROLL REPORT ==========

# Employee ID: 1001
# Name: Riya
# Department: Aiml
# Employee Type: Full Time
# Salary: Rs. 70000.0
# --------------------------------
# Total Employees: 1
# Total Monthly Expenditure: Rs. 70000.0

