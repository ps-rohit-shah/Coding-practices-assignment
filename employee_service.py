import json
import os
import re
from datetime import datetime
from typing import List, Optional
from employee import Employee

class EmployeeService:
    """
    Handles business logic and persistence for employee operations.
    """
    def __init__(self, storage_file: str = "employees.json"):
        self.storage_file = storage_file
        self.employees = self._load_employees()

    def _load_employees(self) -> List[Employee]:
        """
        Loads employees from the JSON file. Returns an empty list if file doesn't exist or is invalid.
        """
        if not os.path.exists(self.storage_file):
            return []
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    return []
                return [Employee.from_dict(emp) for emp in data if isinstance(emp, dict)]
        except (json.JSONDecodeError, KeyError, PermissionError):
            # Gracefully handle loading errors and start fresh
            return []

    def _save_employees(self) -> None:
        """
        Saves the current employee list to the JSON file.
        """
        try:
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump([emp.to_dict() for emp in self.employees], f, indent=4)
        except PermissionError as e:
            raise IOError(f"Failed to save employee data: Insufficient write permissions. Details: {e}")

    def validate_employee_details(self, employee_id: str, name: str, email: str, joining_date: str, is_new: bool = True) -> None:
        """
        Validates basic employee constraints and throws a ValueError on validation failures.
        """
        # 1. Employee ID validation
        if not employee_id or not employee_id.strip():
            raise ValueError("Employee ID cannot be empty.")
        
        # Prevent duplicate employee IDs
        if is_new and self.get_employee_by_id(employee_id) is not None:
            raise ValueError(f"Employee with ID '{employee_id.strip()}' already exists.")

        # 2. Name validation
        if not name or not name.strip():
            raise ValueError("Employee Name cannot be empty.")

        # 3. Email validation
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not email or not re.match(email_regex, email.strip()):
            raise ValueError("Email format is invalid. Please enter a valid email address (e.g., alex@company.com).")

        # 4. Joining Date validation (YYYY-MM-DD)
        try:
            datetime.strptime(joining_date.strip(), "%Y-%m-%d")
        except ValueError:
            raise ValueError("Joining Date is invalid. It must be in the format YYYY-MM-DD.")

    def add_employee(self, employee_id: str, name: str, email: str, department: str, designation: str, joining_date: str) -> Employee:
        """
        Validates details and adds a new employee, then saves.
        """
        self.validate_employee_details(employee_id, name, email, joining_date, is_new=True)
        
        new_emp = Employee(employee_id, name, email, department, designation, joining_date)
        self.employees.append(new_emp)
        self._save_employees()
        return new_emp

    def get_all_employees(self, sort_by_name: bool = False, department_filter: Optional[str] = None) -> List[Employee]:
        """
        Returns a list of all employees, optionally sorted by name and/or filtered by department.
        """
        filtered_list = self.employees
        
        if department_filter:
            dept_lower = department_filter.strip().lower()
            filtered_list = [emp for emp in filtered_list if emp.department.lower() == dept_lower]
        
        if sort_by_name:
            filtered_list = sorted(filtered_list, key=lambda emp: emp.name.lower())
            
        return filtered_list

    def get_employee_by_id(self, employee_id: str) -> Optional[Employee]:
        """
        Finds an employee by their ID (case-insensitive).
        """
        search_id = employee_id.strip().lower()
        for emp in self.employees:
            if emp.employee_id.lower() == search_id:
                return emp
        return None

    def update_employee(self, employee_id: str, name: str, email: str, department: str, designation: str, joining_date: str) -> Optional[Employee]:
        """
        Updates details for an existing employee.
        """
        emp = self.get_employee_by_id(employee_id)
        if not emp:
            return None
        
        # Validate update details (is_new=False because the ID belongs to this existing record)
        self.validate_employee_details(employee_id, name, email, joining_date, is_new=False)
        
        emp.name = name.strip()
        emp.email = email.strip()
        emp.department = department.strip()
        emp.designation = designation.strip()
        emp.joining_date = joining_date.strip()
        
        self._save_employees()
        return emp

    def delete_employee(self, employee_id: str) -> bool:
        """
        Deletes an employee by their ID. Returns True if deleted, False if not found.
        """
        emp = self.get_employee_by_id(employee_id)
        if not emp:
            return False
        
        self.employees.remove(emp)
        self._save_employees()
        return True
