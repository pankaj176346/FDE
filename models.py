"""SQLAlchemy database models for the employee service."""

# SQLAlchemy column types and the shared declarative base.
from sqlalchemy import Column, Integer, String, Date
from database import Base


# Map employee records to the "employees" database table.
class Employee(Base):
    __tablename__ = "employees"

    # Primary key used to identify and index employee records.
    id = Column(Integer, primary_key=True, index=True)
    # Employee contact and organizational details.
    email = Column(String(255), nullable=False)
    department = Column(String(100), nullable=False)
    designation = Column(String(100), nullable=False)
    grade = Column(String(20), nullable=False)
    joining_date = Column(Date, nullable=False)
    office_location = Column(String(200), nullable=False)