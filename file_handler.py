import json
from pathlib import Path
from roles import Developer, Manager, Intern
from department import Department

DATA_FILE = Path(__file__).parent / "employee_records.txt"
SALARY_FILE = Path(__file__).parent / "salary_reports.txt"
PROMOTION_FILE = Path(__file__).parent / "promotion_results.txt"


def save_employees(employees, departments):
    data = {
        "employees": [e.to_dict() for e in employees],
        "departments": [d.name for d in departments.values()]
    }

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    except OSError:
        print("File Error: Unable to save employee records.")


def load_data():
    if not DATA_FILE.exists():
        return [], {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError:
        print("Warning: Employee records file contains invalid JSON. Starting with empty records.")
        return [], {}

    except OSError as error:
        print(f"File Error: Unable to access employee records.")
        return [], {}


    classes = {"Developer": Developer, "Manager": Manager, "Intern": Intern}
    employees = []
    for item in data.get("employees", []):
        role = item.get("role")
        cls = classes.get(role)
        if cls is None:
            continue
        extra = item.get("extra", {})
        common = (item["name"], item["department"], float(item["base_salary"]))
        rating = item.get("rating")
        emp_id = item.get("employee_id")
        if role == "Developer":
            obj = cls(*common, extra.get("programming_language", ""), rating=rating, employee_id=emp_id)
        elif role == "Manager":
            obj = cls(*common, int(extra.get("team_size", 1)), rating=rating, employee_id=emp_id)
        else:
            obj = cls(*common, int(extra.get("duration", 1)), rating=rating, employee_id=emp_id)
        employees.append(obj)

    departments = {name.lower(): Department(name) for name in data.get("departments", [])}
    for emp in employees:
        key = emp.department.lower()
        if key not in departments:
            departments[key] = Department(emp.department)
        departments[key].add_employee()
    return employees, departments

def save_salary_report(report):
    with open(SALARY_FILE, "a", encoding="utf-8") as file:
        file.write("\\n----- Salary Report -----\\n")
        for key, value in report.items():
            file.write(f"{key}: {value}\\n")

def save_promotion_result(employee, result):
    with open(PROMOTION_FILE, "a", encoding="utf-8") as file:
        file.write(f"{employee.employee_id} | {employee.name} | {type(employee).__name__} | {result}\\n")
