#!/usr/bin/env bash
# Run one read-only SQL statement on a PostgreSQL database.
# Usage: db_query.sh "SELECT count(*) FROM <table>"
#
# Connection, all optional (the project's documentation wins; never read credential files):
#   DB_QUERY_COMPOSE_SERVICE  run inside this Docker Compose service instead of the local psql
#   DB_QUERY_USER, DB_QUERY_NAME  user and database; unset, psql uses its own defaults
#   DB_QUERY_ROLE  role to switch to, default pg_read_all_data (stops writes by a superuser)
set -euo pipefail

sql="${1:?Usage: db_query.sh \"SELECT ...\"}"
sql="${sql%"${sql##*[![:space:]]}"}"
sql="${sql%;}"
shopt -s nocasematch
if [[ ! "$sql" =~ ^[[:space:]]*(select|with|table|show|explain)[[:space:]] || "$sql" == *";"* ]]; then
    echo "Only one SELECT, WITH, TABLE, SHOW or EXPLAIN statement, without ';'." >&2
    exit 2
fi

options="-c role=${DB_QUERY_ROLE:-pg_read_all_data} -c default_transaction_read_only=on -c statement_timeout=30s"
psql_args=(-X -v ON_ERROR_STOP=1 -P pager=off)
[[ -n "${DB_QUERY_USER:-}" ]] && psql_args+=(-U "$DB_QUERY_USER")
[[ -n "${DB_QUERY_NAME:-}" ]] && psql_args+=(-d "$DB_QUERY_NAME")

if [[ -n "${DB_QUERY_COMPOSE_SERVICE:-}" ]]; then
    exec docker compose exec -T -e PGOPTIONS="$options" \
        "$DB_QUERY_COMPOSE_SERVICE" psql "${psql_args[@]}" -c "$sql"
fi
PGOPTIONS="$options" exec psql "${psql_args[@]}" -c "$sql"
