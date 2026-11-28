
from room_service import get_available_start_times
import datetime

room_id = 1
booking_date = datetime.date(2026, 12, 1)

for duration in [1, 2, 3]:
    available = get_available_start_times(
        room_id,
        booking_date,
        duration
    )

    print(f"\nDuration: {duration} hour(s)")
    print("Available start times:")

    for start in available:
        print(start.strftime("%I:%M %p"))
