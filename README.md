# Honeypot Attack Monitor

Collects SSH attacks with the Cowrie honeypot, loads them into PostgreSQL, and flags brute-force and repeat attackers.

**Status:** in progress. Setup and sample logs are done; the parser, detection rules and dashboard come next.

## Setup (Windows PowerShell)

Needs Python 3, Git and Docker Desktop.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
docker compose up -d --wait
.\.venv\Scripts\python scripts\check_setup.py
```

The logs in `sample_logs/` are fake. Recreate them with `scripts/make_sample_logs.py`.
