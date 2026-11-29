from room_service import reserve_room
from datetime import date, timedelta

booking_date = date.today() + timedelta(days=14)

print("Test 1: Valid reservation")
print(reserve_room(1, 1, booking_date, "10:00", 2))

print("\nTest 2: Double booking")
print(reserve_room(2, 1, booking_date, "10:00", 2))

print("\nTest 3: Partial overlap")
print(reserve_room(2, 1, booking_date, "11:00", 2))

print("\nTest 4: Adjacent reservation")
print(reserve_room(2, 1, booking_date, "12:00", 1))