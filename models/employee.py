class Employee:
    def __init__(self, employee_id:str,name:str,email:str,department:str,salary:float,experience:float):
        self.employee_id=employee_id
        self.name=name
        self.email=email
        self.department=department
        self.salary=float(salary)
        self.experience=float(experience)
    
    def display_details(self):
        print("=" * 40)
        print(f"Employee Details (ID: {self.employee_id})")
        print("=" * 40)
        print(f"Name:        {self.name}")
        print(f"Email:       {self.email}")
        print(f"Department:  {self.department}")
        print(f"Salary:      ${self.salary:,.2f}")
        print(f"Experience:  {self.experience:.1f} Years")
        print(f"Bonus:       ${self.calculate_bonus():,.2f}")
        print("=" * 40)

    def update_details(self, name: str = None, email: str = None, department: str = None, salary: float = None, experience: float = None):
        if name is not None:
            self.name = name
        if email is not None:
            self.email = email
        if department is not None:
            self.department = department
        if salary is not None:
            self.salary = float(salary)
        if experience is not None:
            self.experience = float(experience)

    def calculate_bonus(self):
        if self.experience >= 10:
            percentage = 0.20
        elif self.experience >= 5:
            percentage = 0.15
        elif self.experience >= 2:
            percentage = 0.10
        else:
            percentage = 0.05
        return self.salary * percentage

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "salary": self.salary,
            "experience": self.experience,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            employee_id=data["employee_id"],
            name=data["name"],
            email=data["email"],
            department=data["department"],
            salary=data["salary"],
            experience=data["experience"],
        )