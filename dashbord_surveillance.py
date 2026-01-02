import streamlit as st
import pandas as pd
from db import get_connection
from datetime import datetime
from check_server import check_server
from update_status import update_status 
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Monitor Serveur Pro", layout="wide")
st_autorefresh(interval=25 * 1000, key="datarefresh")
st.title("🌐 Surveillance Temps Réel Synchrone")
st.write(f"Dernière vérification : {datetime.now().strftime('%H:%M:%S')}")


def get_live_data():
    db = get_connection()
    try:
        query_servers = "SELECT name, ip_address, status FROM servers"
        df_servers = pd.read_sql(query_servers, db)
        query_alerts = "SELECT server_id, message, date, sent FROM alerts ORDER BY date DESC LIMIT 5"
        df_alerts = pd.read_sql(query_alerts, db)
        return df_servers, df_alerts
    finally:
        db.close()
df_s, df_a = get_live_data()



def check_all_and_update():
    db = get_connection()
    try:
        query = "SELECT name, ip_address, status FROM servers"
        df_servers = pd.read_sql(query, db)
        return df_servers
    except Exception as e:
        st.error(f"Erreur de lecture BDD : {e}")
        return pd.DataFrame()
    finally:
        db.close()
            
status_map = check_all_and_update()
cols = st.columns(len(df_s))

for i, row in df_s.iterrows():
    with cols[i]:
        color = "#28a745" if row['status'] == "UP" else "#dc3545"
        st.markdown(f"""
            <div style="background-color: {color}; ...">
                <h3>{row['name']}</h3>
                <h2>{row['status']}</h2>
            </div>
        """, unsafe_allow_html=True)

st.subheader("📜 Historique des Alertes")
db = get_connection()
query = "SELECT * FROM alerts ORDER BY date DESC LIMIT 10"
df_alerts = pd.read_sql(query, db)
db.close()

if not df_alerts.empty:
    st.table(df_alerts)
else:
    st.info("Aucune alerte enregistrée pour le moment.")