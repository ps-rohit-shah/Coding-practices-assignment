class Employee:
    """
    Represents an individual employee's details.
    """
    def __init__(self, employee_id: str, name: str, email: str, department: str, designation: str, joining_date: str):
        self.employee_id = employee_id.strip()
        self.name = name.strip()
        self.email = email.strip()
        self.department = department.strip()
        self.designation = designation.strip()
        self.joining_date = joining_date.strip()

    def to_dict(self) -> dict:
        """
        Serializes the employee object to a dictionary.
        """
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "designation": self.designation,
            "joining_date": self.joining_date
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        """
        Deserializes a dictionary into an Employee object.
        """
        return cls(
            employee_id=data.get("employee_id", ""),
            name=data.get("name", ""),
            email=data.get("email", ""),
            department=data.get("department", ""),
            designation=data.get("designation", ""),
            joining_date=data.get("joining_date", "")
        )
