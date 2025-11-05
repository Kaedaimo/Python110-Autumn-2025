# ------------------------------------------------------------------------------------------ #
# Title: Working With JSON Files
# Desc: Shows how work with data and save it to a json file
# Change Log: (Who, When, What)
#   Kaeli Deng,11/02/2025,Created Script
# ------------------------------------------------------------------------------------------ #

#Import JSON module to script
import json

# Define the Data Constants
FILE_NAME:str = "MyLabData.json"

# Define the program's data
MENU:str = '''
---- Student GPAs --------------------
   Select from the following menu:
    1. Show current student data
    2. Enter new student data
    3. Save data to a file
    4. Exit the program
'''

student_first_name:str = ''
student_last_name:str = ''
student_gpa:float = 0.0
menu_choice:str = ''
student_data:dict = {}
students:list = []
file_data:str = ""
file = None

# When the program starts, read the file data into a list of dictionary rows (table)


# Extract the data from the file
#file = open(FILE_NAME,"r")
#for row in file:
    # Transform the data from the file
#    student_data = row.split(',')
#    student_data = {"FirstName": student_data[0],
#                    "LastName": student_data[1],
#                    "GPA": float(student_data[2].strip())}
    # Load it into the collection
#    students.append(student_data)
#file.close()

try:

    #Extract the data form the json file
    file = open(FILE_NAME, 'r')
    students = json.load(file)
    file.close()

except FileNotFoundError as e:
    print("Text file must exist before running this script!\n")
    print("---Technical Error Message---")
    print(e, e.__doc__, type(e), sep='\n')
except Exception as e:
    print("There was a non-specific error!\n")
    print(e, e,__doc__, type(e), sep='\n')
finally:
    if file.closed == False:
        file.close()


# Repeat the follow tasks
while True:
    print(MENU)
    menu_choice = input("What do you want to do?: ")
    print()
    # display the table's current data
    if menu_choice == "1":
        for student in students:
            if student["GPA"] >= 4.0:
                message = " {} {} earned an A with a {:.2f} GPA."
            elif student["GPA"] >= 3.0:
                message = " {} {} earned an B with a {:.2f} GPA."
            elif student["GPA"] >= 2.0:
                message = " {} {} earned an C with a {:.2f} GPA."
            elif student["GPA"] >= 1.0:
                message = " {} {} earned an D with a {:.2f} GPA."
            else:
                message = " {} {}'s {:.2f} GPA was not a passing grade"
            print(message.format(student["FirstName"],student["LastName"],student["GPA"]))
        continue
   # Add data to the table
    elif menu_choice == "2":
        try:
            student_first_name = input("What is the student's first name? ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("What is the student's last name? ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            try: #using a nested try block to capture when an input cannot be changed to a float
                student_gpa = float(input("What is the student's GPA? "))
            except ValueError:
                raise ValueError("GPA must be a numeric value.")
            student_data = {"FirstName":student_first_name,
                            "LastName":student_last_name,
                            "GPA":float(student_gpa)}
            students.append(student_data)

        except ValueError as e:
            print(e) #Prints the custom message
            print("--Technical Error Message--")
            print(e.__doc__)
            print(e.__str__())
        except Exception as e:
            print("There was a non-specific error!\n")
            print("---Technical Error Message---")
            print(e, e.__doc__, type(e), sep='\n')

        continue

    # Save the data to the file
    elif menu_choice == "3":
#        file = open(FILE_NAME,"w")
#        for student in students:
#            file.write(f"{student['FirstName']},{student['LastName']},{student['GPA']}\n")
#        file.close()
#        print("Data saved to file")
        try:
            file = open(FILE_NAME, 'w')
            json.dump(students, file,indent=2)
            file.close()
            continue
        except TypeError as e:
            print("Please check that the data is a valid JSON format\n")
            print("---Technical Error Message---")
            print(e, e.__doc__, type(e), sep='\n')
        except Exception as e:
            print("--Technical Error Message--")
            print("Built-In Python error info: ")
            print(e, e.__doc__, type(e), sep='\n')
        finally:
            if file.closed == False:
                file.close()

    # Exit the program
    elif menu_choice == "4":
        print("Thank you for using this program")
        break
