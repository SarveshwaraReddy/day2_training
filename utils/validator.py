import re

class ValidationError(Exception):
    pass


def validate_employee_id(employee_id):
    if not employee_id or not isinstance(employee_id, str):
        raise ValidationError("Employee ID must be a non-empty string")
    cleaned = employee_id.strip()
    if not cleaned:
        raise ValidationError("Employee ID must be a non-empty string")
    return cleaned


def validate_email(email):
    if not email or not isinstance(email, str):
        raise ValidationError("Email address must be a non-empty string")

    cleaned = email.strip()
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, cleaned):
        raise ValidationError(f"Invalid Email Format: {cleaned}")
    return cleaned


def validate_salary(salary):
    try:
        val = float(salary)
    except (ValueError, TypeError):
        raise ValidationError("Salary must be a valid number")

    if val <= 0:
        raise ValidationError("Salary must be a positive number and greater than 0")
    return val


def validate_experience(experience):
    try:
        val = float(experience)
        if not val.is_integer():
            raise ValueError
        val = int(val)
    except (ValueError, TypeError):
        raise ValidationError("Experience must be a valid integer")

    if val < 0 or val > 50:
        raise ValidationError("Experience must be a non-negative integer between 0 and 50")
    return val
