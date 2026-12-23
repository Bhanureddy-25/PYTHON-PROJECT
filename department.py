class Department:
    def __init__(self, name):
        self.name = name
        self.employee_count = 0

    def add_employee(self):
        self.employee_count += 1

    def get_details(self):
        return f"{self.name} - {self.employee_count} employee(s)"
