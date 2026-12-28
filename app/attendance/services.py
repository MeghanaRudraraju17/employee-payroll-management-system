
from datetime import datetime


def calculate_working_hours(check_in, check_out):

    # Check whether both timings are available
    if check_in is None or check_out is None:
        return 0.0

    # Calculate the difference between check-out and check-in
    working_time = datetime.combine(
        datetime.today(),
        check_out
    ) - datetime.combine(
        datetime.today(),
        check_in
    )

    # Convert the difference into hours
    working_hours = working_time.total_seconds() / 3600

    # Prevent negative working hours
    if working_hours < 0:
        raise ValueError("Check-out time cannot be earlier than check-in time")

    return round(working_hours, 2)
