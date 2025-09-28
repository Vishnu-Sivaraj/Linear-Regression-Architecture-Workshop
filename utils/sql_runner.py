import psycopg2
from config.settings import DB_URL

def run_sql(sql: str, params=None):
    with psycopg2.connect(DB_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params or [])
            return cur.fetchall()