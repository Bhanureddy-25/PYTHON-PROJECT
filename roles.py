from employee import Employee

class Developer(Employee):
    def __init__(self, name, department, base_salary, programming_language, rating=None, employee_id=None):
        super().__init__(name, department, base_salary, rating, employee_id)
        self.programming_language = programming_language

    def display_role_details(self):
        return f"Role: Developer\\nProgramming Language: {self.programming_language}"

    def promotion_status(self):
        if self.rating is None:
            return "Not eligible for review yet: performance rating is pending."
        return "Eligible for promotion consideration." if self.rating >= 4 else "Not eligible for promotion consideration yet."

    def get_extra_data(self):
        return {"programming_language": self.programming_language}


class Manager(Employee):
    def __init__(self, name, department, base_salary, team_size, rating=None, employee_id=None):
        super().__init__(name, department, base_salary, rating, employee_id)
        self.team_size = team_size

    def display_role_details(self):
        return f"Role: Manager\\nTeam Size: {self.team_size}"

    def promotion_status(self):
        if self.rating is None:
            return "Not eligible for review yet: performance rating is pending."
        if self.rating >= 4 and self.team_size >= 3:
            return "Eligible for promotion consideration."
        return "Not eligible for promotion consideration yet."

    def get_extra_data(self):
        return {"team_size": self.team_size}


class Intern(Employee):
    def __init__(self, name, department, base_salary, duration, rating=None, employee_id=None):
        super().__init__(name, department, base_salary, rating, employee_id)
        self.duration = duration

    def display_role_details(self):
        return f"Internship Duration: {self.duration} months"

    def promotion_status(self):
        if self.rating is None:
            return "Not eligible for review yet: performance rating is pending."
        if self.rating >= 4 and self.duration >= 3:
            return "Eligible for full-time role consideration."
        return "Not eligible for full-time role consideration yet."

    def get_extra_data(self):
        return {"duration": self.duration}
