from db import get_connection

class BookingDAO:

    def __init__(self):   # ✅ FIXED
        self.conn = get_connection()

    def book_room(self, room_id, customer_id, check_in, check_out):
        cursor = self.conn.cursor()

        query = """
        INSERT INTO bookings (room_id, customer_id, check_in, check_out)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (room_id, customer_id, check_in, check_out))
        self.conn.commit()

        print("Room booked successfully")

    def view_bookings(self):
        cursor = self.conn.cursor()

        query = "SELECT * FROM bookings"
        cursor.execute(query)

        bookings = cursor.fetchall()

        print("Displaying bookings...")

        if not bookings:
            print("No bookings found.")
        else:
            for booking in bookings:
                print(booking)