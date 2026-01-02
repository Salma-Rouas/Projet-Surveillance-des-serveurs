from get_server import get_servers
from check_server import check_server
from update_status import update_status
from alerts import create_alert

def monitor():
    servers = get_servers()

    for server in servers:
        new_status = check_server(server["ip_address"])

        if new_status != server["status"]:
            update_status(server["id"], new_status)

            if new_status in ["UP", "DOWN"]:
                msg = f"Alerte : {server['name']} est {new_status}"
                create_alert(server["id"], msg)
                print(msg)
monitor()







