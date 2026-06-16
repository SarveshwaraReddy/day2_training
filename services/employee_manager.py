import os
import json
from models.employee import Employee
from utils.validator import validate_employee_id, validate_email, validate_salary, validate_experience, ValidationError

class EmployeeManager:
    def __init__(self, filepath="data/employees.json"):
        self.filepath = filepath
        self.employees = {}
        self.load_data()

    def add_employee(self, employee):
        employee_id = validate_employee_id(employee.employee_id)
        employee.email = validate_email(employee.email)
        employee.salary = validate_salary(employee.salary)
        employee.experience = validate_experience(employee.experience)

        if employee_id in self.employees:
            raise ValidationError(f"{employee_id} already exists")

        self.employees[employee_id] = employee
        self.save_data()
        return True
    
    def view_employees(self):
        return list(self.employees.values())
    
    def search_employee(self,employee_id):
        emp_id = validate_employee_id(employee_id)
        if emp_id not in self.employees:
            raise KeyError(f"Employee_id {emp_id} not found")
        return self.employees[emp_id]
    
    def update_employee(self, employee_id,name=None,email=None,department=None,salary=None,experience=None):
        employee = self.search_employee(employee_id)
        
        if email is not None:
            validate_email(email)
        if salary is not None:
            validate_salary(salary)
        if experience is not None:
            validate_experience(experience)
            
        employee.update_details(name=name,email=email,department=department,salary=salary,experience=experience)
        self.save_data()
        return True
    
    def delete_employee(self,employee_id):
        emp_id = validate_employee_id(employee_id)
        if emp_id not in self.employees:
            raise KeyError(f"Employee ID {emp_id} not found")
        del self.employees[emp_id]
        self.save_data()
        return True
    
    def save_data(self):
        try:
            dir_name = os.path.dirname(self.filepath)
            if dir_name and not os.path.exists(dir_name):
                os.makedirs(dir_name)
                
            data_list = [emp.to_dict() for emp in self.employees.values()]
            with open(self.filepath,"w") as f:
                json.dump(data_list,f,indent=4)
        except Exception as e:
            print(f"Error saving data {e}")
            
    def load_data(self):
        self.employees = {}
        if not os.path.exists(self.filepath):
            print(f"warning : Data file {self.filepath} not found. Starting with empty database ")
            return 
        
        try:
            with open(self.filepath,"r") as f:
                data_list = json.load(f)
                for item in data_list:
                    emp = Employee.from_dict(item)
                    self.employees[emp.employee_id]=emp
        except json.JSONDecodeError:
            print(f"Warning data file {self.filepath} contains invalid JSON")
        except Exception as e:
            print(f"Error loading data : {e}")