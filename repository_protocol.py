from typing import Protocol
from models import Employee


# class EmployeeReader(Protocol):
#     def get_all(self) -> list[Employee]: ...

#     def get_by_id(self, employee_id: int) -> Employee | None: ...

class EmployeeReader(Protocol):
    def get_all(
        self,
        skip: int = 0,
        limit: int = 20,
        department: str | None = None,
        sort_order: str = "asc"
    ) -> list[Employee]: ...

    def get_by_id(
        self,
        employee_id: int
    ) -> Employee | None: ...

class EmployeeWriter(Protocol):
    def add(self, employee: Employee) -> Employee: ...

    def update(self, employee: Employee) -> Employee: ...

    def delete(self, employee: Employee) -> None: ...


class EmployeeRepositoryProtocol(
    EmployeeReader,
    EmployeeWriter,
    Protocol
):
    pass