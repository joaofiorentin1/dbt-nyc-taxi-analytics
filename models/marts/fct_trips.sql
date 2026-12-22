{{
    config(
        materialized='table',
        indexes=[
            {'columns': ['trip_date'], 'type': 'btree'},
            {'columns': ['pickup_location_id'], 'type': 'btree'},
        ]
    )
}}

with trips as (
    select * from {{ ref('int_trips_unified') }}
),

zones as (
    select * from {{ ref('dim_taxi_zones') }}
),

final as (
    select
        t.trip_id,
        t.taxi_type,
        t.vendor_id,
        t.pickup_datetime,
        t.dropoff_datetime,
        t.trip_date,
        t.pickup_hour,
        t.pickup_day_of_week,
        t.is_weekend,
        t.passenger_count,
        t.trip_distance_miles,
        t.trip_duration_minutes,
        t.avg_speed_mph,
        t.pickup_location_id,
        pu.borough                          as pickup_borough,
        pu.zone                             as pickup_zone,
        t.dropoff_location_id,
        dz.borough                          as dropoff_borough,
        dz.zone                             as dropoff_zone,
        t.fare_amount,
        t.tip_amount,
        t.tip_percentage,
        t.tolls_amount,
        t.total_amount,
        t.payment_type
    from trips t
    left join zones pu on t.pickup_location_id = pu.location_id
    left join zones dz on t.dropoff_location_id = dz.location_id
)

select * from final
