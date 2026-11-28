from room_service import get_user_reservations

print("User 1 - Confirmed reservations")
for reservation in get_user_reservations(1, "confirmed"):
    print(reservation)

print("\nUser 2 - Confirmed reservations")
for reservation in get_user_reservations(2, "confirmed"):
    print(reservation)

print("\nUser 1 - Cancelled reservations")
for reservation in get_user_reservations(1, "cancelled"):
    print(reservation)

print("\nUser 2 - Cancelled reservations")
for reservation in get_user_reservations(2, "cancelled"):
    print(reservation)