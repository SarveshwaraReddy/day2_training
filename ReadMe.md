# Employee Management System

## Overview

A simple command-line Employee Management System written in Python. The program lets users add, view, search, update, and delete employee records, and also calculate salary slips with bonus tiers.

## Tech Used

- Python 3
- Standard library modules:
  - `json` for data persistence
  - `os` for file and directory handling
  - `re` for email validation
  - `sys` for program exit handling
- Project structure:
  - `main.py` - application entry point and menu interface
  - `models/employee.py` - employee data model and business logic
  - `services/employee_manager.py` - employee storage, validation, and persistence
  - `utils/helper.py` - display helpers and salary slip formatting
  - `utils/validator.py` - input validation helper functions
  - `data/employees.json` - persisted employee records

## How to Run

1. Open a terminal in the project root folder (`employee_system`).
2. Make sure Python 3 is installed.
3. Run the application:

```bash
python main.py
```

4. Follow the on-screen menu to manage employee records.

## Features

- Add a new employee with ID, name, email, department, salary, and experience
- List all stored employees
- Search employee by ID and view details
- Update employee information
- Delete employee records
- Calculate salary slip and bonus based on experience
- Persist data to `data/employees.json`

## Important Notes

- Employee IDs must be non-empty strings.
- Email addresses are validated using a simple regular expression.
- Salary must be a positive number greater than zero.
- Experience is validated as an integer between 0 and 50.
- If `data/employees.json` does not exist, the application starts with an empty database and creates the file when the first employee is added.
- Use option `7` from the menu to exit safely.

## Optional Improvements

- Add automated tests for validation and persistence
- Add command-line arguments for batch import/export
- Replace JSON persistence with a database for larger datasets
