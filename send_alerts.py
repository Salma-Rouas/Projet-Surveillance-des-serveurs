import smtplib
import time
from email.message import EmailMessage
from db import get_connection

def send_alert_email(subject, message):
    msg = EmailMessage()
    msg.set_content(message)
    msg['Subject'] = subject
    msg['From'] = "salma.rouas.23@ump.ac.ma"
    msg['To'] = "zakaria.ghaddari.ensao@ump.ac.ma"
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login("salma.rouas.23@ump.ac.ma", "qija zhsk irln lgkz")
            smtp.send_message(msg)
        print(f"[{time.strftime('%H:%M:%S')}] Email envoyé : {subject}")
    except Exception as e:
        print(f"Erreur envoi email : {e}")

def monitor_for_emails():
    while True:
        db = None
        try:
            db = get_connection()
            cursor = db.cursor(dictionary=True)
            cursor.execute("SELECT * FROM alerts WHERE sent = FALSE")
            pending_alerts = cursor.fetchall()

            for alert in pending_alerts:
                send_alert_email(f"Alerte Serveur {alert['server_id']}", alert['message'])
                cursor.execute("UPDATE alerts SET sent = TRUE WHERE id = %s", (alert['id'],))
            db.commit()
        except Exception as e:
            print(f"Erreur boucle email : {e}")
            if db: db.rollback()
        finally:
            if db: db.close() 
        time.sleep(30)

if __name__ == "__main__":
    print("Démarrage du service d'alerte email...")
    monitor_for_emails()
