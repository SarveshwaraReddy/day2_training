from models.employee import Employee as employee

def print_header(title):
    print("\n" + "=" * 50)
    print(f"{title.upper()}".center(50,"*"))
    print("="*50)
    
def format_salary_slip(employee):
    bonus = employee.calculate_bonus()
    total_salary= employee.salary+bonus
    
    if employee.experience >= 10:
        pct = "20%"
    elif employee.experience >=5:
        pct = "15%"
    elif employee.experience >=2:
        pct = "10%"
    else:
        pct = "5%"
        
    print("\n" + "-" * 50)
    print("              ANNUAL SALARY SLIP & BONUS            ")
    print("-" * 50)
    print(f" Employee ID : {employee.employee_id}")
    print(f" Name        : {employee.name}")
    print(f" Department  : {employee.department}")
    print(f" Experience  : {employee.experience} Year(s) ({pct} Bonus Tier)")
    print("-" * 50)
    print(f" Base Salary : ${employee.salary}")
    print(f" Bonus       : ${bonus}")
    print("-" * 50)
    print(f" Net Payout  : ${total_salary}")
    print("-" * 50 + "\n")