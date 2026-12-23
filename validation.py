def get_name(prompt="Enter employee name: "):
    while True:
        name = input(prompt).strip()
        parts = name.split()
        if parts and all(part.isalpha() for part in parts):
            return " ".join(parts)
        print("Invalid name. Use alphabets and spaces only.")

def get_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Enter a whole number greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")

def get_rating():
    while True:
        try:
            rating = int(input("Enter performance rating (1-5): "))
            if 1 <= rating <= 5:
                return rating
            print("Rating must be between 1 and 5.")
        except ValueError:
            print("Please enter a whole number from 1 to 5.")

def get_menu_choice():
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 1 <= choice <= 9:
                return choice
            print("Choose a number from 1 to 9.")
        except ValueError:
            print("Please enter a valid menu number.")
