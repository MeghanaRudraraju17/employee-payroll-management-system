
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.employee import Employee
from app.attendance.models import Attendance

from app.attendance.schemas import (
    AttendanceCreate,
    AttendanceUpdate,
    AttendanceResponse
)

from app.attendance.services import calculate_working_hours


# Create attendance API router
router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


# 1. Record employee attendance
@router.post("/", response_model=AttendanceResponse)
def create_attendance(
    attendance_data: AttendanceCreate,
    db: Session = Depends(get_db)
):

    # Check whether employee exists
    employee = db.query(Employee).filter(
        Employee.id == attendance_data.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    # Check for duplicate attendance on the same date
    existing_record = db.query(Attendance).filter(
        Attendance.employee_id == attendance_data.employee_id,
        Attendance.attendance_date == attendance_data.attendance_date
    ).first()

    if existing_record:
        raise HTTPException(
            status_code=400,
            detail="Attendance already recorded for this date"
        )

    # Calculate working hours
    try:
        working_hours = calculate_working_hours(
            attendance_data.check_in,
            attendance_data.check_out
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    # Create attendance record
    new_attendance = Attendance(
        employee_id=attendance_data.employee_id,
        attendance_date=attendance_data.attendance_date,
        check_in=attendance_data.check_in,
        check_out=attendance_data.check_out,
        status=attendance_data.status,
        working_hours=working_hours
    )

    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return new_attendance


# 2. Get all attendance records
@router.get("/", response_model=list[AttendanceResponse])
def get_all_attendance(db: Session = Depends(get_db)):

    return db.query(Attendance).all()


# 3. Get attendance by employee ID
@router.get("/employee/{employee_id}", response_model=list[AttendanceResponse])
def get_employee_attendance(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).all()


# 4. Update attendance
@router.put("/{attendance_id}", response_model=AttendanceResponse)
def update_attendance(
    attendance_id: int,
    attendance_data: AttendanceUpdate,
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance record not found"
        )

    # Update only the fields supplied in the request
    update_data = attendance_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(attendance, field, value)

    # Recalculate working hours
    try:
        attendance.working_hours = calculate_working_hours(
            attendance.check_in,
            attendance.check_out
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    db.commit()
    db.refresh(attendance)

    return attendance


# 5. Delete attendance record
@router.delete("/{attendance_id}")
def delete_attendance(
    attendance_id: int,
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance record not found"
        )

    db.delete(attendance)
    db.commit()

    return {
        "message": "Attendance record deleted successfully",
        "attendance_id": attendance_id
    }
