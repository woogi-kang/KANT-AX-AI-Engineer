#!/usr/bin/env bash
# The psql side of the "36의 psql 표와 비교" slide: the same timetable as a real table, printed by psql.
# Runs a throwaway PostgreSQL cluster as the postgres user (this machine has PostgreSQL 16 and no Docker daemon;
# a SELECT prints the same table shape in the course's postgres:18).
# Usage (in the chapter folder): bash tools/psql.sh > tools/psql.log 2>&1
set -e
BIN=$(ls -d /usr/lib/postgresql/*/bin | tail -1)
D=$(mktemp -d)
chown postgres "$D"
run() { su postgres -s /bin/bash -c "$*"; }
run "$BIN/initdb -D $D/data -U postgres --locale=C.UTF-8 -E UTF8 >/dev/null"
run "$BIN/pg_ctl -D $D/data -o '-k $D -p 55432 -c listen_addresses=' -l $D/log start >/dev/null"
trap 'run "$BIN/pg_ctl -D $D/data stop >/dev/null"; rm -rf "$D"' EXIT
run "$BIN/psql -h $D -p 55432 -U postgres -q -c 'CREATE DATABASE kant_shop'"
cat > "$D/week.sql" <<'SQL'
CREATE TABLE week (day VARCHAR(10), period1 VARCHAR(20), period2 VARCHAR(20));
INSERT INTO week VALUES ('월요일', '파이썬', 'SQL'), ('화요일', 'Docker', '파이썬');
SQL
chown postgres "$D/week.sql"
run "$BIN/psql -h $D -p 55432 -U postgres -d kant_shop -q -f $D/week.sql"
echo "kant_shop=# SELECT * FROM week;"
run "$BIN/psql -h $D -p 55432 -U postgres -d kant_shop -c 'SELECT * FROM week;'"
run "$BIN/psql -h $D -p 55432 -U postgres -d kant_shop -tAc 'SELECT version();'" | cut -d' ' -f1-2
