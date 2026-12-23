from abc import ABC, abstractmethod

class Employee(ABC):
    employee_count = 0

    def __init__(self, name, department, base_salary, rating=None, employee_id=None):
        self.employee_id = employee_id or self.generate_employee_id()
        self.name = name
        self.department = department
        self.base_salary = base_salary
        self.rating = rating
        Employee.employee_count += 1

    @classmethod
    def generate_employee_id(cls):
        return f"EMP{Employee.employee_count + 1:03d}"

    @abstractmethod
    def display_role_details(self):
        pass

    @abstractmethod
    def promotion_status(self):
        pass

    def update_rating(self, rating):
        self.rating = rating

    def get_details(self):
        rating = self.rating if self.rating is not None else "Not Rated"
        return (f"Employee ID: {self.employee_id}\nName: {self.name}\n"
                f"Department: {self.department}\nRole: {type(self).__name__}\n"
                f"Base Salary: Rs. {self.base_salary:.2f}\nPerformance Rating: {rating}")

    def get_extra_data(self):
        return {}

    def to_dict(self):
        return {"employee_id": self.employee_id, "name": self.name,
                "department": self.department, "base_salary": self.base_salary,
                "rating": self.rating, "role": type(self).__name__,
                "extra": self.get_extra_data()}
