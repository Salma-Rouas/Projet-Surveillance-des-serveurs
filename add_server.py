from db import get_connection  
def add_server(name, ip_address):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("select id from servers where ip_address = %s", (ip_address,))
    if cursor.fetchone():
        print(f"Le serveur avec l'IP {ip_address} existe déjà.")
    else:
        cursor.execute("INSERT INTO servers (name, ip_address, status, last_check) VALUES (%s, %s, 'UP', NOW())", (name, ip_address))
        db.commit()
        print(f"Le serveur : {name} ajouté avec succès.")
    cursor.close()
    db.close()

    add_server("Ubuntu-Serveur-1", "192.168.31.128")
    add_server("Ubuntu-Serveur-2", "192.168.31.129")
    
    