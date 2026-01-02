import os
import time
from get_server import get_servers  
from update_status import update_status

def check_server(ip_address):
    response = os.system(f"ping -n 1 {ip_address} > nul")
    return "UP" if response == 0 else "DOWN"

def monitor_and_update():
    print(f"Vérification automatique ({time.strftime('%H:%M:%S')}) ")
    try:
        serveurs = get_servers() 
        for s in serveurs:
            try:
                new_status = check_server(s['ip_address'])
                try:
                    update_status(s['id'], new_status)
                except Exception as e:
                    print(f"Erreur lors de la mise à jour du statut de {s['name']}: {e}")
                print(f"{s['name']} [{s['ip_address']}] : {new_status}")
            except Exception as e:
                print(f"Erreur lors de la mise à jour de {s['name']}: {e}")
    except Exception as e:
        print(f"Erreur lors de la récupération des serveurs: {e}")
if __name__ == "__main__":
    while True:
        monitor_and_update()
        time.sleep(20) 