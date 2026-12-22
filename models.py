from sqlalchemy import Column, Integer, String, Date
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), nullable=False)
    department = Column(String(100), nullable=False)
    designation = Column(String(100), nullable=False)
    grade = Column(String(20), nullable=False)
    joining_date = Column(Date, nullable=False)
    office_location = Column(String(200), nullable=False)