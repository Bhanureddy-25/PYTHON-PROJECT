from employee import Employee
from roles import Developer, Manager, Intern
from department import Department
from salary import calculate_salary, display_salary
from validation import get_name, get_non_empty_text, get_positive_float, get_positive_int, get_rating, get_menu_choice
from file_handler import load_data, save_employees, save_salary_report, save_promotion_result

def find_employee(employees):
    emp_id = input("Enter employee ID: ").strip().upper()
    for employee in employees:
        if employee.employee_id.upper() == emp_id:
            return employee
    print("Employee not found.")
    return None

def register_employee(employees, departments):
    print("1. Developer2. Manager3. Intern")
    role = input("Choose employee role: ").strip()
    if role not in ("1", "2", "3"):
        print("Invalid role.")
        return
    name = get_name()
    dept = get_non_empty_text("Enter department: ")
    salary = get_positive_float("Enter monthly base salary: ")
    if role == "1":
        employee = Developer(name, dept, salary, get_non_empty_text("Enter programming language: "))
    elif role == "2":
        employee = Manager(name, dept, salary, get_positive_int("Enter team size: "))
    else:
        employee = Intern(name, dept, salary, get_positive_int("Enter internship duration in months: "))
    employees.append(employee)
    key = dept.lower()
    if key not in departments:
        departments[key] = Department(dept)
    departments[key].add_employee()
    save_employees(employees, departments)
    print(f"Employee registered. ID: {employee.employee_id}")
    print("Performance status: Not Rated (review can be completed later).")

def view_all_employees(employees):
    if not employees:
        print("No employee records found.")
        return
    for employee in employees:
        print("" + "-" * 35)
        print(employee.get_details())
        print(employee.display_role_details())

def view_employee_summary(employees):
    employee = find_employee(employees)
    if employee:
        print("" + employee.get_details())
        print(employee.display_role_details())

def add_department(departments):
    name = get_non_empty_text("Enter department name: ")
    if name.lower() in departments:
        print("Department already exists.")
    else:
        departments[name.lower()] = Department(name)
        print("Department added successfully.")

def view_departments(departments):
    if not departments:
        print("No departments found.")
        return
    print("----- Departments -----")
    for department in departments.values():
        print(department.get_details())

def conduct_performance_review(employees, departments):
    employee = find_employee(employees)
    if not employee:
        return
    print("Rating guide: 1-Poor, 2-Needs Improvement, 3-Meets Expectations, 4-Very Good, 5-Excellent")
    print("For freshers, consider learning progress, task completion, attendance, communication and willingness to learn.")
    employee.update_rating(get_rating())
    save_employees(employees, departments)
    print(f"Rating updated for {employee.name}.")

def calculate_employee_salary(employees):
    employee = find_employee(employees)
    if employee:
        report = calculate_salary(employee)
        display_salary(report)
        save_salary_report(report)
        print("Salary report saved.")

def check_promotion(employees):
    employee = find_employee(employees)
    if employee:
        result = employee.promotion_status()
        print(result)
        save_promotion_result(employee, result)
        print("Promotion result saved.")

def main():
    employees, departments = load_data()
    while True:
        print("========== EMPLOYEE MANAGEMENT SYSTEM ==========")
        print("1. Register Employee")
        print("2. View All Employees")
        print("3. View Employee Summary")
        print("4. Add Department")
        print("5. View Departments")
        print("6. Conduct Performance Review")
        print("7. Calculate Salary and Incentive")
        print("8. Check Promotion Eligibility")
        print("9. Exit")
        choice = get_menu_choice()
        if choice == 1:
            register_employee(employees, departments)
        elif choice == 2:
            view_all_employees(employees)
        elif choice == 3:
            view_employee_summary(employees)
        elif choice == 4:
            add_department(departments)
            save_employees(employees, departments)
        elif choice == 5:
            view_departments(departments)
        elif choice == 6:
            conduct_performance_review(employees, departments)
        elif choice == 7:
            calculate_employee_salary(employees)
        elif choice == 8:
            check_promotion(employees)
        elif choice == 9:
            save_employees(employees, departments)
            print("Thank you for using the Employee Management System.")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")
