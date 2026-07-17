# Employee Management System (EMS) Console Application

A simple, clean, and robust command-line interface (CLI) application for managing employee details, written in Python. This project is built following strict coding best practices for beginners.

## How to Run the Application

### Prerequisites
- Python 3.x installed on your machine.

### Run the Application
From the project folder, run the following command in your terminal/command prompt:
```bash
python main.py
```

### Run Unit Tests
To execute the automated unit tests, run the following command:
```bash
python -m unittest test_employee_service.py
```

---

## Features Implemented

1. **Add Employee Details**: Add a new employee with Employee ID, Name, Email, Department, Designation, and Joining Date.
2. **View All Employees**: Display a structured tabular view of all employees.
   - **Sorting**: (Bonus) Sort employees alphabetically by their name.
   - **Filtering**: (Bonus) Filter the displayed list by a specific department.
3. **Search Employee by ID**: Instantly look up an employee's detailed profile by their unique ID (case-insensitive).
4. **Update Employee Details**: Edit existing details. Pressing Enter on any input keeps the current value, allowing quick edits of specific fields.
5. **Delete Employee**: Remove an employee profile permanently after confirmation.
6. **Data Persistence**: (Bonus) Saves all employee records automatically to a local JSON file (`employees.json`).

---

## Coding Best Practices Followed

1. **Meaningful Naming**: Classes, methods, and variables have self-describing, clean names matching their responsibilities.
2. **Single Responsibility Principle (SRP)**: Methods are kept small and focused.
   - `Employee` is solely a model container.
   - `EmployeeService` handles business validations and database persistence.
   - `main.py` is dedicated exclusively to console I/O and user interaction.
3. **Validation & Integrity**:
   - Ensures Employee ID, Name, and Joining Date are not empty.
   - Validates that email conforms to standard formats (using regular expressions).
   - Validates that the joining date matches the `YYYY-MM-DD` format.
   - Prevents registration of duplicate Employee IDs.
4. **Robust Error Handling**: Program prompts and validates user input step-by-step, handling invalid entries gracefully without crashing.
5. **Graceful Defaults**: During employee updates, current values are shown in brackets, allowing the user to press Enter to keep the existing value.
6. **Self-Documenting Code**: Avoided redundant comments, writing descriptive method headers and clean control flows instead.

---

## Example Console Output Screenshots

### Main Menu
```text
==================================================
      EMPLOYEE MANAGEMENT SYSTEM (EMS)
==================================================
1. Add Employee Details
2. View All Employees
3. Search Employee by ID
4. Update Employee Details
5. Delete Employee
6. Exit
==================================================
Enter your choice (1-6):
```

### Viewing All Employees (with Sorting & Filtering)
```text
----------------------------------------------------------------------------------------------------------------
| ID         | Name                 | Email                     | Department      | Designation     | Joining Date |
----------------------------------------------------------------------------------------------------------------
| E001       | Charlie Brown        | charlie@company.com       | Sales           | Sales Rep       | 2026-01-01   |
| E002       | Alice Smith          | alice@company.com         | Engineering     | Developer       | 2026-01-02   |
| E003       | Bob Vance            | bob@company.com           | Sales           | Sales Manager   | 2026-01-03   |
----------------------------------------------------------------------------------------------------------------
```

### Searching for an Employee by ID
```text
--- Search Employee by ID ---
Enter Employee ID to search: E002

Employee Found:
  ID:           E002
  Name:         Alice Smith
  Email:        alice@company.com
  Department:   Engineering
  Designation:  Developer
  Joining Date: 2026-01-02
```
