<div align="center">

# Server Monitoring System

**Availability monitoring with email alerts and a real-time dashboard**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=flat-square)

[Overview](#overview) • [Architecture](#architecture) • [Database](#database-model) • [Getting Started](#getting-started) • [Roadmap](#roadmap)

</div>

---

## Overview

This project monitors the availability of servers hosted on **Oracle Cloud**. A Python service pings each server at regular intervals, records status changes in MySQL, sends email alerts when a server is down and displays the current state on a Streamlit dashboard.

## Features

- **Automated checks:** every server is pinged in a loop, with a 20-second pause between cycles
- **Status history:** each `UP` / `DOWN` transition is logged
- **Email alerts:** notifications sent over Gmail SMTP with SSL
- **Alert recovery:** a background service retries unsent emails every 30 seconds
- **Live dashboard:** server status and recent alerts, refreshed every 25 seconds

## Architecture

```mermaid
flowchart LR
    S[(Oracle Cloud<br/>servers)] <-->|ping| C[check_server.py]
    C --> U[update_status.py]
    U --> DB[(MySQL)]
    U --> A[alerts.py]
    A --> DB
    A --> E[Email]
    DB --> R[send_alerts.py]
    R --> E
    DB --> D[Streamlit dashboard]
```

## Database Model

```mermaid
erDiagram
    SERVERS ||--o{ LOGS : has
    SERVERS ||--o{ ALERTS : raises
    SERVERS {
        int id PK
        string name
        string ip_address
        enum status
        datetime last_check
    }
    LOGS {
        int id PK
        int server_id FK
        string old_status
        string new_status
        datetime date
    }
    ALERTS {
        int id PK
        int server_id FK
        text message
        datetime date
        boolean sent
    }
```

## Project Structure

| File | Role |
|---|---|
| `check_server.py` | Main monitoring loop |
| `main.py` | Single monitoring pass |
| `update_status.py` | Status update and history logging |
| `alerts.py` | Alert creation and email sending |
| `send_alerts.py` | Retry service for unsent alerts |
| `dashbord_surveillance.py` | Streamlit dashboard |
| `add_server.py` | Server registration |
| `get_server.py` | Server retrieval |
| `db.py` | MySQL connection |
| `Monitoring.sql` | Database schema |

## Getting Started

### Prerequisites

- Windows (the ping command uses Windows syntax)
- Python 3 and MySQL
- A Gmail account with an [app password](https://support.google.com/accounts/answer/185833)

### Installation

```bash
git clone https://github.com/Salma-Rouas/Projet-Surveillance-des-serveurs.git
cd Projet-Surveillance-des-serveurs
pip install mysql-connector-python pandas streamlit streamlit-autorefresh
```

### Configuration

1. Run `Monitoring.sql` in MySQL to create the `monitoring` database.
2. Set your MySQL port and credentials in `db.py`.
3. Set the sender, recipient and app password in `alerts.py` and `send_alerts.py`. **Never commit real passwords.**
4. List your servers in `add_server.py`, then run it once.

### Run

Use a separate terminal for each service:

```bash
python check_server.py                        # Monitoring
python send_alerts.py                         # Email retry service
streamlit run dashbord_surveillance.py        # Dashboard
```

## Known Limitations

- A new alert is created at every check while a server remains down.
- Availability is based on ping only, so a server that blocks ICMP appears as down.

## Roadmap

- [ ] Load credentials from environment variables
- [ ] Alert only when the status changes
- [ ] Add Linux support and HTTP / TCP port checks
- [ ] Add availability statistics to the dashboard

## Author

[Salma Rouas](https://github.com/Salma-Rouas)
