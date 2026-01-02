import time
from db import get_connection

def add_one_server(name, ip_address):
    try:
        conn = get_connection() 
        cursor = conn.cursor(buffered=True)
        cursor.execute("SELECT id FROM servers WHERE ip_address=%s", (ip_address,))
        result = cursor.fetchone()
        if result:
            print(f"Le serveur avec l'adresse IP '{ip_address}' existe déjà.")
        else:
            insrt = "INSERT INTO servers (name, ip_address, status, last_check) VALUES (%s, %s, 'UP', now())"
            cursor.execute(insrt, (name, ip_address))
            conn.commit()
            print(f"Le serveur '{name}' a été ajouté.")
        
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Erreur : {e}")

if __name__ == "__main__":
    add_one_server("Srv_01", "141.253.111.129")
    add_one_server("serv_02", "158.178.215.21")
    add_one_server("serv_03", "89.168.55.255")
    add_one_server("serv_04", "141.253.125.196")
    