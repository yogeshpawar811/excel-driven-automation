import os
import psycopg
with psycopg.connect(os.environ["DATABASE_URL"]) as c:
    c.execute("CREATE TABLE IF NOT EXISTS excel_payments(id text primary key, amount integer not null)")
