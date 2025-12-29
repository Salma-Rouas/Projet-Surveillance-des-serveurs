import smtplib
from db import get_connection

def send_email_alert(alert_id, message):
    sender = "salma.rouas.23@ump.ac.ma"
    password = "qija zhsk irln lgkz"
    receiver = "zakaria.ghaddari.ensao@ump.ac.ma"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, message)
    server.quit()

    db = get_connection()
    cursor = db.cursor()
    cursor.execute("UPDATE alerts SET sent=TRUE WHERE id=%s", (alert_id,))
    db.commit()
    cursor.close()
    db.close()
