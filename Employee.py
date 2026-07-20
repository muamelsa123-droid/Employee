#****************************************************************************************************
#
# Name: Muamel Al-Ebadi
# Course: COSC 2110 Computer Languages: Python
# Assignment: Employee.py
# Due Date: 03/06/2025
# Description:
# This program is the employee class, it takes name, id_name, department and title of each employee
#
#****************************************************************************************************

class Employee:
    def __init__(self, name = 'x', id_number = 123, department = 'x', title = 'x'):
        self.__name = name
        self.__emp_id = id_number
        self.__department = department
        self.__title = title
        
#****************************************************************************************************


    def get_name(self):
        return self.__name

#****************************************************************************************************

    def get_emp_id(self):
        return self.__emp_id

#****************************************************************************************************

    def get_department(self):
        return self.__department

#****************************************************************************************************

    def get_title(self):
        return self.__title

#****************************************************************************************************

    def __str__(self):
        return "ID: " + str(self.__emp_id) + "\nName: " + self.__name + "\nDepartment: " + self.__department + "\nTitle: " + self.__title

#****************************************************************************************************
    
