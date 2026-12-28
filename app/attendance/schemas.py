
from pydantic import BaseModel
from datetime import date, time
from typing import Optional


# Schema for recording employee attendance
class AttendanceCreate(BaseModel):

    employee_id: int
    attendance_date: date
    check_in: Optional[time] = None
    check_out: Optional[time] = None
    status: str = "Present"


# Schema for updating attendance
class AttendanceUpdate(BaseModel):

    check_in: Optional[time] = None
    check_out: Optional[time] = None
    status: Optional[str] = None


# Schema for displaying attendance details
class AttendanceResponse(BaseModel):

    id: int
    employee_id: int
    attendance_date: date
    check_in: Optional[time]
    check_out: Optional[time]
    status: str
    working_hours: float

    model_config = {"from_attributes": True}
