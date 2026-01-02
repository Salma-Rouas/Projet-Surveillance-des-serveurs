from db import get_connection

def get_servers():
    db = get_connection()
    cursor = db.cursor(dictionary=True, buffered=True)
    cursor.execute("SELECT * FROM servers")
    servers = cursor.fetchall()
    cursor.close()
    db.close()
    return servers
if __name__ == "__main__":
    liste_serveurs = get_servers()
    print("\n--- Liste des serveurs en base ---")
    for s in liste_serveurs:
        print(f"ID: {s['id']} | Nom: {s['name']} | IP: {s['ip_address']} | Statut: {s['status']}")