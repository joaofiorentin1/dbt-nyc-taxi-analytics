"""Create small raw tables so the dbt project can run in CI without the real TLC files."""

import os

import duckdb

TRIPS = """
    CREATE TABLE IF NOT EXISTS raw.{table} AS
    SELECT
        1 AS "VendorID",
        TIMESTAMP '2024-01-01 08:00:00' + INTERVAL (i) HOUR AS {prefix}_pickup_datetime,
        TIMESTAMP '2024-01-01 08:15:00' + INTERVAL (i) HOUR AS {prefix}_dropoff_datetime,
        1 AS passenger_count,
        2.5 AS trip_distance,
        1 AS "RatecodeID",
        1 + i AS "PULocationID",
        2 + i AS "DOLocationID",
        1 AS payment_type,
        12.0 AS fare_amount,
        1.0 AS extra,
        0.5 AS mta_tax,
        3.0 AS tip_amount,
        0.0 AS tolls_amount,
        1.0 AS improvement_surcharge,
        17.5 AS total_amount
    FROM range(10) AS t(i)
"""

path = os.getenv("DBT_DUCKDB_PATH", "nyc_taxi.duckdb")
with duckdb.connect(path) as con:
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")
    con.execute(TRIPS.format(table="yellow_tripdata", prefix="tpep"))
    con.execute(TRIPS.format(table="green_tripdata", prefix="lpep"))
print(f"Sample raw tables created in {path}")
