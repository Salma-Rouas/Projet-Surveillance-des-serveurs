from db import get_connection
from datetime import datetime
import smtplib
from email.message import EmailMessage

def send_alert_email(subject, message_content):
    msg = EmailMessage()
    msg.set_content(message_content)
    msg['Subject'] = subject
    msg['From'] = "salma.rouas.23@ump.ac.ma"
    msg['To'] = "zakaria.ghaddari.ensao@ump.ac.ma"

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login("salma.rouas.23@ump.ac.ma", "qija zhsk irln lgkz")
            smtp.send_message(msg)
        print("Email envoyé avec succès !")
    except Exception as e:
        print(f"Erreur envoi email : {e}")


def create_alert(server_id, mssg):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute("INSERT INTO alerts (server_id, message, date, sent) VALUES (%s, %s, NOW(), FALSE)", (server_id, mssg ))
        db.commit()
        print(f"Alerte enregistrée en base pour le serveur {server_id}")

        subject = f"ALERTE : Serveur {server_id} DOWN"
        send_alert_email(subject, mssg)
        cursor.execute("UPDATE alerts SET sent = 1 WHERE id = %s", (cursor.lastrowid,))
        db.commit()
        print(f"État 'sent' mis à jour à 1 pour l'alerte {cursor.lastrowid}")
    except Exception as e:
        db.rollback() 
        print(f"Erreur insertion alerte : {e}")
    finally:
        cursor.close()
        db.close()