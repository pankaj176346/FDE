"""Application service for employee business operations."""

# Employee model and request schema used by service methods.
from models import Employee
from schemas import EmployeeCreate

# Repository abstraction keeps the service independent of database details.
from repository_protocol import EmployeeRepositoryProtocol


class EmployeeService:
    """Coordinate employee operations through a repository."""

    def __init__(self, repository: EmployeeRepositoryProtocol):
        # Store the repository dependency for use by all service methods.
        self.repository = repository
    def get_all(
        self,
        skip: int = 0,
        limit: int = 20,
        department: str | None = None,
        sort_order: str = "asc"
    ):
        return self.repository.get_all(
            skip,
            limit,
            department,
            sort_order
        )
    def get_by_id(self, employee_id: int):
        """Return an employee by ID, or None when none exists."""
        return self.repository.get_by_id(employee_id)

    def create(self, employee: EmployeeCreate):
        """Convert validated input into an employee and add it."""
        new_employee = Employee(**employee.model_dump())
        return self.repository.add(new_employee)

    def update(self, employee_id: int, data: EmployeeCreate):
        """Update an existing employee, or return None when not found."""
        # Load the employee through the repository abstraction.
        employee = self.repository.get_by_id(employee_id)

        # Stop immediately if the employee does not exist.
        if employee is None:
            return None

        # Apply each submitted field to the employee model.
        for field, value in data.model_dump().items():
            setattr(employee, field, value)

        # Persist the updated employee through the repository.
        return self.repository.update(employee)

    def delete(self, employee_id: int):
        """Delete an existing employee and report success."""
        # Load the employee through the repository abstraction.
        employee = self.repository.get_by_id(employee_id)

        # Return False so the API can report a not-found response.
        if employee is None:
            return False

        # Delete the employee and return a successful operation result.
        self.repository.delete(employee)
        return True