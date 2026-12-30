from models import Employee


class InMemoryEmployeeRepository:
    def __init__(self):
        self.employees = {}
        self.next_id = 1

    def get_all(
        self,
        skip: int = 0,
        limit: int = 20,
        department: str | None = None,
        sort_order: str = "asc",
    ):
        employees = list(self.employees.values())

        if department:
            employees = [
                employee
                for employee in employees
                if employee.department == department
            ]

        employees.sort(
            key=lambda employee: (employee.joining_date, employee.id),
            reverse=(sort_order == "desc"),
        )

        return employees[skip:skip + limit]

    def get_by_id(self, employee_id: int):
        return self.employees.get(employee_id)

    def add(self, employee: Employee):
        employee.id = self.next_id
        self.employees[employee.id] = employee
        self.next_id += 1
        return employee

    def update(self, employee: Employee):
        if employee.id not in self.employees:
            raise ValueError("Employee not found")

        self.employees[employee.id] = employee
        return employee

    def delete(self, employee: Employee):
        self.employees.pop(employee.id, None)