CREATE SCHEMA l0;

CREATE TABLE l0.raw_projects (
    project_id TEXT,
    project_name TEXT,
    project_type TEXT,
    region TEXT,
    status TEXT,
    commissioning_date TEXT,
    capacity_mwp TEXT,
    capacity_mw TEXT,
    turbine_count TEXT,
    power_mw TEXT,
    energy_mwh TEXT,
    source_file TEXT,
    source_sheet TEXT,
    source_row INTEGER,
    loaded_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE l0.raw_production_plan (
    project_id TEXT,
    month TEXT,
    planned_energy_mwh TEXT,
    forecast_version TEXT,
    source_file TEXT,
    source_sheet TEXT,
    source_row INTEGER,
    loaded_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE l0.raw_weather_data (
    region TEXT,
    date TEXT,
    sunshine_duration TEXT,
    rain_sum TEXT,
    wind_speed_10m_max TEXT,
    temperature_2m_mean TEXT,
    source_url TEXT,
    loaded_at TIMESTAMPTZ DEFAULT now()
);
