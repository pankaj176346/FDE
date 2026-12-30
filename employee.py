"""FastAPI routes for employee operations."""

# FastAPI imports for routing, dependency injection, and HTTP errors.
from fastapi import APIRouter, Depends, HTTPException

# SQLAlchemy session type used by the database dependency.
from sqlalchemy.orm import Session

# Database session provider.
from database import get_db

# Request and response schemas for employee API payloads.
from schemas import EmployeeCreate, EmployeeResponse

# Employee service and repository used by the routes.
from service import EmployeeService
from repository import EmployeeRepository
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Literal
# Create the employee router with a shared URL prefix and API tag.
router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


def get_employee_service(
    db: Session = Depends(get_db)
):
    """Build an employee service with a SQLAlchemy-backed repository."""
    repository = EmployeeRepository(db)
    return EmployeeService(repository)


# @router.get("/", response_model=list[EmployeeResponse])
# def get_employees(
#     service: EmployeeService = Depends(get_employee_service)
# ):
#     """Return all employees."""
#     return service.get_all()

@router.get("/", response_model=list[EmployeeResponse])
def get_employees(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    department: str | None = None,
    sort_order: Literal["asc", "desc"] = "asc",
    service: EmployeeService = Depends(get_employee_service)
):
    return service.get_all(skip, limit, department, sort_order)


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    service: EmployeeService = Depends(get_employee_service)
):
    """Return an employee by ID."""
    employee = service.get_by_id(employee_id)

    # Convert a missing employee into an HTTP 404 response.
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


@router.post("/", response_model=EmployeeResponse, status_code=201)
def create_employee(
    employee: EmployeeCreate,
    service: EmployeeService = Depends(get_employee_service)
):
    """Create a new employee and return it with a 201 response."""
    return service.create(employee)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeCreate,
    service: EmployeeService = Depends(get_employee_service)
):
    """Update an existing employee, or return 404 if it is missing."""
    updated = service.update(employee_id, employee)

    # Convert a missing employee into an HTTP 404 response.
    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return updated


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    service: EmployeeService = Depends(get_employee_service)
):
    """Delete an employee and return a confirmation message."""
    deleted = service.delete(employee_id)

    # Convert a missing employee into an HTTP 404 response.
    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {"message": "Employee deleted successfully"}


# """API routes for managing employee records."""

# # FastAPI imports for routing, dependency injection, and HTTP errors.
# from fastapi import APIRouter, Depends, HTTPException
# # SQLAlchemy session type used by the database operations.
# from sqlalchemy.orm import Session

# # Application database dependency and employee data types.
# from database import get_db
# from models import Employee
# from schemas import EmployeeCreate, EmployeeResponse

# # Create the employee router and apply a common URL prefix and API tag.
# router = APIRouter(prefix="/employees", tags=["Employees"])


# # Retrieve every employee from the database.
# @router.get("/", response_model=list[EmployeeResponse])
# def get_employees(db: Session = Depends(get_db)):
#     employees = db.query(Employee).all()
#     return employees


# # Create and persist a new employee.
# @router.post("/", response_model=EmployeeResponse, status_code=201)
# def create_employee(
#     employee: EmployeeCreate,
#     db: Session = Depends(get_db)
# ):
#     # Map validated request fields to a new database model instance.
#     new_employee = Employee(
#         email=employee.email,
#         department=employee.department,
#         designation=employee.designation,
#         grade=employee.grade,
#         joining_date=employee.joining_date,
#         office_location=employee.office_location
#     )

#     # Add the employee, save the transaction, and reload generated fields.
#     db.add(new_employee)
#     db.commit()
#     db.refresh(new_employee)

#     return new_employee


# # Delete an employee identified by employee_id.
# @router.delete("/{employee_id}")
# def delete_employee(
#     employee_id: int,
#     db: Session = Depends(get_db)
# ):
#     # Look up the employee by its primary key.
#     employee = db.get(Employee, employee_id)

#     # Return a not-found response when the employee does not exist.
#     if employee is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Employee not found"
#         )

#     # Remove the employee and commit the deletion.
#     db.delete(employee)
#     db.commit()

#     return {"message": "Employee deleted successfully"}


# # Replace the stored employee fields with the submitted values.
# @router.put("/{employee_id}", response_model=EmployeeResponse)
# def update_employee(
#     employee_id: int,
#     updated_employee: EmployeeCreate,
#     db: Session = Depends(get_db)
# ):
#     # Find employee by ID
#     employee = db.get(Employee, employee_id)

#     # Check whether employee exists
#     if employee is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Employee not found"
#         )

#     # Update employee details
#     employee.email = updated_employee.email
#     employee.department = updated_employee.department
#     employee.designation = updated_employee.designation
#     employee.grade = updated_employee.grade
#     employee.joining_date = updated_employee.joining_date
#     employee.office_location = updated_employee.office_location

#     # Save changes
#     db.commit()
#     db.refresh(employee)

#     return employee