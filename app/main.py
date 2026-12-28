
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

# Database imports
from app.database.connection import engine, Base, get_db

# Employee model and schemas
from app.models.employee import Employee
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)


# Create FastAPI application
app = FastAPI(
    title="Employee Payroll Management System",
    description="Manage employees, attendance, salaries and payroll.",
    version="1.0.0"
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Payroll Management System",
        "status": "Application is running successfully"
    }


# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Add a new employee
@app.post("/employees", response_model=EmployeeResponse)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    # Check duplicate employee code
    existing_employee = db.query(Employee).filter(
        Employee.employee_code == employee.employee_code
    ).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee code already exists"
        )

    # Check duplicate email
    existing_email = db.query(Employee).filter(
        Employee.email == employee.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Create employee object
    new_employee = Employee(**employee.model_dump())

    # Save employee
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# Get all employees
@app.get("/employees", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):

    employees = db.query(Employee).all()

    return employees


# Update employee
@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):

    # Find employee
    existing_employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not existing_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    # Check duplicate employee code
    duplicate_code = db.query(Employee).filter(
        Employee.employee_code == employee.employee_code,
        Employee.id != employee_id
    ).first()

    if duplicate_code:
        raise HTTPException(
            status_code=400,
            detail="Employee code already exists"
        )

    # Check duplicate email
    duplicate_email = db.query(Employee).filter(
        Employee.email == employee.email,
        Employee.id != employee_id
    ).first()

    if duplicate_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Update employee details
    existing_employee.employee_code = employee.employee_code
    existing_employee.full_name = employee.full_name
    existing_employee.email = employee.email
    existing_employee.department = employee.department
    existing_employee.job_title = employee.job_title
    existing_employee.monthly_salary = employee.monthly_salary

    db.commit()
    db.refresh(existing_employee)

    return existing_employee


# Delete employee
@app.delete("/employees/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    # Find employee using ID
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    # Check whether employee exists
    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    # Delete employee from database
    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }

