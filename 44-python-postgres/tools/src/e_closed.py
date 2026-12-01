import psycopg

DSN = "host=localhost port=5432 dbname=shop_demo user=postgres password=cafe1234"

with psycopg.connect(DSN) as conn:
    row = conn.execute("SELECT current_database(), current_user").fetchone()
    print("연결 성공:", row)

row = conn.execute("SELECT COUNT(*) FROM members").fetchone()
