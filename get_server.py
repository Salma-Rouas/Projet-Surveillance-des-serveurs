from db import get_connection

def get_servers():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM servers")
    servers = cursor.fetchall()

    cursor.close()
    db.close()

    return servers

