pg_dump "$PROD_DB_READONLY_URL" --no-owner --format=custom -f backup.dump
pg_restore --dbname="$STAGING_TEST_URL" --clean --if-exists backup.dump
psql "$STAGING_TEST_URL" -c "SELECT count(*) AS invoices FROM client_invoices;"
