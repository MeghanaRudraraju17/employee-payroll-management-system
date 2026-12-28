
from sqlalchemy import Column, Integer, String, ForeignKey, Date, Time, Float

from app.database.connection import Base


class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    attendance_date = Column(Date, nullable=False)

    check_in = Column(Time, nullable=True)

    check_out = Column(Time, nullable=True)

    status = Column(String, default="Present")

    working_hours = Column(Float, default=0.0)
