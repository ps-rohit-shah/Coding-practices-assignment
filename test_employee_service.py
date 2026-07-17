import unittest
import os
from employee_service import EmployeeService
from employee import Employee

class TestEmployeeService(unittest.TestCase):
    def setUp(self):
        # Initialize service with a temporary file for tests
        self.test_storage = "test_employees.json"
        # Ensure any old test file is cleaned up first
        if os.path.exists(self.test_storage):
            os.remove(self.test_storage)
        self.service = EmployeeService(storage_file=self.test_storage)

    def tearDown(self):
        # Cleanup the test file after each test
        if os.path.exists(self.test_storage):
            try:
                os.remove(self.test_storage)
            except PermissionError:
                pass

    def test_add_employee_success(self):
        emp = self.service.add_employee(
            employee_id="E101",
            name="Alice Smith",
            email="alice@company.com",
            department="HR",
            designation="Manager",
            joining_date="2026-05-10"
        )
        self.assertEqual(emp.employee_id, "E101")
        self.assertEqual(emp.name, "Alice Smith")
        self.assertEqual(emp.email, "alice@company.com")
        self.assertEqual(len(self.service.get_all_employees()), 1)

    def test_add_employee_validation_errors(self):
        # Empty employee ID
        with self.assertRaises(ValueError) as context:
            self.service.add_employee("", "Bob", "bob@co.com", "IT", "Dev", "2026-01-01")
        self.assertIn("Employee ID cannot be empty", str(context.exception))

        # Empty name
        with self.assertRaises(ValueError) as context:
            self.service.add_employee("E102", "   ", "bob@co.com", "IT", "Dev", "2026-01-01")
        self.assertIn("Employee Name cannot be empty", str(context.exception))

        # Invalid email format
        with self.assertRaises(ValueError) as context:
            self.service.add_employee("E102", "Bob", "bob-at-co.com", "IT", "Dev", "2026-01-01")
        self.assertIn("Email format is invalid", str(context.exception))

        # Invalid joining date format
        with self.assertRaises(ValueError) as context:
            self.service.add_employee("E102", "Bob", "bob@co.com", "IT", "Dev", "2026/01/01")
        self.assertIn("Joining Date is invalid", str(context.exception))

    def test_add_employee_duplicate_id_prevention(self):
        self.service.add_employee("E101", "Alice", "alice@company.com", "HR", "Manager", "2026-05-10")
        with self.assertRaises(ValueError) as context:
            self.service.add_employee("E101", "Bob", "bob@company.com", "IT", "Developer", "2026-06-01")
        self.assertIn("already exists", str(context.exception))

    def test_get_employee_by_id(self):
        self.service.add_employee("E101", "Alice", "alice@company.com", "HR", "Manager", "2026-05-10")
        emp = self.service.get_employee_by_id("e101")  # test case insensitivity
        self.assertIsNotNone(emp)
        self.assertEqual(emp.name, "Alice")

        self.assertIsNone(self.service.get_employee_by_id("E999"))

    def test_update_employee_success(self):
        self.service.add_employee("E101", "Alice", "alice@company.com", "HR", "Manager", "2026-05-10")
        updated = self.service.update_employee("E101", "Alice Rogers", "alice.r@company.com", "Engineering", "Lead", "2026-05-10")
        self.assertIsNotNone(updated)
        self.assertEqual(updated.name, "Alice Rogers")
        self.assertEqual(updated.email, "alice.r@company.com")
        self.assertEqual(updated.department, "Engineering")

    def test_update_employee_not_found(self):
        updated = self.service.update_employee("E999", "Name", "email@co.com", "Dept", "Desg", "2026-01-01")
        self.assertIsNone(updated)

    def test_delete_employee(self):
        self.service.add_employee("E101", "Alice", "alice@company.com", "HR", "Manager", "2026-05-10")
        self.assertTrue(self.service.delete_employee("E101"))
        self.assertEqual(len(self.service.get_all_employees()), 0)
        
        # Double delete or not found
        self.assertFalse(self.service.delete_employee("E101"))

    def test_sorting_and_filtering(self):
        self.service.add_employee("E001", "Charlie", "charlie@company.com", "Sales", "Rep", "2026-01-01")
        self.service.add_employee("E002", "Alice", "alice@company.com", "Engineering", "Developer", "2026-01-02")
        self.service.add_employee("E003", "Bob", "bob@company.com", "Sales", "Manager", "2026-01-03")

        # Test filtering by Department
        sales_employees = self.service.get_all_employees(department_filter="Sales")
        self.assertEqual(len(sales_employees), 2)
        self.assertTrue(any(e.name == "Charlie" for e in sales_employees))
        self.assertTrue(any(e.name == "Bob" for e in sales_employees))

        # Test sorting by Name
        sorted_employees = self.service.get_all_employees(sort_by_name=True)
        self.assertEqual(sorted_employees[0].name, "Alice")
        self.assertEqual(sorted_employees[1].name, "Bob")
        self.assertEqual(sorted_employees[2].name, "Charlie")

if __name__ == '__main__':
    unittest.main()
