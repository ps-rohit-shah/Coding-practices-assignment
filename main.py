import sys
from employee_service import EmployeeService

def print_menu():
    """
    Prints the EMS main menu.
    """
    print("\n" + "="*50)
    print("      EMPLOYEE MANAGEMENT SYSTEM (EMS)")
    print("="*50)
    print("1. Add Employee Details")
    print("2. View All Employees")
    print("3. Search Employee by ID")
    print("4. Update Employee Details")
    print("5. Delete Employee")
    print("6. Exit")
    print("="*50)

def prompt_non_empty(prompt_text: str) -> str:
    """
    Prompts the user until a non-empty string is entered.
    """
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("This field is required. Please enter a value.")

def main():
    service = EmployeeService()
    
    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            print("\n--- Add Employee Details ---")
            emp_id = prompt_non_empty("Enter Employee ID: ")
            name = prompt_non_empty("Enter Employee Name: ")
            email = prompt_non_empty("Enter Email: ")
            department = input("Enter Department: ").strip()
            designation = input("Enter Designation: ").strip()
            joining_date = prompt_non_empty("Enter Joining Date (YYYY-MM-DD): ")
            
            try:
                emp = service.add_employee(emp_id, name, email, department, designation, joining_date)
                print(f"\nSuccess: Employee '{emp.name}' added successfully with ID '{emp.employee_id}'.")
            except ValueError as e:
                print(f"\nError: {e}")
                
        elif choice == '2':
            print("\n--- View All Employees ---")
            employees = service.get_all_employees()
            if not employees:
                print("No employee records found.")
                continue
                
            # Bonus filtering & sorting choices
            sort_choice = input("Do you want to sort by Name? (y/n): ").strip().lower()
            sort_by_name = (sort_choice == 'y')
            
            filter_choice = input("Do you want to filter by Department? (y/n): ").strip().lower()
            dept_filter = None
            if filter_choice == 'y':
                dept_filter = input("Enter Department Name to filter by: ").strip()
                
            filtered_employees = service.get_all_employees(sort_by_name=sort_by_name, department_filter=dept_filter)
            
            if not filtered_employees:
                print("No employees match the specified filters.")
                continue
                
            # Render a beautiful and aligned text table
            print("\n" + "-"*112)
            print(f"| {'ID':<10} | {'Name':<20} | {'Email':<25} | {'Department':<15} | {'Designation':<15} | {'Joining Date':<12} |")
            print("-"*112)
            for emp in filtered_employees:
                print(f"| {emp.employee_id:<10} | {emp.name:<20} | {emp.email:<25} | {emp.department:<15} | {emp.designation:<15} | {emp.joining_date:<12} |")
            print("-"*112)
            
        elif choice == '3':
            print("\n--- Search Employee by ID ---")
            emp_id = prompt_non_empty("Enter Employee ID to search: ")
            emp = service.get_employee_by_id(emp_id)
            if emp:
                print("\nEmployee Found:")
                print(f"  ID:           {emp.employee_id}")
                print(f"  Name:         {emp.name}")
                print(f"  Email:        {emp.email}")
                print(f"  Department:   {emp.department}")
                print(f"  Designation:  {emp.designation}")
                print(f"  Joining Date: {emp.joining_date}")
            else:
                print(f"\nError: Employee with ID '{emp_id}' not found.")
                
        elif choice == '4':
            print("\n--- Update Employee Details ---")
            emp_id = prompt_non_empty("Enter Employee ID to update: ")
            emp = service.get_employee_by_id(emp_id)
            if not emp:
                print(f"\nError: Employee with ID '{emp_id}' not found.")
                continue
                
            print(f"\nCurrent details for ID '{emp_id}':")
            print(f"  Name: {emp.name} | Email: {emp.email} | Dept: {emp.department} | Desg: {emp.designation} | Joining: {emp.joining_date}")
            print("\nEnter new details (leave blank and press Enter to keep current values):")
            
            name = input(f"  New Name [{emp.name}]: ").strip() or emp.name
            email = input(f"  New Email [{emp.email}]: ").strip() or emp.email
            
            department = input(f"  New Department [{emp.department}]: ").strip()
            # Handle default value fallback if input is blank
            if department == "" and emp.department != "":
                department = emp.department
                
            designation = input(f"  New Designation [{emp.designation}]: ").strip()
            if designation == "" and emp.designation != "":
                designation = emp.designation
                
            joining_date = input(f"  New Joining Date [{emp.joining_date}]: ").strip() or emp.joining_date
            
            try:
                updated_emp = service.update_employee(emp_id, name, email, department, designation, joining_date)
                if updated_emp:
                    print(f"\nSuccess: Employee details for ID '{emp_id}' have been updated successfully.")
                else:
                    print(f"\nError: Could not update details.")
            except ValueError as e:
                print(f"\nError: {e}")
                
        elif choice == '5':
            print("\n--- Delete Employee ---")
            emp_id = prompt_non_empty("Enter Employee ID to delete: ")
            confirm = input(f"Are you sure you want to permanently delete employee '{emp_id}'? (y/n): ").strip().lower()
            if confirm == 'y':
                if service.delete_employee(emp_id):
                    print(f"\nSuccess: Employee with ID '{emp_id}' has been deleted.")
                else:
                    print(f"\nError: Employee with ID '{emp_id}' not found.")
            else:
                print("\nDeletion cancelled.")
                
        elif choice == '6':
            print("\nExiting Employee Management System. Goodbye!")
            sys.exit(0)
            
        else:
            print("\nInvalid choice. Please choose a option between 1 and 6.")

if __name__ == "__main__":
    main()
