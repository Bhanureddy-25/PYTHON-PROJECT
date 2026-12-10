from abc import ABC, abstractmethod

class Employee(ABC):
    count = 0

    def __init__(self, name, dept, salary, rating):
        self.id = Employee.generate_id()
        self.name = name
        self.dept = dept
        self.salary = salary
        self.rating = rating
        Employee.count += 1

    @classmethod
    def generate_id(cls):
        return "EMP" + str(Employee.count + 1).zfill(3)

    @staticmethod
    def check_salary(salary):
        return salary > 0

    @staticmethod
    def check_rating(rating):
        return rating >= 1 and rating <= 5

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def calculate_incentive(self):
        pass

    @abstractmethod
    def promotion_status(self):
        pass

    def update_rating(self, rating):
        if Employee.check_rating(rating):
            self.rating = rating
            print("Rating updated successfully.")
        else:
            print("Invalid rating.")

    def display_details(self):
        print("\nEmployee ID:", self.id)
        print("Name:", self.name)
        print("Department:", self.dept)
        print("Role:", self.__class__.__name__)
        print("Base Salary:", self.salary)
        print("Calculated Salary:", self.calculate_salary())
        print("Performance Rating:", self.rating)
        print("Incentive:", self.calculate_incentive())
        print("Promotion:", self.promotion_status())
        self.display_role()

    def display_role(self):
        pass


class Developer(Employee):

    def __init__(self, name, dept, salary, rating, language):
        super().__init__(name, dept, salary, rating)
        self.language = language

    def calculate_salary(self):
        return self.salary + (self.salary * 10 / 100)

    def calculate_incentive(self):
        return self.salary * self.rating * 2 / 100

    def promotion_status(self):
        if self.rating >= 4:
            return "Eligible for promotion"
        else:
            return "Not eligible for promotion"

    def display_role(self):
        print("Programming Language:", self.language)


class Manager(Employee):

    def __init__(self, name, dept, salary, rating, team_size):
        super().__init__(name, dept, salary, rating)
        self.team_size = team_size

    def calculate_salary(self):
        return self.salary + (self.salary * 20 / 100)

    def calculate_incentive(self):
        return self.salary * self.rating * 3 / 100

    def promotion_status(self):
        if self.rating == 5 and self.team_size >= 3:
            return "Eligible for promotion"
        else:
            return "Not eligible for promotion"

    def display_role(self):
        print("Team Size:", self.team_size)


class Intern(Employee):

    def __init__(self, name, dept, salary, rating, duration):
        super().__init__(name, dept, salary, rating)
        self.duration = duration

    def calculate_salary(self):
        return self.salary

    def calculate_incentive(self):
        return self.salary * self.rating * 1 / 100

    def promotion_status(self):
        if self.rating >= 4 and self.duration >= 3:
            return "Eligible for full-time consideration"
        else:
            return "Not eligible for full-time consideration"

    def display_role(self):
        print("Internship Duration:", self.duration, "months")


class Department:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("\nDepartment:", self.name)


class EmployeeManagementSystem:

    def __init__(self):
        self.employees = []
        self.departments = [Department("General")]

    def get_number(self, message):
        while True:
            try:
                return int(input(message))
            except ValueError:
                print("Please enter a valid number.")

    def get_salary(self):
        while True:
            try:
                salary = float(input("Enter base salary: "))

                if Employee.check_salary(salary):
                    return salary
                else:
                    print("Salary must be greater than zero.")

            except ValueError:
                print("Enter a valid salary.")

    def find_employee(self, emp_id):
        for emp in self.employees:
            if emp.id.lower() == emp_id.lower():
                return emp
        return None

    def register_employee(self):

        print("\n--- Employee Registration ---")

        name = input("Enter employee name: ").strip()

        if name == "":
            print("Name cannot be empty.")
            return

        print("\nAvailable Departments:")
        for dept in self.departments:
            print(dept.name)

        dept_name = input("Enter department: ").strip()

        selected = None

        for dept in self.departments:
            if dept.name.lower() == dept_name.lower():
                selected = dept.name
                break

        if selected is None:
            print("Department not found. Add the department first.")
            return

        salary = self.get_salary()

        while True:
            rating = self.get_number("Enter rating (1-5): ")

            if Employee.check_rating(rating):
                break
            else:
                print("Rating must be between 1 and 5.")

        print("\n1. Developer")
        print("2. Manager")
        print("3. Intern")

        choice = self.get_number("Select employee role: ")

        if choice == 1:
            language = input("Enter programming language: ").strip()

            if language == "":
                print("Language cannot be empty.")
                return

            emp = Developer(name, selected, salary, rating, language)

        elif choice == 2:
            team = self.get_number("Enter team size: ")

            if team < 0:
                print("Team size cannot be negative.")
                return

            emp = Manager(name, selected, salary, rating, team)

        elif choice == 3:
            duration = self.get_number("Enter internship duration: ")

            if duration <= 0:
                print("Duration must be greater than zero.")
                return

            emp = Intern(name, selected, salary, rating, duration)

        else:
            print("Invalid role choice.")
            return

        self.employees.append(emp)

        print("\nEmployee registered successfully.")
        print("Employee ID:", emp.id)

    def view_all_employees(self):

        if len(self.employees) == 0:
            print("No employees found.")
            return

        print("\n--- All Employees ---")

        for emp in self.employees:
            print("\nID:", emp.id)
            print("Name:", emp.name)
            print("Role:", emp.__class__.__name__)
            print("Department:", emp.dept)
            print("Salary:", emp.calculate_salary())
            print("Incentive:", emp.calculate_incentive())

    def view_employee_summary(self):

        emp_id = input("Enter employee ID: ")
        emp = self.find_employee(emp_id)

        if emp is None:
            print("Employee not found.")
        else:
            print("\n--- Employee Summary ---")
            emp.display_details()

    def add_department(self):

        name = input("Enter department name: ").strip()

        if name == "":
            print("Department name cannot be empty.")
            return

        for dept in self.departments:
            if dept.name.lower() == name.lower():
                print("Department already exists.")
                return

        dept = Department(name)
        self.departments.append(dept)

        print("Department added successfully.")

    def view_departments(self):

        print("\n--- Department Details ---")

        for dept in self.departments:

            dept.display()
            total = 0

            for emp in self.employees:
                if emp.dept.lower() == dept.name.lower():
                    total += 1

            print("Total Employees:", total)

            if total == 0:
                print("No employees in this department.")
            else:
                print("Employees:")

                for emp in self.employees:
                    if emp.dept.lower() == dept.name.lower():
                        print(emp.id, "-", emp.name)

    def update_rating(self):

        emp_id = input("Enter employee ID: ")
        emp = self.find_employee(emp_id)

        if emp is None:
            print("Employee not found.")
            return

        rating = self.get_number("Enter new rating (1-5): ")
        emp.update_rating(rating)

    def calculate_details(self):

        emp_id = input("Enter employee ID: ")
        emp = self.find_employee(emp_id)

        if emp is None:
            print("Employee not found.")
            return

        print("\n--- Salary Details ---")
        print("Name:", emp.name)
        print("Role:", emp.__class__.__name__)
        print("Base Salary:", emp.salary)
        print("Calculated Salary:", emp.calculate_salary())
        print("Incentive:", emp.calculate_incentive())

    def check_promotion(self):

        emp_id = input("Enter employee ID: ")
        emp = self.find_employee(emp_id)

        if emp is None:
            print("Employee not found.")
            return

        print("\n--- Promotion Details ---")
        print("Name:", emp.name)
        print("Role:", emp.__class__.__name__)
        print("Rating:", emp.rating)
        print("Result:", emp.promotion_status())

    def run(self):

        while True:

            print("\n===== EMPLOYEE ROLE MANAGEMENT =====")
            print("1. Register Employee")
            print("2. View All Employees")
            print("3. View Employee Summary")
            print("4. Add Department")
            print("5. View Departments")
            print("6. Update Performance Rating")
            print("7. Calculate Salary and Incentive")
            print("8. Check Promotion Eligibility")
            print("9. Exit")

            choice = self.get_number("Enter your choice: ")

            if choice == 1:
                self.register_employee()

            elif choice == 2:
                self.view_all_employees()

            elif choice == 3:
                self.view_employee_summary()

            elif choice == 4:
                self.add_department()

            elif choice == 5:
                self.view_departments()

            elif choice == 6:
                self.update_rating()

            elif choice == 7:
                self.calculate_details()

            elif choice == 8:
                self.check_promotion()

            elif choice == 9:
                print("\nThank you for using the system.")
                print("Total Employees:", Employee.count)
                break

            else:
                print("Invalid choice. Select between 1 and 9.")


if __name__ == "__main__":

    obj = EmployeeManagementSystem()
    obj.run()
