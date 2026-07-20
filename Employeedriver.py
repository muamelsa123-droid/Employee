#****************************************************************************************************
#
# Name: Muamel Al-Ebadi
# Course: COSC 2110 Computer Languages: Python
# Assignment: Employeedriver.py
# Due Date: 03/06/2025
# Description:
# This program uses the employee class to add employee to dat file
#
#****************************************************************************************************


import pickle
import Employee

FILENAME = 'employee.dat'

#****************************************************************************************************

def load_employees():
    employee_dict = {}
    try:
        in_file = open(FILENAME, 'rb')
        employee_dict = pickle.load(in_file)
    except IOError:
        print('Error opening the file')
    except EOFError:
        print('File is empty')
    return employee_dict

#****************************************************************************************************


def save_employees(employee_dict):
    try:
        out_file = open(FILENAME, 'wb')
        pickle.dump(employee_dict, out_file)
        out_file.close()
    except IOError:
        print('Error opening the file.')

#****************************************************************************************************


def get_user_choice():
    choice = 0
    while choice != 5:
        print ('Menu')
        print ('-' * 40)
        print ('1. Look up an employee')
        print ('2. Add a new employee')
        print ('3. Change employee details')
        print ('4. Delete an employee')
        print ('5. Quit')
        try:
            choice = int(input('Enter your choice: '))
            if choice < 0 or choice > 5:
               choice = int(input('Please input a valid input: '))
            else:
                return choice
        except ValueError:
            print('Invalid input.')

#****************************************************************************************************

def look_up(employee_dict):
    emp_id = int(input('Enter employee ID number: '))
    if emp_id in employee_dict:
        print(employee_dict[emp_id])
        return
    else:
        print('The specified ID number was not found.')
        return

def add(employee_dict):
    emp_id = int(input('Enter employee ID number: '))
    if emp_id in employee_dict:
        print('An employee with that ID already exists.')
        return
    name = input('Enter employee name: ')
    department = input('Enter department: ')
    title = input('Enter job title: ')
    
    new_employee = Employee.Employee(name, emp_id, department, title)
    employee_dict[emp_id] = new_employee

#****************************************************************************************************

def change(employee_dict):
    emp_id = int(input('Enter employee ID number to change: '))
    if emp_id in employee_dict:
        name = input('Enter new name: ')
        department = input('Enter new department: ')
        title = input('Enter new job title: ')
        changed_emp = Employee.Employee(name, emp_id, department, title)
        employee_dict[emp_id] = changed_emp
        print('Employee details updated successfully.')
    else:
        print('The specified ID number was not found.')

#****************************************************************************************************

def delete(employee_dict):
        emp_id = int(input('Enter employee ID number to delete: '))
        if emp_id in employee_dict:
            del employee_dict[emp_id]
            print('Employee deleted successfully.')
        else:
            print('The specified ID number was not found.')

#****************************************************************************************************

def main():
    emp1 = Employee.Employee('Susan Meyers', 47899,'Accounting', 'Vice President')
    emp2 = Employee.Employee('Mark Jones', 39119, 'IT', 'Programmer')
    emp3 = Employee.Employee('Joy Rogers', 81774,'Manufacturing', 'Engineer')
    dictionary = {47899:emp1,39119:emp2,81774:emp3};
    save_employees(dictionary)
    employee_dict = load_employees()
    
    num_inputs = 0 

    while num_inputs < 5: 
        choice = get_user_choice()

        if choice == 1:
            look_up(employee_dict)
        elif choice == 2:
            add(employee_dict)
        elif choice == 3:
            change(employee_dict)
        elif choice == 4:
            delete(employee_dict)
        elif choice == 5:
            save_employees(employee_dict)
            print("Goodbye!")
            break

        num_inputs += 1

#****************************************************************************************************


if __name__ == '__main__':
    main()

#****************************************************************************************************



'''Menu
----------------------------------------
1. Look up an employee
2. Add a new employee
3. Change employee details
4. Delete an employee
5. Quit
Enter your choice: 1
Enter employee ID number:  81774
ID: 81774
Name: Joy Rogers
Department: Manufacturing
Title: Engineer
Menu
----------------------------------------
1. Look up an employee
2. Add a new employee
3. Change employee details
4. Delete an employee
5. Quit
Enter your choice: 2
Enter employee ID number: 81201
Enter employee name: Bobby
Enter department: Boss
Enter job title: Boss
Menu
----------------------------------------
1. Look up an employee
2. Add a new employee
3. Change employee details
4. Delete an employee
5. Quit
Enter your choice: 3
Enter employee ID number to change: 81201
Enter new name: Bobby Jr
Enter new department: Janitor
Enter new job title: Cleaning crew
Employee details updated successfully.
Menu
----------------------------------------
1. Look up an employee
2. Add a new employee
3. Change employee details
4. Delete an employee
5. Quit
Enter your choice: 1
Enter employee ID number: 81201
ID: 81201
Name: Bobby Jr
Department: Janitor
Title: Cleaning crew
Menu
----------------------------------------
1. Look up an employee
2. Add a new employee
3. Change employee details
4. Delete an employee
5. Quit
Enter your choice: 4
Enter employee ID number to delete: 81201
Employee deleted successfully.
'''

                         
        
