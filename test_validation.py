
from room_service import reserve_room
from datetime import date, timedelta

future_date = date.today() + timedelta(days=7)
past_date = date.today() - timedelta(days=1)

print("Test 1: Past date")
print(reserve_room(1, 1, past_date, "10:00", 1))

print("\nTest 2: Invalid duration")
print(reserve_room(1, 1, future_date, "10:00", 4))

print("\nTest 3: Before opening")
print(reserve_room(1, 1, future_date, "08:00", 1))

print("\nTest 4: After closing")
print(reserve_room(1, 1, future_date, "16:00", 3))

print("\nTest 5: Invalid start time")
print(reserve_room(1, 1, future_date, "10:30", 1))

print("\nTest 6: Invalid room")
print(reserve_room(1, 9999, future_date, "10:00", 1))

print("\nTest 7: Invalid user")
print(reserve_room(9999, 1, future_date, "10:00", 1))

print("\nTest 8: Invalid date format")
print(reserve_room(1, 1, "invalid-date", "10:00", 1))

print("\nTest 9: Invalid time format")
print(reserve_room(1, 1, future_date, "25:00", 1))

print("\nTest 10: Crossing midnight")
print(reserve_room(1, 1, future_date, "23:00", 3))
