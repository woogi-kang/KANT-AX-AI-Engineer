import psycopg

DSN = "host=localhost port=5432 dbname=shop_demo user=postgres password=cafe1234"
name = "x' OR '1'='1"

with psycopg.connect(DSN) as conn:
    sql = "SELECT name, phone FROM members WHERE name = %s"
    print(sql)
    rows = conn.execute(sql, (name,)).fetchall()
    print(len(rows), "명이 나왔어요")
