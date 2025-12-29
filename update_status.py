from db import get_connection
from datetime import datetime

def update_status(server_id, new_status):
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("select status from servers where id=%s", (server_id,))
    old_status = cursor.fetchone()[0]

    if old_status != new_status:
        cursor.execute(" UPDATE servers SET status=%s, last_check=%s WHERE id=%s ", (new_status, datetime.now(), server_id))
        cursor.execute("INSERT INTO logs (server_id, old_status, new_status, date) VALUES (%s, %s, %s, %s)", (server_id, old_status, new_status, datetime.now()))
    db.commit()
    cursor.close()
    db.close()
