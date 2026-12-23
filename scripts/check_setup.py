"""Day 1 check: can Python read the logs and reach the database?"""
import json
import os
from collections import Counter
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

with (ROOT / "sample_logs" / "cowrie.json").open(encoding="utf-8") as f:
    counts = Counter(json.loads(line)["eventid"] for line in f)
print(f"Logs OK: {sum(counts.values())} events")
for eventid, count in counts.most_common():
    print(f"  {count:4}  {eventid}")

conn = psycopg2.connect(
    host=os.environ["POSTGRES_HOST"],
    port=os.environ["POSTGRES_PORT"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    dbname=os.environ["POSTGRES_DB"],
)
with conn.cursor() as cur:
    cur.execute("SELECT version()")
    print("Database OK:", cur.fetchone()[0].split(",")[0])
conn.close()
