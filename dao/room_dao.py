from db import get_connection

class RoomDAO:
    
    def add_room(self, room_id, room_type, price):
        conn = get_connection()
        cursor = conn.cursor()

        query = "INSERT INTO rooms (room_id, room_type, price) VALUES (%s, %s, %s)"
        cursor.execute(query, (room_id, room_type, price))
        conn.commit()

        conn.close()
        print(" Room added successfully")