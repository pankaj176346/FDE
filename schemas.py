"""Pydantic schemas for employee API requests and responses."""

# Date type for joining dates and Pydantic model support.
from datetime import date
from pydantic import BaseModel, ConfigDict, EmailStr


# Fields accepted when creating or updating an employee.
class EmployeeCreate(BaseModel):
    email: EmailStr
    department: str
    designation: str
    grade: str
    joining_date: date
    office_location: str


# Employee fields returned by API endpoints, including the database ID.
class EmployeeResponse(EmployeeCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)