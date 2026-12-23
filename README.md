# Employee Management System

A beginner-friendly Python console project to manage Developer, Manager and Intern employees. It supports employee registration, employee summaries, department management, performance reviews, salary calculation and promotion checks.

## Features
- Register Developer, Manager and Intern employees.
- Generate unique employee IDs.
- Validate names, salary, numeric inputs, ratings and menu choices.
- View all employees and individual summaries.
- Add departments and view employee counts.
- Register new employees as **Not Rated**.
- Conduct a separate performance review after the employee has completed work.
- Calculate incentive, gross salary, CTC, deductions and take-home salary.
- Check role-based promotion consideration.
- Save employee records and reports in text files.

## Files
| File | Purpose |
|---|---|
| `main.py` | Main menu and program flow |
| `employee.py` | Abstract Employee class |
| `roles.py` | Developer, Manager and Intern classes |
| `department.py` | Department class |
| `salary.py` | Salary and incentive calculations |
| `validation.py` | Input validation |
| `file_handler.py` | Save and load records |
| `employee_records.txt` | Employee and department records |
| `salary_reports.txt` | Salary report history |
| `promotion_results.txt` | Promotion check history |

## Run
Install Python 3, open this folder in a terminal, and run:

```bash
python main.py
```

No external packages are required.

## Performance Rating
A new employee is marked **Not Rated** at joining. A rating is added later using the Conduct Performance Review menu. For interns and freshers, consider learning progress, task completion, attendance, communication and willingness to learn.

| Rating | Description | Incentive |
|---|---|---:|
| 1 | Poor | 2% |
| 2 | Needs Improvement | 4% |
| 3 | Meets Expectations | 6% |
| 4 | Very Good | 8% |
| 5 | Excellent | 10% |
| Not Rated | Review pending | 0% |

## Salary Calculation
All amounts are monthly. This project uses simplified academic assumptions:
- Incentive = Base Salary × Incentive Percentage
- Gross Salary = Base Salary + Incentive
- Employer Contribution = 5% of Base Salary
- Employee Deduction = 5% of Base Salary
- CTC = Base Salary + Incentive + Employer Contribution
- Take-Home = Gross Salary − Employee Deduction

These percentages are project assumptions, not official Indian payroll or tax rules.

## OOP Concepts
- **Abstraction:** `Employee` is an abstract base class.
- **Inheritance:** The three role classes inherit from `Employee`.
- **Method Overriding:** Each role defines its own role details and promotion logic.
- **Polymorphism:** The same methods behave according to the employee object.
- **Encapsulation:** Employee data and operations are grouped in classes.
- **Class Method:** Employee ID generation uses a class method.
- **Class Variable:** `employee_count` is shared by Employee objects.
- **Exception Handling:** Invalid numeric input is handled using `try-except`.

## Text File Storage
Employee and department data are stored in `employee_records.txt` using JSON text formatting. Salary and promotion reports are appended to their respective `.txt` files.
