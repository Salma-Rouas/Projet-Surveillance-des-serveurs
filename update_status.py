from db import get_connection
from datetime import datetime
from alerts import create_alert

def update_status(server_id, new_status):
    db = get_connection()
    try:
        cursor = db.cursor(buffered=True)
        cursor.execute("select status from servers where id=%s", (server_id,))
        old_status = cursor.fetchone()[0]
        if old_status != new_status:
            cursor.execute(" UPDATE servers SET status=%s, last_check=now() WHERE id=%s ", (new_status, server_id))
            cursor.execute("INSERT INTO logs (server_id, old_status, new_status, date) VALUES (%s, %s, %s, now())", (server_id, old_status, new_status))
        if new_status == "DOWN":
            mssg = f"Le serveur ID {server_id} est DOWN"
            create_alert(server_id, mssg)
            print(mssg)
        db.commit() 
    finally:      
        cursor.close()
        db.close()  