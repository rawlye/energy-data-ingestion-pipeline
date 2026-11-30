import calendar
import json
import urllib.request
from datetime import date, timedelta

from energy_data_ingestion_pipeline.db import get_connection
from energy_data_ingestion_pipeline.load import (
    INSERT_L0_WEATHER,
    WEATHER_COLUMNS,
    WEATHER_LINEAGE,
    load_to_layer,
)

REGIONS = {
    "North": {"city": "Liberec", "latitude": 50.77, "longitude": 15.06},
    "South": {"city": "Ceske Budejovice", "latitude": 48.97, "longitude": 14.47},
    "East": {"city": "Ostrava", "latitude": 49.84, "longitude": 18.29},
    "West": {"city": "Plzen", "latitude": 49.74, "longitude": 13.37},
}


def daily_to_records(daily: dict, region: str, source_url: str) -> list[dict]:
    records = []
    number_of_days = len(daily["time"])

    for position in range(number_of_days):
        record = {
            "region": region,
            "date": daily["time"][position],
            "sunshine_duration": daily["sunshine_duration"][position],
            "rain_sum": daily["rain_sum"][position],
            "wind_speed_10m_max": daily["wind_speed_10m_max"][position],
            "temperature_2m_mean": daily["temperature_2m_mean"][position],
            "source_url": source_url,
        }
        records.append(record)

    return records


def fetch_daily_weather(
    latitude: float, longitude: float, start_date: str, end_date: str
) -> tuple[dict, str]:
    url = (
        f"https://archive-api.open-meteo.com/v1/archive?latitude={latitude}&"
        f"longitude={longitude}&start_date={start_date}&end_date={end_date}"
        "&daily=sunshine_duration,rain_sum,wind_speed_10m_max,temperature_2m_mean&"
        "timezone=auto"
    )

    with urllib.request.urlopen(url) as response:
        the_page = response.read()
    json_dict = json.loads(the_page)
    return json_dict["daily"], url


def fetch_all_regions(regions: dict, start_date: str, end_date: str) -> list[dict]:
    records = []

    for region, place in regions.items():
        daily, url = fetch_daily_weather(
            place["latitude"], place["longitude"], start_date, end_date
        )

        records.extend(daily_to_records(daily, region, url))

    return records


def weather_date_range(plans: list[dict], today: date) -> tuple[str, str]:
    months = []

    for plan in plans:
        months.append(plan["month"].date())

    start = min(months)

    latest = max(months)
    days_in_month = calendar.monthrange(latest.year, latest.month)[1]
    end = date(latest.year, latest.month, days_in_month)
    end = min(end, today - timedelta(days=7))

    return start.isoformat(), end.isoformat()


if __name__ == "__main__":
    records = fetch_all_regions(REGIONS, "2026-06-01", "2026-06-03")

    with get_connection() as con:
        loaded_to_weather = load_to_layer(
            con,
            records,
            INSERT_L0_WEATHER,
            "l0",
            "raw_weather_data",
            True,
            False,
            WEATHER_COLUMNS,
            WEATHER_LINEAGE,
        )

    print(loaded_to_weather)
