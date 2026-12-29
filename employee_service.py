from sqlalchemy.orm import Session
from models import Employee
from schemas import EmployeeCreate


class EmployeeService:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Employee).order_by(Employee.id).all()

    def get_by_id(self, employee_id: int):
        return self.db.get(Employee, employee_id)

    def create(self, employee: EmployeeCreate):
        new_employee = Employee(
            **employee.model_dump()
        )

        self.db.add(new_employee)
        self.db.commit()
        self.db.refresh(new_employee)

        return new_employee

    def update(self, employee_id: int, data: EmployeeCreate):
        employee = self.get_by_id(employee_id)

        if employee is None:
            return None

        for field, value in data.model_dump().items():
            setattr(employee, field, value)

        self.db.commit()
        self.db.refresh(employee)

        return employee

    def delete(self, employee_id: int):
        employee = self.get_by_id(employee_id)

        if employee is None:
            return False

        self.db.delete(employee)
        self.db.commit()

        return True