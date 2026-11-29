from room_service import cancel_reservation

print("Test 1: Cancelling an already cancelled reservation")
print(cancel_reservation(3, 1))

print("\nTest 2: Cancelling a nonexistent reservation")
print(cancel_reservation(9999, 1))