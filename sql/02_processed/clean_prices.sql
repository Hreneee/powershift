USE DATABASE POWERSHIFT_DB;
USE WAREHOUSE POWERSHIFT_WH;

CREATE OR REPLACE VIEW PROCESSED.DAY_AHEAD_PRICES AS

WITH standardized AS ( /*CTE */

    SELECT
        TRY_TO_TIMESTAMP_NTZ(
            TRIM(time_stamp),
            'MM/DD/YYYY HH24:MI'
        ) AS delivery_timestamp_local,

        CASE UPPER(TRIM(zone_name))
            WHEN 'N.Y.C.' THEN 'NYC'
            WHEN 'LONGIL' THEN 'LONGIL'
            WHEN 'WEST' THEN 'WEST'
        END AS zone_name,

        CASE UPPER(TRIM(zone_name))
            WHEN 'N.Y.C.' THEN 'J'
            WHEN 'LONGIL' THEN 'K'
            WHEN 'WEST' THEN 'A'
        END AS zone_id,

        TRY_TO_NUMBER(ptid, 5, 0) AS ptid,

        TRY_TO_DECIMAL(lbmp, 18, 6)
            AS lbmp_usd_per_mwh,

        TRY_TO_DECIMAL(marginal_cost_losses, 18, 6)
            AS loss_cost_usd_per_mwh,

        TRY_TO_DECIMAL(marginal_cost_congestion, 18, 6)
            AS congestion_cost_usd_per_mwh,

        source_file,
        source_row_number

    FROM RAW.DAY_AHEAD_PRICES

    WHERE UPPER(TRIM(zone_name))
        IN ('N.Y.C.', 'LONGIL', 'WEST')
)

SELECT
    delivery_timestamp_local,
    TO_DATE(delivery_timestamp_local) AS delivery_date,
    HOUR(delivery_timestamp_local) AS delivery_hour,
    zone_name,
    zone_id,
    ptid,
    lbmp_usd_per_mwh,
    loss_cost_usd_per_mwh,
    congestion_cost_usd_per_mwh,
    source_file,
    source_row_number

FROM standardized;