import os

def check_server(ip_address):
    response = os.system(f"ping -n 1 {ip_address} > nul")
    if response == 0:
        return "UP"
    else:
        return "DOWN"
    

   

    
