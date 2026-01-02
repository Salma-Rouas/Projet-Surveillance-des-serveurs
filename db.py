import mysql.connector  
def get_connection():  
    return mysql.connector.connect(    
        host="localhost",
        port=3307,
        user="root",
        password="ziko2019",  
        database="monitoring"
    )

from db import get_connection
try:
    db = get_connection()
    print("Connexion à MySQL réussie !")
    db.close()
except Exception as e:
    print("Erreur :", e)





