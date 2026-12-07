#Final Project

#Validator Class
class Validator:
    """A class for validating submitted information"""

    def validate_email(self, passed_email):
        """Validate an email address"""
        forbidden_characters = "!\"'# $%^&*()=+,<>/?;:[]{}\\"
        alphanumeric_count = 0

        if passed_email == "":
            return False

        for character in passed_email:
            if character in forbidden_characters:
                return False
            if character.isalnum():
                alphanumeric_count += 1

        return alphanumeric_count > len(passed_email) / 2

    def validate_id(self, passed_id, passed_max_length):
        """Validate an identification number"""
        return passed_id.isdigit() and len(passed_id) <= passed_max_length

    def validate_name(self, passed_name):
        """Validate an individual's name"""
        forbidden_characters = "!\"@#$%^&*()_=+,<>/?;:[]{}\\"
        letter_count = 0

        if passed_name == "":
            return False

        for character in passed_name:
            if character in forbidden_characters:
                return False
            if character.isalpha():
                letter_count += 1

        return letter_count > len(passed_name) / 2

    def validate_required(self, passed_information):
        """Check that required information is not blank"""
        return passed_information.strip() != ""

#Individual Parent Class
class Individual:
    """A parent class for representing an individual"""

    def __init__(self, name, email):
        """Initialize the individual's attributes"""
        self.name = name
        self.email = email

    def displayInformation(self):
        """Display the individual's information"""
        print("Name: " + self.name)
        print("Email: " + self.email)

#Instructor Child Class
class Instructor(Individual):
    """A class for representing an instructor"""

    def __init__(self, name, email, instructor_id, institution, degree):
        """Initialize the instructor's attributes"""
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.institution = institution
        self.degree = degree

    def displayInformation(self):
        """Display the instructor's information"""
        print("\nIndividual Type: Instructor")
        super().displayInformation()
        print("Instructor ID: " + self.instructor_id)
        print("Last Institution Graduated From: " + self.institution)
        print("Highest Degree Earned: " + self.degree)

#Student Child Class
class Student(Individual):
    """A class for representing a student"""

    def __init__(self, name, email, student_id, program):
        """Initialize the student's attributes"""
        super().__init__(name, email)
        self.student_id = student_id
        self.program = program

    def displayInformation(self):
        """Display the student's information"""
        print("\nIndividual Type: Student")
        super().displayInformation()
        print("Student ID: " + self.student_id)
        print("Program of Study: " + self.program)


#Main Program
validator = Validator()
college_records = []

while True:
    print("\nEnter Individual Information")
    individual_type = input("Is this individual a student or instructor? ").lower()

    while individual_type != "student" and individual_type != "instructor":
        print("Please enter student or instructor.")
        individual_type = input("Is this individual a student or instructor? ").lower()

    if individual_type == "student":
        student_id = input("Enter Student ID (7 digits or less): ")

        while not validator.validate_id(student_id, 7):
            print("Invalid Student ID. Please enter a numeric ID of 7 digits or less.")
            student_id = input("Enter Student ID: ")

        program = input("Enter Program of Study: ")

        while not validator.validate_required(program):
            print("Program of Study is required.")
            program = input("Enter Program of Study: ")

    else:
        instructor_id = input("Enter Instructor ID (5 digits or less): ")

        while not validator.validate_id(instructor_id, 5):
            print("Invalid Instructor ID. Please enter a numeric ID of 5 digits or less.")
            instructor_id = input("Enter Instructor ID: ")

        institution = input("Enter the last institution graduated from: ")

        while not validator.validate_required(institution):
            print("Institution is required.")
            institution = input("Enter the last institution graduated from: ")

        degree = input("Enter highest degree earned: ")

        while not validator.validate_required(degree):
            print("Highest degree earned is required.")
            degree = input("Enter highest degree earned: ")

    name = input("Enter individual's name: ")

    while not validator.validate_name(name):
        print("Invalid name. Please enter a name primarily containing letters.")
        name = input("Enter individual's name: ")

    email = input("Enter individual's email address: ")

    while not validator.validate_email(email):
        print("Invalid email. Please enter a valid email address.")
        email = input("Enter individual's email address: ")

    if individual_type == "student":
        new_individual = Student(name, email, student_id, program)
    else:
        new_individual = Instructor(name, email, instructor_id, institution, degree)

    college_records.append(new_individual)

    another_individual = input("\nWould you like to enter another individual? (yes/no): ").lower()

    while another_individual != "yes" and another_individual != "no":
        print("Please enter yes or no.")
        another_individual = input("Would you like to enter another individual? (yes/no): ").lower()

    if another_individual == "no":
        break

#Display College Records
print("\n========== COLLEGE RECORDS ==========")

for individual in college_records:
    individual.displayInformation()
    print("------------------------------------")