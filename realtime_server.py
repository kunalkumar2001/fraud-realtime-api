from fastapi import FastAPI, Query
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
def get_latest(
    offset: int = Query(0, ge=0),
    limit: int = Query(5000, le=10000)
):
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM fraud_monitor_logs
        ORDER BY event_time ASC
        LIMIT %s OFFSET %s
    """, (limit, offset))

    cols = [desc[0] for desc in cur.description]
    data = [dict(zip(cols, row)) for row in cur.fetchall()]

    cur.close()
    conn.close()
    return data