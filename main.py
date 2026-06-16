import sys
from models.employee import Employee
from services.employee_manager import EmployeeManager
from utils.validator import ValidationError
from utils.helper import print_header, format_salary_slip

def get_input(prompt, default=None):
    val = input(prompt).strip()
    if not val and default is not None:
        return default
    return val

def main():
    manager = EmployeeManager()
    
    while True:
        print_header("Employee Management System")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Calculate Salary Slip & Bonus")
        print("7. Exit")
        print("=" * 50)
        
        choice = input("Enter your choice (1-7): ").strip()
        
        try:
            if choice == "1":
                print_header("Add New Employee")
                emp_id = get_input("Enter Employee ID: ")
                name = get_input("Enter Name: ")
                email = get_input("Enter Email: ")
                dept = get_input("Enter Department: ")
                salary = get_input("Enter Salary: ")
                experience = get_input("Enter Experience (Years): ")
                
                
                new_emp = Employee(
                    employee_id=emp_id,
                    name=name,
                    email=email,
                    department=dept,
                    salary=salary,
                    experience=experience
                )
                manager.add_employee(new_emp)
                print(f"\n[Success] Employee '{name}' (ID: {emp_id}) added successfully!")
                
            elif choice == "2":
                print_header("All Employees")
                employees = manager.view_employees()
                if not employees:
                    print("No employees found.")
                else:
                    for emp in employees:
                        print(f"ID: {emp.employee_id:<6} | Name: {emp.name:<15} | Dept: {emp.department:<12} | Salary: ${emp.salary:,.2f} | Exp: {emp.experience} yrs")
                        
            elif choice == "3":
                print_header("Search Employee")
                emp_id = get_input("Enter Employee ID to search: ")
                emp = manager.search_employee(emp_id)
                emp.display_details()
                
            elif choice == "4":
                print_header("Update Employee Details")
                emp_id = get_input("Enter Employee ID to update: ")
                # Check if exists first to raise error if not
                emp = manager.search_employee(emp_id)
                
                print(f"Leave field empty to retain current value.")
                name = get_input(f"Enter Name [{emp.name}]: ", emp.name)
                email = get_input(f"Enter Email [{emp.email}]: ", emp.email)
                dept = get_input(f"Enter Department [{emp.department}]: ", emp.department)
                salary = get_input(f"Enter Salary [{emp.salary}]: ", str(emp.salary))
                experience = get_input(f"Enter Experience [{emp.experience}]: ", str(emp.experience))
                
                manager.update_employee(
                    employee_id=emp_id,
                    name=name,
                    email=email,
                    department=dept,
                    salary=salary,
                    experience=experience
                )
                print(f"\n[Success] Employee ID '{emp_id}' updated successfully!")
                
            elif choice == "5":
                print_header("Delete Employee")
                emp_id = get_input("Enter Employee ID to delete: ")
                confirm = get_input(f"Are you sure you want to delete ID '{emp_id}'? (y/n): ").lower()
                if confirm == "y":
                    manager.delete_employee(emp_id)
                    print(f"\n[Success] Employee ID '{emp_id}' deleted successfully.")
                else:
                    print("\nDeletion cancelled.")
                    
            elif choice == "6":
                print_header("Calculate Salary & Bonus")
                emp_id = get_input("Enter Employee ID: ")
                emp = manager.search_employee(emp_id)
                format_salary_slip(emp)
                
            elif choice == "7":
                print("\nThank you for using Employee Management System. Goodbye!")
                sys.exit(0)
                
            else:
                print("\n[Error] Invalid choice. Please enter a number between 1 and 7.")
                
        except ValidationError as ve:
            print(f"\n[Validation Error] {ve}")
        except KeyError as ke:
            print(f"\n[Error] {ke.args[0]}")
        except ValueError as ve2:
            print(f"\n[Error] Invalid input value: {ve2}")
        except Exception as e:
            print(f"\n[Unexpected Error] {e}")

if __name__ == "__main__":
    main()
