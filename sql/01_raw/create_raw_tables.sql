USE DATABASE POWERSHIFT_DB;
USE SCHEMA RAW;

-- 1. Electricity prices

CREATE TABLE IF NOT EXISTS DAY_AHEAD_PRICES (
    time_stamp VARCHAR,
    zone_name VARCHAR,
    ptid VARCHAR,
    lbmp VARCHAR,
    marginal_cost_losses VARCHAR,
    marginal_cost_congestion VARCHAR,
    source_file VARCHAR,
    source_row_number NUMBER
);


-- 2. Electricity demand forecasts

CREATE TABLE IF NOT EXISTS LOAD_FORECASTS (
    time_stamp VARCHAR,
    capitl VARCHAR,
    centrl VARCHAR,
    dunwod VARCHAR,
    genese VARCHAR,
    hud_vl VARCHAR,
    longil VARCHAR,
    mhk_vl VARCHAR,
    millwd VARCHAR,
    nyc VARCHAR,
    north VARCHAR,
    west VARCHAR,
    nyiso VARCHAR,
    source_file VARCHAR,
    source_row_number NUMBER
);


-- 3. Behind-the-meter solar forecasts

CREATE TABLE IF NOT EXISTS BTM_SOLAR_FORECASTS (
    time_stamp VARCHAR,
    time_zone VARCHAR,
    zone_name VARCHAR,
    mw_value VARCHAR,
    source_file VARCHAR,
    source_row_number NUMBER
);


-- 4. Ingestion manifest

CREATE TABLE IF NOT EXISTS INGESTION_MANIFEST (
    dataset VARCHAR,
    file_name VARCHAR,
    file_date DATE,
    file_path VARCHAR,
    file_size_bytes NUMBER,
    row_count NUMBER,
    sha256 VARCHAR(64),
    manifest_created_at_utc TIMESTAMP_TZ
);