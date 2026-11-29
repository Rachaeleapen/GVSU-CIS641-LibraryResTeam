from room_service import get_available_start_times
from datetime import date

tests = [
    (1, date(2026, 12, 12)),
    (2, date(2026, 12, 12)),
    (1, date(2026, 12, 13)),
    (1, date(2026, 11, 20))
]

for room_id, booking_date in tests:
    print(f"\nRoom {room_id} - {booking_date}")

    available = get_available_start_times(room_id, booking_date, 1)

    for start in available:
        print(start.strftime("%I:%M %p"))

    print(f"Total available: {len(available)}")