
from sqlalchemy import Column, Integer, String, Float
from app.database.connection import Base


# Employee database table
class Employee(Base):

    __tablename__ = "employees"

    # Unique ID for every employee
    id = Column(Integer, primary_key=True, index=True)

    # Employee information
    employee_code = Column(String, unique=True, nullable=False)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    # Job information
    department = Column(String, nullable=False)
    job_title = Column(String, nullable=False)

    # Salary information
    monthly_salary = Column(Float, nullable=False)

    # Employment status
    status = Column(String, default="Active")
