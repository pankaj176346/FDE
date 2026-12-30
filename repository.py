from sqlalchemy.orm import Session

from models import Employee


class EmployeeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        skip: int = 0,
        limit: int = 20,
        department: str | None = None,
        sort_order: str = "asc",
        ):
        query = self.db.query(Employee)

        if department:
            query = query.filter(Employee.department == department)

        if sort_order == "desc":
            query = query.order_by(
                Employee.joining_date.desc(),
                Employee.id.desc(),
            )
        else:
            query = query.order_by(
                Employee.joining_date.asc(),
                Employee.id.asc(),
            )

        return query.offset(skip).limit(limit).all()

    def get_by_id(self, employee_id: int):
        return self.db.get(Employee, employee_id)

    def add(self, employee: Employee):
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def update(self, employee: Employee):
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, employee: Employee):
        self.db.delete(employee)
        self.db.commit()