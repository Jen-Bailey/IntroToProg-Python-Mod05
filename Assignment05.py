# ----------------------------------------------------------------------------------------- #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, and exception handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   J Bailey,8/11/25, Edited Script
#   J Bailey,8/12/25, Edited Script
# ------------------------------------------------------------------------------------------ #

# Load necessary libraries
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# Define the Data Constants
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
student_first_name: str = ''  # Holds the first name of a student entered by the user.
student_last_name: str = ''  # Holds the last name of a student entered by the user.
course_name: str = ''  # Holds the name of a course entered by the user.
student_data: dict = {}  # one row of student data (TODO: Change this to a Dictionary-DONE)
students: list = []  # a table of student data
# csv_data: str = ''  # Holds combined CSV data. Note: Remove later since it is NOT needed with the JSON File
file = None  # Holds a reference to an opened file.
menu_choice: str = '' # Hold the choice made by the user.


# When the program starts, read the file data into a list of dictionaries
# Extract the data from the file
try:
    file = open(FILE_NAME, "r")
    students = json.load(file)
except FileNotFoundError as oops:
    print('Error - file does not exist')
    print("Technical details:")
    print(oops)
    print(oops.__doc__)
    print(oops.__str__())
finally:
    if file.closed == False:
        file.close()

# Present and Process the data
while (True):

    # Present the menu of choices
    print(MENU)
    menu_choice = input("What would you like to do: ")

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        try:
            student_first_name = input("Enter the student's first name: ")
            if student_first_name == '':
                raise ValueError("Error - student first name cannot be empty")
            if not student_first_name.isalpha():
                raise ValueError("Error - student first name cannot include numbers")

            student_last_name = input("Enter the student's last name: ")
            if student_last_name == '':
                raise ValueError("Error - student first name cannot be empty")
            if not student_last_name.isalpha():
                raise ValueError("Error - student first name cannot include numbers")

            course_name = input("Please enter the name of the course: ")
            if course_name == '':
                raise ValueError("Error - course name cannot be empty")

            student_data = {"FirstName":student_first_name,
                            "LastName":student_last_name,
                            "CourseName":course_name}
            students.append(student_data)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            print(e)  # Prints the custom message
            print("-- Technical Error Message -- ")
            print(e.__doc__)
            print(e.__str__())
        continue

    # Present the current data
    elif menu_choice == "2":

        # Process the data to create and display a custom message
        # NOTE: assignment instructions appear to ask that data be
        # printed twice here, once as an f string and once as a csv string,
        # so that's what I did
        print("-"*50)
        for student in students:
            print(f'Student {student["FirstName"]} {student["LastName"]} is enrolled in {student["CourseName"]}')
        print("-"*50)
        for student in students:
            print(f'{student["FirstName"]},{student["LastName"]},{student["CourseName"]}')
        print("-"*50)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        try:
            file = open(FILE_NAME, "w")
            json.dump(students, file)
            # Per assignment instructions, printing the data in students again here.
            # No format was specified, so I just printed the data for 1 student per line.
            print('This is the data you have saved: ')
            for student in students:
                print(f"{student['FirstName']} {student['LastName']} - {student['CourseName']}")
        except FileNotFoundError as oops:
            print('Error - file does not exist')
            print("Technical details:")
            print(oops)
            print(oops.__doc__)
            print(oops.__str__())
        finally:
            if file.closed == False:
                file.close()
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, 3, or 4")

print("Program Ended")
