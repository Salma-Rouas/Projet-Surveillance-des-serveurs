from db import get_connection
from datetime import datetime

def create_alert(server_id, message):
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("INSERT INTO alerts (server_id, message, date, sent) VALUES (%s, %s, %s, FALSE)", (server_id, message, datetime.now()))
    db.commit()
    cursor.close()
    db.close()
