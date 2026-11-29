from room_service import cancel_reservation

print("Test 1: User 2 cancelling User 1's reservation")
print(cancel_reservation(4, 2))

print("\nTest 2: User 1 cancelling User 2's reservation")
print(cancel_reservation(5, 1))