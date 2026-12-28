
from pydantic import BaseModel, EmailStr, Field


# Schema for creating a new employee
class EmployeeCreate(BaseModel):

    employee_code: str
    full_name: str
    email: EmailStr
    department: str
    job_title: str
    monthly_salary: float = Field(gt=0)


# Schema for updating an employee
class EmployeeUpdate(BaseModel):

    employee_code: str
    full_name: str
    email: EmailStr
    department: str
    job_title: str
    monthly_salary: float = Field(gt=0)


# Schema for returning employee details
class EmployeeResponse(BaseModel):

    id: int
    employee_code: str
    full_name: str
    email: EmailStr
    department: str
    job_title: str
    monthly_salary: float
    status: str

    model_config = {"from_attributes": True}

