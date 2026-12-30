/* Daylight saving time transitions introduce 23-hour and 25-hour delivery days, which are incompatible with the fixed 24-hour daily vectors used by the forecasting models. These observations are retained in the raw and processed datasets but excluded from the primary forecasting experiment. Forecasting observations requiring incomplete or incompatible historical input vectors are also excluded. All models are evaluated using a consistent set of eligible delivery dates.*/

CREATE OR REPLACE VIEW PROCESSED.DELIVERY_CALENDAR AS

WITH dates AS (

    SELECT DISTINCT delivery_date
    FROM PROCESSED.DAY_AHEAD_PRICES
    WHERE delivery_date IS NOT NULL
),

expected AS (

    SELECT
        delivery_date,

        DATEDIFF(
            'hour',
            CONVERT_TIMEZONE(
                'America/New_York',
                'UTC',
                delivery_date::TIMESTAMP_NTZ
            ),
            CONVERT_TIMEZONE(
                'America/New_York',
                'UTC',
                DATEADD(day, 1, delivery_date)::TIMESTAMP_NTZ
            )
        ) AS expected_hours

    FROM dates
)

SELECT
    delivery_date,
    expected_hours,

    CASE
        WHEN expected_hours = 23 THEN 'SPRING_FORWARD'
        WHEN expected_hours = 25 THEN 'FALL_BACK'
        ELSE 'NORMAL'
    END AS day_type

FROM expected;