from room_service import reserve_room
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

booking_date = date.today() + timedelta(days=21)
barrier = Barrier(2)

def book_room(user_id):
    barrier.wait()
    result = reserve_room(user_id, 1, booking_date, "10:00", 2)
    return f"User {user_id}: {result}"

with ThreadPoolExecutor(max_workers=2) as executor:
    results = executor.map(book_room, [1, 2])

    for result in results:
        print(result)