from fastapi import FastAPI
import psycopg2
import json

app = FastAPI()

DB_CONFIG = {
    "host": "ep-rapid-truth-a1jtm7e5.ap-southeast-1.aws.neon.tech",
    "database": "neondb",
    "user": "neondb_owner",
    "password": "npg_TdgkZ5vEQUm4",
    "sslmode": "require"
}

@app.get("/latest")
def get_latest():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM fraud_monitor_logs
        ORDER BY event_time DESC
        LIMIT 500
    """)

    cols = [desc[0] for desc in cur.description]
    rows = [dict(zip(cols, row)) for row in cur.fetchall()]

    cur.close()
    conn.close()

    return rows
