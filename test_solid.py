from service import EmployeeService
from in_memory_repository import InMemoryEmployeeRepository
from schemas import EmployeeCreate


def test_update_employee():
    repository = InMemoryEmployeeRepository()
    service = EmployeeService(repository)

    employee = EmployeeCreate(
        email="test@example.com",
        department="IT",
        designation="Developer",
        grade="M3",
        joining_date="2020-01-15",
        office_location="Bengaluru"
    )

    created = service.create(employee)

    updated_data = employee.model_copy(
        update={"designation": "Senior Developer"}
    )

    updated = service.update(created.id, updated_data)

    assert updated is not None
    assert updated.designation == "Senior Developer"