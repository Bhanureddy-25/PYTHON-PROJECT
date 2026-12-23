INCENTIVE_RATES = {1: 0.02, 2: 0.04, 3: 0.06, 4: 0.08, 5: 0.10}

def calculate_salary(employee):
    base = employee.base_salary
    rate = INCENTIVE_RATES.get(employee.rating, 0)
    incentive = base * rate
    gross = base + incentive
    employer = base * 0.05
    deduction = base * 0.05
    return {"employee_id": employee.employee_id, "name": employee.name,
            "base_salary": base, "rating": employee.rating,
            "incentive_rate": rate * 100, "incentive": incentive,
            "gross_salary": gross, "employer_contribution": employer,
            "employee_deduction": deduction, "ctc": base + incentive + employer,
            "take_home": gross - deduction}

def display_salary(report):
    rating = report["rating"] if report["rating"] is not None else "Not Rated"
    print("\\n----- Salary Details (Monthly) -----")
    print(f"Employee ID: {report['employee_id']}")
    print(f"Name: {report['name']}")
    print(f"Performance Rating: {rating}")
    print(f"Base Salary: Rs. {report['base_salary']:.2f}")
    print(f"Incentive Rate: {report['incentive_rate']:.0f}%")
    print(f"Incentive: Rs. {report['incentive']:.2f}")
    print(f"Gross Salary: Rs. {report['gross_salary']:.2f}")
    print(f"Employer Contribution (5%): Rs. {report['employer_contribution']:.2f}")
    print(f"Employee Deduction (5%): Rs. {report['employee_deduction']:.2f}")
    print(f"CTC: Rs. {report['ctc']:.2f}")
    print(f"Take-Home Salary: Rs. {report['take_home']:.2f}")
