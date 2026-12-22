from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException

from database import get_db
from models import Employee
from schemas import EmployeeCreate, EmployeeResponse

router = APIRouter(prefix="/employees", tags=["Employees"])


# GET - Retrieve all employees
@router.get("/", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    return employees


# POST - Create employee
@router.post("/", response_model=EmployeeResponse, status_code=201)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    new_employee = Employee(
        email=employee.email,
        department=employee.department,
        designation=employee.designation,
        grade=employee.grade,
        joining_date=employee.joining_date,
        office_location=employee.office_location
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee
@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted successfully"}


    

@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    updated_employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    # Find employee by ID
    employee = db.get(Employee, employee_id)

    # Check whether employee exists
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    # Update employee details
    employee.email = updated_employee.email
    employee.department = updated_employee.department
    employee.designation = updated_employee.designation
    employee.grade = updated_employee.grade
    employee.joining_date = updated_employee.joining_date
    employee.office_location = updated_employee.office_location

    # Save changes
    db.commit()
    db.refresh(employee)

    return employee