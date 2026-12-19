
import psycopg2
import os

def get_db_connection():
    required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]

    missing = [
        key for key in required
        if not os.environ.get(key)
    ]

    if missing:
        raise RuntimeError(
            f"Missing database settings: {', '.join(missing)}"
        )

    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        dbname=os.environ["DB_NAME"],
        port=int(os.environ.get("DB_PORT", 5432)),
        sslmode="require",
        connect_timeout=15
    )
