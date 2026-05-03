from booking_dao import BookingDAO
from room_dao import RoomDAO

dao = BookingDAO()
room_dao = RoomDAO()

while True:
    print("\n1. Add Room")
    print("2. View Rooms")
    print("3. Book Room")
    print("4. View Bookings")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        room_id = int(input("Enter Room ID: "))
        room_type = input("Enter Room Type: ")
        price = float(input("Enter Price: "))
        room_dao.add_room(room_id, room_type, price)

    elif choice == 2:
        room_dao.view_rooms()

    elif choice == 3:
        room_id = int(input("Enter Room ID: "))
        customer_id = int(input("Enter Customer ID: "))
        check_in = input("Check-in (YYYY-MM-DD): ")
        check_out = input("Check-out (YYYY-MM-DD): ")

        dao.book_room(room_id, customer_id, check_in, check_out)

    elif choice == 4:
        dao.view_bookings()

    elif choice == 5:
        break

    else:
        print("Invalid choice")